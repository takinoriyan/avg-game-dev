# 页面震动特效：宁宁贴顶 CG（ningning_29 / ningning_30）
#
# 这两张素材在游戏中以全屏 CG 出现（script.rpy 第 35 场：
#   scene bg cg_ning29 / scene bg cg_ning30，即「宁宁贴在房顶」两个惊悚镜头）。
# 本文件用更晚的 init（offset=10，晚于 images.rpy 的 init=-1）重新注册同名图片，
# 在原缩放逻辑（整屏 cover 1920x1080）基础上叠加出场震动 ATL：
# 每次显示即整屏横向抖动一次（约 0.29s，节奏与 devstudio 的 dev_shake 一致）。
# 由于是覆盖式注册，重新生成剧本（tools/build_script.py）不会影响本特效。

init offset = 10

image bg cg_ning29:
    xysize (1920, 1080)
    fit "cover"
    "images/sprites/ningning_29.png"
    block:
        xoffset 0
        linear 0.04 xoffset -14
        linear 0.04 xoffset 14
        linear 0.04 xoffset -9
        linear 0.04 xoffset 9
        linear 0.04 xoffset -4
        linear 0.04 xoffset 4
        linear 0.05 xoffset 0

image bg cg_ning30:
    xysize (1920, 1080)
    fit "cover"
    "images/sprites/ningning_30.png"
    block:
        xoffset 0
        linear 0.04 xoffset -14
        linear 0.04 xoffset 14
        linear 0.04 xoffset -9
        linear 0.04 xoffset 9
        linear 0.04 xoffset -4
        linear 0.04 xoffset 4
        linear 0.05 xoffset 0
