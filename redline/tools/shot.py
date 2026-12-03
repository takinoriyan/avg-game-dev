# -*- coding: utf-8 -*-
"""截取 Ren'Py 窗口画面用于验证（ctypes + GDI，无需第三方库）。"""
import ctypes, sys, time, zlib, struct, os

u32 = ctypes.WinDLL('user32')
g32 = ctypes.WinDLL('gdi32')

def find_window(title_part):
    found = []
    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def cb(hwnd, lparam):
        n = u32.GetWindowTextLengthW(hwnd)
        if n:
            buf = ctypes.create_unicode_buffer(n + 1)
            u32.GetWindowTextW(hwnd, buf, n + 1)
            if title_part in buf.value and u32.IsWindowVisible(hwnd):
                found.append((hwnd, buf.value))
        return True
    u32.EnumWindows(cb, 0)
    return found

def capture(hwnd, out_path):
    class RECT(ctypes.Structure):
        _fields_ = [('left', ctypes.c_long), ('top', ctypes.c_long),
                    ('right', ctypes.c_long), ('bottom', ctypes.c_long)]
    r = RECT()
    u32.GetClientRect(hwnd, ctypes.byref(r))
    pt = ctypes.c_long * 2
    origin = pt(0, 0)
    u32.ClientToScreen(hwnd, ctypes.byref(origin))
    w, h = r.right - r.left, r.bottom - r.top
    if w <= 0 or h <= 0:
        raise RuntimeError('bad window size')
    hdc_screen = u32.GetDC(0)
    mem = g32.CreateCompatibleDC(hdc_screen)
    hbmp = g32.CreateCompatibleBitmap(hdc_screen, w, h)
    g32.SelectObject(mem, hbmp)
    if not g32.BitBlt(mem, 0, 0, w, h, hdc_screen, origin[0], origin[1], 0x00CC0020):
        raise RuntimeError('BitBlt failed')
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
    g32.DeleteObject(hbmp); g32.DeleteDC(mem); u32.ReleaseDC(0, hdc_screen)
    return w, h
def _proc_name(hwnd):
    """返回窗口所属进程的 exe 文件名（小写）"""
    pid = ctypes.c_ulong()
    u32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    k32 = ctypes.WinDLL('kernel32')
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    h = k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return ''
    size = ctypes.c_ulong(512)
    buf = ctypes.create_unicode_buffer(512)
    ok = k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size))
    k32.CloseHandle(h)
    return buf.value.replace('\\', '/').lower().split('/')[-1] if ok else ''


def pick_window(title_part):
    """选标题匹配且属于 renpy.exe 的窗口（客户区最大者）"""
    class RECT(ctypes.Structure):
        _fields_ = [('left', ctypes.c_long), ('top', ctypes.c_long),
                    ('right', ctypes.c_long), ('bottom', ctypes.c_long)]
    best, best_area = None, 0
    for hwnd, _name in find_window(title_part):
        if _proc_name(hwnd) != 'renpy.exe':
            continue
        r = RECT()
        u32.GetClientRect(hwnd, ctypes.byref(r))
        area = r.right * r.bottom
        if area > best_area:
            best, best_area = hwnd, area
    return best
if __name__ == '__main__':
    title = sys.argv[1] if len(sys.argv) > 1 else '红线'
    out = sys.argv[2] if len(sys.argv) > 2 else 'shot.png'
    deadline = time.time() + 40
    hwnd = None
    while time.time() < deadline:
        hwnd = pick_window(title)
        if hwnd:
            break
        time.sleep(1)
    if not hwnd:
        print('window not found'); sys.exit(1)
    u32.SetForegroundWindow(hwnd)
    u32.ShowWindow(hwnd, 9)
    time.sleep(2.5)
    print('captured', capture(hwnd, out))
