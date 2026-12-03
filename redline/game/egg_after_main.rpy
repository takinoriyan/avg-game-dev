# ============================================================
# 彩蛋：主线结束后 —— 「开发者测试室」
# 对话按《1.xlsx》彩蛋剧本表：宋梓豪 3 句 + 无名 2 句，背景 egg_1~egg_5
# 由 ending.rpy 的 label ending 在 last_ending == "main" 时 call 进入
# ============================================================

## 彩蛋说话人：开发者本人（金色名牌，与房东/主持人同级路人色）
define eg_song = Character("宋梓豪", color="#D8C48A")

## 彩蛋背景：4:3 照片黑底完整显示（letterbox），不裁人物
image bg egg_bg1 = Transform("images/egg/egg_1.jpg", xysize=(1920, 1080), fit="contain")
image bg egg_bg2 = Transform("images/egg/egg_2.jpg", xysize=(1920, 1080), fit="contain")
image bg egg_bg3 = Transform("images/egg/egg_3.jpg", xysize=(1920, 1080), fit="contain")
image bg egg_bg4 = Transform("images/egg/egg_4.jpg", xysize=(1920, 1080), fit="contain")
image bg egg_bg5 = Transform("images/egg/egg_5.jpg", xysize=(1920, 1080), fit="contain")

label egg_after_main:
    ## 开发者视角的第一层「戏中戏」：测试完游戏
    $ set_bgm(BGM_DEVSTUDIO, fadeout=0.5, fadein=2.0)   # 开发者彩蛋：循环 BGM
    scene bg egg_bg1 with fade
    eg_song "终于测试好游戏了"

    scene bg egg_bg2 with dissolve
    eg_song "休息一下吧"

    ## 异变开始
    scene bg egg_bg3 with dissolve
    eg_song "欸……"

    scene bg egg_bg4 with dissolve
    "……"

    ## 红线蔓延到现实：全场红眼
    play sound "audio/yiyi_stinger.wav"
    scene bg egg_bg5 with vpunch
    "这是什么……"
    $ set_bgm(None, fadeout=1.5)
    return
