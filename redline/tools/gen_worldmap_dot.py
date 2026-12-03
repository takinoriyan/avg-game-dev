# -*- coding: utf-8 -*-
"""生成地图导览用的红色发光光点 PNG（纯标准库，无需 PIL）。"""
import zlib
import struct
import math

W = H = 72
CX = CY = W / 2.0


def px(x, y):
    dx = x + 0.5 - CX
    dy = y + 0.5 - CY
    d = math.hypot(dx, dy)
    if d <= 9:
        return (255, 72, 72, 255)
    if d < 30:
        t = (d - 9) / 21.0
        a = int(235 * (1.0 - t) ** 1.6)
        return (255, 72, 72, a)
    return (0, 0, 0, 0)


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))


raw = bytearray()
for y in range(H):
    raw.append(0)
    for x in range(W):
        raw.extend(px(x, y))

out = b"\x89PNG\r\n\x1a\n"
out += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
out += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
out += chunk(b"IEND", b"")

path = r"C:/Users/黑大帅/Desktop/红线-RenPy/redline/game/gui/worldmap/dot.png"
with open(path, "wb") as f:
    f.write(out)
print("written", path, len(out))
