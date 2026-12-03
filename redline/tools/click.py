# -*- coding: utf-8 -*-
"""向指定窗口发送鼠标点击（用于自动化验证界面）。用法：python tools/click.py 标题 x y"""
import ctypes, sys, time

u32 = ctypes.WinDLL('user32')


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
    title = sys.argv[1]
    rx, ry = float(sys.argv[2]), float(sys.argv[3])   # 0~1 相对坐标
    hwnd = pick_window(title)
    if not hwnd:
        print('no window'); sys.exit(1)

    class RECT(ctypes.Structure):
        _fields_ = [('left', ctypes.c_long), ('top', ctypes.c_long),
                    ('right', ctypes.c_long), ('bottom', ctypes.c_long)]

    r = RECT()
    u32.GetClientRect(hwnd, ctypes.byref(r))
    pt = ctypes.c_long * 2
    org = pt(0, 0)
    u32.ClientToScreen(hwnd, ctypes.byref(org))
    w, h = r.right, r.bottom
    x = org[0] + int(w * rx)
    y = org[1] + int(h * ry)

    u32.SetForegroundWindow(hwnd)
    time.sleep(0.3)
    u32.SetCursorPos(x, y)
    time.sleep(0.2)
    u32.mouse_event(0x0002, 0, 0, 0, 0)   # left down
    u32.mouse_event(0x0004, 0, 0, 0, 0)   # left up
    time.sleep(0.6)
    u32.mouse_event(0x0002, 0, 0, 0, 0)
    u32.mouse_event(0x0004, 0, 0, 0, 0)
    print('clicked', x, y)
