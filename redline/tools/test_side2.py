# -*- coding: utf-8 -*-
"""验证：①三个支线直进首幕背景 ②流程页选中支线2(15-1)不崩。"""
import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_dev import SDK, PROJ, OUT, capture_pw
from shot import pick_window

CASES = [
    ("fix_side4",  "zz_test_side.rpy:3", {"RB_SIDE": "4"}),
    ("fix_side15", "zz_test_side.rpy:3", {"RB_SIDE": "15"}),
    ("fix_side32", "zz_test_side.rpy:3", {"RB_SIDE": "32"}),
    ("fix_flow151", "zz_test_flow.rpy:3", {"RB_FLOW_SEL": "15-1"}),
]
for case, warp, extra in CASES:
    env = dict(os.environ)
    env.update(extra)
    p = subprocess.Popen([SDK, PROJ, "--warp", warp], env=env)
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
