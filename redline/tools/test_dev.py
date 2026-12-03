# -*- coding: utf-8 -*-
"""warp 实测开发者工作室三场景：启动 renpy（--warp + 环境变量传参）→ PrintWindow 截图（不抢前台）→ 杀进程。"""
import os, subprocess, sys, time, zlib, struct, ctypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shot import pick_window

SDK = r"C:\Users\黑大帅\Desktop\红线-RenPy\renpy-sdk\renpy.exe"
PROJ = r"C:\tmp\redline"
OUT = r"C:\Users\黑大帅\WorkBuddy\2026-11-27-01-11-56"

u32 = ctypes.WinDLL('user32')
g32 = ctypes.WinDLL('gdi32')

class RECT(ctypes.Structure):
    _fields_ = [('left', ctypes.c_long), ('top', ctypes.c_long),
                ('right', ctypes.c_long), ('bottom', ctypes.c_long)]

def capture_pw(hwnd, out_path):
    """PrintWindow(PW_RENDERFULLCONTENT) 抓窗口自身内容，不要求前台。"""
    r = RECT()
    u32.GetClientRect(hwnd, ctypes.byref(r))
    w, h = r.right - r.left, r.bottom - r.top
    if w <= 0 or h <= 0:
        raise RuntimeError('bad window size')
    hdc = u32.GetWindowDC(hwnd)
    mem = g32.CreateCompatibleDC(hdc)
    hbmp = g32.CreateCompatibleBitmap(hdc, w, h)
    g32.SelectObject(mem, hbmp)
    PW_RENDERFULLCONTENT = 0x2
    ok = u32.PrintWindow(hwnd, mem, PW_RENDERFULLCONTENT)
    if not ok:
        raise RuntimeError('PrintWindow failed')
    class BITMAPINFOHEADER(ctypes.Structure):
        _fields_ = [('biSize', ctypes.c_uint32), ('biWidth', ctypes.c_int32),
                    ('biHeight', ctypes.c_int32), ('biPlanes', ctypes.c_uint16),
                    ('biBitCount', ctypes.c_uint16), ('biCompression', ctypes.c_uint32),
                    ('biSizeImage', ctypes.c_uint32), ('biXPelsPerMeter', ctypes.c_int32),
                    ('biYPelsPerMeter', ctypes.c_int32), ('biClrUsed', ctypes.c_uint32),
                    ('biClrImportant', ctypes.c_uint32)]
    class BITMAPINFO(ctypes.Structure):
        _fields_ = [('bmiHeader', BITMAPINFOHEADER), ('bmiColors', ctypes.c_uint32 * 3)]
    bmi = BITMAPINFO()
    bmi.bmiHeader.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.bmiHeader.biWidth = w
    bmi.bmiHeader.biHeight = -h
    bmi.bmiHeader.biPlanes = 1
    bmi.bmiHeader.biBitCount = 32
    bmi.bmiHeader.biCompression = 0
    buf = ctypes.create_string_buffer(w * h * 4)
    g32.GetDIBits(mem, hbmp, 0, h, buf, ctypes.byref(bmi), 0)
    raw = buf.raw
    rows = []
    stride = w * 4
    for y in range(h):
        row = raw[y * stride:(y + 1) * stride]
        rows.append(b'\x00' + b''.join(bytes(t) for t in zip(row[2::4], row[1::4], row[0::4])))
    def chunk(typ, data):
        return struct.pack('>I', len(data)) + typ + data + struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(b''.join(rows), 6)) + chunk(b'IEND', b''))
    open(out_path, 'wb').write(png)
    g32.DeleteObject(hbmp); g32.DeleteDC(mem); u32.ReleaseDC(hwnd, hdc)
    return w, h

CASES = [
    ("studio_a", "studio", 0),    # 开场旁白 + 工作室背景
    ("studio_b", "studio", 3),    # 李沐阳 + 宋梓豪 并存 + 抖动
    ("studio_c", "studio", 11),   # 宋梓豪 + 张聪郭姝涵 三人同屏 + 抖动
    ("studio_ret", "studio", 99), # 返回标题界面
    ("crash_a", "crash", 2),      # 宋梓豪俏皮 + 钟家沂并存
    ("confess_a", "confess", 2),  # 背景切剧情流程页 + 张聪郭姝涵并存
    ("confess_b", "confess", 4),  # 郭姝涵欣喜 + 朱肖尚并存
    ("menu", None, None),         # 主菜单右下角光标入口
]

def run(case, scene, step):
    env = dict(os.environ)
    if scene:
        env["RB_DEV_SCENE"] = scene
        env["RB_DEV_STEP"] = str(step)
    args = [SDK, PROJ]
    if scene:
        args += ["--warp", "zz_test_dev.rpy:3"]
    p = subprocess.Popen(args, env=env)
    try:
        time.sleep(16 if case == "studio_ret" else (10 if case == "menu" else 9))
        hwnd = pick_window("红线")
        if not hwnd:
            print("window not found:", case)
            return
        out = os.path.join(OUT, "红线-工作室-%s.png" % case)
        w, h = capture_pw(hwnd, out)
        print("captured", case, w, h)
    finally:
        p.kill()
        time.sleep(1)

if __name__ == "__main__":
    for c, s, st in CASES:
        run(c, s, st)
