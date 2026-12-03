# -*- coding: utf-8 -*-
"""复现流程页直进支线：warp 到临时 label 再 jump 进支线开头，PrintWindow 截图。"""
import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_dev import SDK, PROJ, OUT, capture_pw
from shot import pick_window

SDK = r"C:/Users/黑大帅/Desktop/红线-RenPy/renpy-sdk/renpy.exe"
PROJ = r"C:/tmp/redline"
OUT = r"C:/Users/黑大帅/WorkBuddy/2026-11-27-01-11-56"

for case, key in [("side4", "4"), ("side15", "15"), ("side32", "32")]:
    env = dict(os.environ)
    env["RB_SIDE"] = key
    p = subprocess.Popen([SDK, PROJ, "--warp", "zz_test_side.rpy:3"], env=env)
    try:
        time.sleep(10)
        hwnd = pick_window("红线")
        if hwnd:
            print("captured", case, capture_pw(hwnd, os.path.join(OUT, "红线-工作室-%s.png" % case)))
        else:
            print("no window", case)
    finally:
        p.kill()
        time.sleep(1)
