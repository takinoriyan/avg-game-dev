# -*- coding: utf-8 -*-
"""纯 Python（无 PIL）生成开发者工作室入口光标图标 PNG。
经典鼠标指针箭头造型，米白填充 + 红色柔光晕。
输出到 game/images/devstudio/cursor_icon.png
"""
import struct, zlib, math, os

W, H = 48, 60

# 经典指针箭头轮廓（以 24x30 网格设计的点，放大 2 倍）
# 顺时针：顶点 -> 右缘 -> 内凹 -> 底部
ARROW = [
    (3.0, 0.0), (3.0, 22.0), (8.0, 17.5), (11.5, 25.5),
    (14.0, 24.5), (10.5, 16.5), (17.0, 16.5),
]

def in_arrow(px, py):
    """射线法判断点是否在箭头多边形内（坐标按 24x30 网格）"""
    n = len(ARROW)
    inside = False
    j = n - 1
    for i in range(n):
        xi, yi = ARROW[i]
        xj, yj = ARROW[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def build():
    rows = []
    glow_strength = {}
    # 预计算每像素 alpha
    SS = 4  # 超采样
    for y in range(H):
        row = bytearray()
        row.append(0)  # filter none
        for x in range(W):
            r = g = b = a = 0.0
            for sy in range(SS):
                for sx in range(SS):
                    gx = x + (sx + 0.5) / SS
                    gy = y + (sy + 0.5) / SS
                    # 箭头本体（放大 2 倍，居中）
                    ax = gx / 2.0 - 1.0
                    ay = gy / 2.0 + 1.0
                    if in_arrow(ax, ay):
                        r += 240; g += 232; b += 214; a += 255
                    else:
                        # 红色柔光：距箭头边缘的距离衰减
                        dmin = 1e9
                        for k in range(60):
                            t = k / 59.0
                            # 沿箭头左边缘与右边缘采样
                            for (ex, ey) in edge_samples():
                                d = math.hypot(gx / 2.0 - ex, gy / 2.0 - ey)
                                if d < dmin:
                                    dmin = d
                        if dmin < 4.0:
                            wgt = (1.0 - dmin / 4.0) ** 2 * 0.45
                            r += 201 * wgt; g += 67 * wgt; b += 90 * wgt; a += 255 * wgt
            row += bytes((
                min(255, int(r / (SS * SS))),
                min(255, int(g / (SS * SS))),
                min(255, int(b / (SS * SS))),
                min(255, int(a / (SS * SS))),
            ))
        rows.append(bytes(row))
    return W, H, b''.join(rows)

_EDGE = None
def edge_samples():
    global _EDGE
    if _EDGE is None:
        pts = []
        n = len(ARROW)
        for i in range(n):
            x1, y1 = ARROW[i]
            x2, y2 = ARROW[(i + 1) % n]
            for t in range(12):
                tt = t / 11.0
                pts.append((x1 + (x2 - x1) * tt, y1 + (y2 - y1) * tt))
        _EDGE = pts
    return _EDGE

def chunk(typ, data):
    return struct.pack('>I', len(data)) + typ + data + struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)

def save(path):
    w, h, raw = build()
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 9))
           + chunk(b'IEND', b''))
    with open(path, 'wb') as f:
        f.write(png)
    print('saved', path, w, h, len(png), 'bytes')

if __name__ == '__main__':
    dst = os.path.join(os.path.dirname(__file__), '..', 'game', 'images', 'devstudio', 'cursor_icon.png')
    save(dst)
