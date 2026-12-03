# -*- coding: utf-8 -*-
"""向 Ren'Py 窗口发送空格键推进剧情，用于自动截图测试。"""
import ctypes, sys, time

u32 = ctypes.WinDLL('user32')

VK_SPACE = 0x20
KEYEVENTF_KEYUP = 0x0002


def find_window(title_part):
    found = []

    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def cb(hwnd, lparam):
        n = u32.GetWindowTextLengthW(hwnd)
        if n:
            buf = ctypes.create_unicode_buffer(n + 1)
            u32.GetWindowTextW(hwnd, buf, n + 1)
            if title_part in buf.value and u32.IsWindowVisible(hwnd):
                found.append(hwnd)
        return True

    u32.EnumWindows(cb, 0)
    return found


if __name__ == '__main__':
    title = sys.argv[1] if len(sys.argv) > 1 else '红线'
    times = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    ws = find_window(title)
    if not ws:
        print('no window')
        sys.exit(1)
    hwnd = ws[0]
    u32.SetForegroundWindow(hwnd)
    time.sleep(0.4)
    for _ in range(times):
        u32.keybd_event(VK_SPACE, 0, 0, 0)
        u32.keybd_event(VK_SPACE, 0, KEYEVENTF_KEYUP, 0)
        time.sleep(0.8)
    print('advanced', times)
