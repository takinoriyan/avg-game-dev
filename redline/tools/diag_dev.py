# -*- coding: utf-8 -*-
"""单案例多时间点连拍，诊断返回界面时序。"""
import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shot import pick_window
from test_dev import capture_pw, SDK, PROJ, OUT

env = dict(os.environ)
env["RB_DEV_SCENE"] = "studio"
env["RB_DEV_STEP"] = "99"
p = subprocess.Popen([SDK, PROJ, "--warp", "zz_test_dev.rpy:3"], env=env)
try:
    for i, t in enumerate([4, 6, 8, 11, 15]):
        time.sleep(t if i == 0 else t - [4, 6, 8, 11, 15][i-1])
        hwnd = pick_window("红线")
        if hwnd:
            out = os.path.join(OUT, "红线-工作室-diag%d.png" % i)
            print(i, "captured", capture_pw(hwnd, out))
        else:
            print(i, "no window")
finally:
    p.kill()
