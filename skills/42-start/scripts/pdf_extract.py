#!/usr/bin/env python3
"""Extract the text and images from a 42 subject PDF (made with pdfTeX).

For environments without poppler / pypdf. Uses only the Python standard
library (re, zlib, struct).

Usage:
    python3 -I pdf_extract.py <subject.pdf> <output-dir>

Output:
    <output-dir>/text.txt     page text, pages separated by =====PAGE=====
    <output-dir>/img/N.png    Flate-compressed RGB / Gray images converted to PNG
    <output-dir>/img/N.jpg    DCT (JPEG) images written as-is

Limitations:
    - Assumes PDFs like pdfTeX output, where text sits in Tj / TJ operators with
      a simple encoding. PDFs with CID fonts (Word, ...) come out garbled.
    - Page order is approximated by the order of streams in the file.
    - Ligatures (fi, fl) may turn into other symbols. Fix them from context.
"""
import os
import re
import struct
import sys
import zlib

TOKEN = re.compile(
    rb"\((?:\\.|[^\\)])*\)|\[|\]|-?\d*\.?\d+|/[^\s/\[\]()<>]+|[A-Za-z'\"*]+|<[0-9A-Fa-f]*>",
    re.S,
)
LIGATURES = {"\x0c": "fi", "\x0d": "fl", "\x7b": "–", "\x13": "'", "\x19": "'",
             "\x1c": '"', "\x1d": '"'}


def unescape(lit):
    b = lit[1:-1]
    out = bytearray()
    i = 0
    while i < len(b):
        c = b[i]
        if c == 0x5C and i + 1 < len(b):
            n = b[i + 1]
            if 0x30 <= n <= 0x37:
                j = i + 1
                digits = b""
                while j < len(b) and len(digits) < 3 and 0x30 <= b[j] <= 0x37:
                    digits += bytes([b[j]])
                    j += 1
                out.append(int(digits, 8) & 0xFF)
                i = j
                continue
            out += {0x6E: b"\n", 0x74: b"\t"}.get(n, b"" if n in (0x72, 0x62, 0x66) else bytes([n]))
            i += 2
            continue
        out.append(c)
        i += 1
    s = out.decode("latin1")
    return "".join(LIGATURES.get(ch, ch) for ch in s)


def page_text(stream):
    lines, line, stack, arr = [], "", [], None
    for t in TOKEN.findall(stream):
        if t == b"[":
            arr = []
            continue
        if t == b"]":
            stack.append(arr)
            arr = None
            continue
        if arr is not None:
            if t.startswith(b"("):
                arr.append(unescape(t))
            else:
                try:
                    if float(t) < -250:  # a large kerning gap = a word break
                        arr.append(" ")
                except ValueError:
                    pass
            continue
        if t.startswith(b"("):
            stack.append(unescape(t))
        elif t == b"TJ":
            a = stack.pop() if stack else []
            line += "".join(a) if isinstance(a, list) else ""
            stack = []
        elif t in (b"Tj", b"'", b'"'):
            v = stack.pop() if stack else ""
            line += v if isinstance(v, str) else ""
            stack = []
        elif t in (b"Td", b"TD"):
            try:
                x, y = float(stack[-2]), float(stack[-1])
            except (IndexError, ValueError):
                x = y = 0.0
            if abs(y) > 0.5:
                lines.append(line)
                line = ""
            elif x > 3 and line and not line.endswith(" "):
                line += " "
            stack = []
        elif t in (b"Tm", b"T*"):
            lines.append(line)
            line = ""
            stack = []
        else:
            stack = (stack + [t.decode("latin1")])[-8:]
    lines.append(line)
    return "\n".join(l for l in lines if l.strip())


def readable(line):
    bad = sum(1 for c in line if ord(c) > 126 and c not in "–'\"")
    if not re.search(r"[A-Za-z0-9]", line.replace("fi", "").replace("fl", "")):
        return False  # lines of only fi/fl and symbols come from image-like streams
    return line.strip() and bad <= len(line) * 0.1 and len(line) <= 400


def png(width, height, channels, raw):
    def chunk(tag, body):
        return (struct.pack(">I", len(body)) + tag + body
                + struct.pack(">I", zlib.crc32(tag + body) & 0xFFFFFFFF))
    stride = width * channels
    rows = b"".join(b"\0" + raw[r * stride:(r + 1) * stride] for r in range(height))
    color = {1: 0, 3: 2}[channels]
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, color, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def main(pdf_path, out_dir):
    data = open(pdf_path, "rb").read()
    img_dir = os.path.join(out_dir, "img")
    os.makedirs(img_dir, exist_ok=True)

    pages = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", data, re.S):
        try:
            s = zlib.decompress(m.group(1))
        except zlib.error:
            continue
        # Text streams always select a font (e.g. /F15 9.96 Tf).
        # This skips raw image data that happens to contain "BT".
        if not re.search(rb"/[\w.+-]+\s+-?[\d.]+\s+Tf\b", s):
            continue
        text = "\n".join(l for l in page_text(s).splitlines() if readable(l))
        if text.strip():
            pages.append(text)
    with open(os.path.join(out_dir, "text.txt"), "w", encoding="utf-8") as f:
        f.write("\n\n=====PAGE=====\n".join(pages) + "\n")

    images = []
    for m in re.finditer(rb"(\d+) 0 obj\s*<<(.*?)>>\s*stream\r?\n", data, re.S):
        num, head = m.group(1).decode(), m.group(2)
        if not re.search(rb"/Subtype /Image\b", head):
            continue
        length = re.search(rb"/Length (\d+)(?![\d ]*\d+ R)", head)
        if not length:
            body = re.match(rb"(.*?)endstream", data[m.end():], re.S).group(1)
        else:
            body = data[m.end():m.end() + int(length.group(1))]
        if b"DCTDecode" in head:
            path = os.path.join(img_dir, f"{num}.jpg")
            open(path, "wb").write(body)
            images.append(path)
            continue
        if b"FlateDecode" not in head or b"BitsPerComponent 8" not in head:
            continue
        w = int(re.search(rb"/Width (\d+)", head).group(1))
        h = int(re.search(rb"/Height (\d+)", head).group(1))
        ch = 1 if b"DeviceGray" in head else 3
        try:
            raw = zlib.decompress(body.rstrip(b"\r\n"))
        except zlib.error:
            continue
        if len(raw) < w * h * ch:
            continue
        path = os.path.join(img_dir, f"{num}.png")
        open(path, "wb").write(png(w, h, ch, raw))
        images.append(path)

    print(f"text: {os.path.join(out_dir, 'text.txt')} ({len(pages)} pages)")
    for p in images:
        print(f"image: {p}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
