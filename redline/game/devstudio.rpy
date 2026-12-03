# 开发者工作室 —— 元彩蛋场景（数据驱动，来源：工作簿1.xlsx 台词表）
# 三个入口：
#   1) 首次达成「红灯下的撞击」结局后 → DEV_SCENE_CRASH → 游戏结束页
#   2) 首次达成「山路告白」结局后     → DEV_SCENE_CONFESS → 游戏结束页
#   3) 主菜单右下角点击光标          → dev_studio（创作者工作室）→ 返回标题

## ── 持久变量：只播一次的标记 ─────────────────────────────────
default persistent.dev_scenes_seen = set()

## ── 角色 ────────────────────────────────────────────────────
define dev_sz  = Character("宋梓豪", who_color="#E8703F")
define dev_yl  = Character("宋雅琳", who_color="#E58BA8")
define dev_zc  = Character("张聪",   who_color="#7CC08F")
define dev_zxs = Character("朱肖尚", who_color="#D8C48A")
define dev_lmy = Character("李沐阳", who_color="#5B8FD6")
define dev_gsh = Character("郭姝涵", who_color="#A98BD4")
define dev_zjy = Character("钟家沂", who_color="#6EC6C0")
define dev_narr = Character(None)

## ── 立绘注册：按文件实际像素高归一化到统一显示高度 ───────────
init python:
    DEV_H = 1260.0
    DEV_SPRITE_DIR = "images/devstudio/"
    DEV_SPRITES = {
        # (人物代码, 编号) : (文件名, 源图高)
        ("sz",  "01"): ("songzihao_01.png", 1829),
        ("sz",  "02"): ("songzihao_02.png", 1881),
        ("sz",  "03"): ("songzihao_03.png", 1881),
        ("sz",  "04"): ("songzihao_04.png", 1881),
        ("sz",  "05"): ("songzihao_05.png", 1881),
        ("sz",  "06"): ("songzihao_06.png", 1881),
        ("sz",  "07"): ("songzihao_07.png", 1881),
        ("sz",  "08"): ("songzihao_08.png", 1881),
        ("sz",  "09"): ("songzihao_09.png", 768),
        ("yl",  "01"): ("songyalin_01.png", 1792),
        ("yl",  "02"): ("songyalin_02.png", 1707),
        ("yl",  "03"): ("songyalin_03.png", 1792),
        ("yl",  "04"): ("songyalin_04.png", 1707),
        ("yl",  "05"): ("songyalin_05.png", 1707),
        ("zc",  "01"): ("zhangcong_01.png", 1792),
        ("zc",  "02"): ("zhangcong_02.png", 1792),
        ("zc",  "03"): ("zhangcong_03.png", 1792),
        ("zc",  "04"): ("zhangcong_04.png", 1792),
        ("zc",  "05"): ("zhangcong_05.png", 1792),
        ("zc",  "06"): ("zhangcong_06.png", 1792),
        ("zxs", "01"): ("zhuxiaoshang_01.png", 1714),
        ("zxs", "02"): ("zhuxiaoshang_02.png", 1714),
        ("zxs", "03"): ("zhuxiaoshang_03.png", 1908),
        ("zxs", "04"): ("zhuxiaoshang_04.png", 1714),
        ("zxs", "05"): ("zhuxiaoshang_05.png", 1908),
        ("zxs", "06"): ("zhuxiaoshang_06.png", 1714),
        ("lmy", "01"): ("limuyang_01.png", 1536),
        ("lmy", "02"): ("limuyang_02.png", 1536),
        ("lmy", "03"): ("limuyang_03.png", 1536),
        ("lmy", "04"): ("limuyang_04.png", 1536),
        ("lmy", "05"): ("limuyang_05.png", 1536),
        ("lmy", "06"): ("limuyang_06.png", 1536),
        ("gsh", "01"): ("guoshuhan_01.png", 1707),
        ("gsh", "02"): ("guoshuhan_02.png", 1707),
        ("gsh", "03"): ("guoshuhan_03.png", 1707),
        ("gsh", "04"): ("guoshuhan_04.png", 1707),
        ("gsh", "05"): ("guoshuhan_05.png", 1707),
        ("zjy", "01"): ("zhongjiayi_01.png", 1200),
        ("zjy", "02"): ("zhongjiayi_02.png", 1200),
        ("zjy", "03"): ("zhongjiayi_03.png", 1200),
    }

    def dev_sprite_image(key):
        """注册/返回单张立绘的 Ren'Py 图名，如 devsz 09"""
        fname, h = DEV_SPRITES[key]
        zoom = DEV_H / h
        return Transform(DEV_SPRITE_DIR + fname, zoom=zoom)

    for _k, (_f, _h) in DEV_SPRITES.items():
        renpy.image("dev" + _k[0] + " " + _k[1],
                    Transform(DEV_SPRITE_DIR + _f, zoom=DEV_H / _h))

## ── 背景与位置 ──────────────────────────────────────────────
image devbg1 = Transform("images/devstudio/bg1.png", xysize=(1920, 1080), fit="cover")
image devbg2 = Transform("images/devstudio/bg2.png", xysize=(1920, 1080), fit="cover")
image devbg3 = Transform("images/devstudio/bg3.png", xysize=(1920, 1080), fit="cover")

## 立绘统一下沉 1/3（420px，显示高 1260），让人物只露出上部约 2/3
transform dev_center:
    xcenter 0.50 yalign 1.0 yoffset 420
transform dev_left:
    xcenter 0.30 yalign 1.0 yoffset 420
transform dev_right:
    xcenter 0.74 yalign 1.0 yoffset 420
transform dev_left2:
    xcenter 0.22 yalign 1.0 yoffset 420
transform dev_co1:
    xcenter 0.58 yalign 1.0 yoffset 420
transform dev_co2:
    xcenter 0.87 yalign 1.0 yoffset 420

## 抖动特效（整层 master）
transform dev_shake:
    xoffset 0
    linear 0.04 xoffset -14
    linear 0.04 xoffset 14
    linear 0.04 xoffset -9
    linear 0.04 xoffset 9
    linear 0.04 xoffset -4
    linear 0.04 xoffset 4
    linear 0.05 xoffset 0

## ── 场景数据 ────────────────────────────────────────────────
## 每条：(who, img, 台词, [(co_who, co_img), ...], bg, fx)
## who=None → 旁白；co 双人 → 三人同屏；bg 缺省沿用当前；fx="shake" 抖动
define DEV_SCENE_CRASH = [
    ("sz",  "09", "我x！！我敲了这么久的代码你就玩这么两下？？？", [], "2", None),
    ("zjy", "02", "诶？……这不是你故意设定的恶趣味吗？", [("sz", "09")], None, None),
    ("sz",  "02", "嘿嘿，这不是avg游戏常要的开局杀吗！", [("zjy", "02")], None, None),
    ("zjy", "03", "……", [("sz", "02")], None, None),
    ("yl",  "05", "原来不是为了向大家普及交通安全的重要性吗？？？", [("zjy", "03")], None, None),
    ("lmy", "04", "这算不算另一种意义的jumpscare呢？", [("yl", "05")], None, None),
    ("yl",  "03", "应该也算吧。", [("zjy", "03")], None, None),
    ("zjy", "03", "……", [("sz", "03")], None, None),
    ("sz",  "06", "好了好了对你没什么说的了，快去解锁正常的结局吧。", [("zjy", "03")], None, None),
]

define DEV_SCENE_CONFESS = [
    ("gsh", "03", "看样子你很懂吗……", [], "2", None),
    ("gsh", "04", "去解锁更多结局吧。", [], None, None),
    ("zc",  "06", "可以点击开局页面的剧情流程", [("gsh", "02")], "1", None),
    ("zc",  "05", "在这里可以看到更多的剧情走向", [("gsh", "02")], None, None),
    ("gsh", "05", "一起解锁全新的故事吧！", [("zc", "05")], "2", None),
    ("zxs", "02", "好哦！！！", [("zc", "05")], None, None),
]

define DEV_SCENE_STUDIO = [
    (None, None, "这里是创作者工作室", [], "2", None),
    (None, None, "创作者正忙的不可开交", [], None, None),
    ("sz",  "09", "干活干活干活了！！！只要干不完就往死里干", [], None, None),
    ("lmy", "02", "老大慢点慢点慢点", [("sz", "09")], None, "shake"),
    ("zxs", "02", "老大歇一会儿吧歇一会儿", [("sz", "09")], None, None),
    ("yl",  "02", "我不行了这个图怎么去水印啊", [("sz", "09")], None, None),
    ("zjy", "01", "你选这个选项就好了", [("sz", "09")], None, None),
    ("yl",  "04", "哦哦哦", [("zjy", "01")], None, None),
    ("zc",  "01", "这里是开发者工作室", [], None, None),
    ("gsh", "02", "我们会对你的游玩进行一定提示", [("zc", "01")], None, None),
    ("gsh", "02", "……", [("zc", "01")], None, None),
    ("sz",  "09", "你俩也给我过来干活！！！", [("zc", "01"), ("gsh", "02")], None, "shake"),
    ("sz",  "09", "所有人发出了巨大声的惨叫", [], None, None),
    (None, None, "出现一个返回标题的选项", [], None, None),
]

define DEV_SPEAKERS = {
    "sz": dev_sz, "yl": dev_yl, "zc": dev_zc, "zxs": dev_zxs,
    "lmy": dev_lmy, "gsh": dev_gsh, "zjy": dev_zjy,
}

## ── 通用播放器 ──────────────────────────────────────────────
label dev_play_scene(steps):
    $ set_bgm(BGM_DEVSTUDIO, fadeout=1.0, fadein=2.0)   # 开发者工作室彩蛋：循环 BGM
    python:
        import os
        _skip = int(os.environ.get("RB_DEV_STEP", "0") or 0)
        # 彩蛋场景禁用快进：防止玩家按住 Ctrl 把彩蛋瞬间跳完而毫无感知
        _was_skipping = renpy.store._skipping
        renpy.store._skipping = False
        renpy.stop_skipping()
        cur_bg = None
        shown = {}   # tag -> (img, pos) 便于判断是否需要重show

        for _idx, (who, img, text, cos, bg, fx) in enumerate(steps):

            if bg and bg != cur_bg:
                renpy.transition(Dissolve(0.5), layer="master")
                renpy.scene()
                renpy.show("devbg" + bg)
                cur_bg = bg
                shown = {}

            if fx == "shake":
                renpy.show_layer_at([dev_shake], "master")
                renpy.pause(0.35)
                renpy.show_layer_at([], "master", reset=True)

            if who:
                tag = "dev" + who
                pos = "dev_left2" if len(cos) >= 2 else ("dev_left" if cos else "dev_center")
                want = (img, pos)
                if shown.get(tag) != want:
                    renpy.show(tag + " " + img, at_list=[globals()[pos]], tag=tag)
                    shown[tag] = want
                # 并存立绘：双人/单人都排右侧
                co_pos = ["dev_co1", "dev_co2"] if len(cos) >= 2 else ["dev_right"]
                for i, (cwho, cimg) in enumerate(cos):
                    ctag = "dev" + cwho
                    cwant = (cimg, co_pos[i])
                    if shown.get(ctag) != cwant:
                        renpy.show(ctag + " " + cimg, at_list=[globals()[co_pos[i]]], tag=ctag)
                        shown[ctag] = cwant
                # 表格语义：本行没提到的角色退场
                keep = set(["dev" + who] + ["dev" + c[0] for c in cos])
                for t in [t for t in shown if t not in keep]:
                    renpy.hide(t)
                    del shown[t]
                renpy.transition(Dissolve(0.30), layer="master")
                speaker = DEV_SPEAKERS[who]
            else:
                speaker = dev_narr

            if _idx >= _skip:
                renpy.say(speaker, text)

        # 恢复快进设置；不在此清屏：场景1/2由 ending 的黑屏接管；场景3保留背景给返回标题界面
        renpy.store._skipping = _was_skipping
    return

## ── 三个入口 label ──────────────────────────────────────────
label dev_check_crash:
    $ ach_grant("speed_bump")  # 成就：我还以为是减速带呢（仅撞车死亡分支会进此 label）
    call dev_play_scene(DEV_SCENE_CRASH)
    return

label dev_check_confess:
    call dev_play_scene(DEV_SCENE_CONFESS)
    return

label dev_studio:
    call dev_play_scene(DEV_SCENE_STUDIO)
    call screen dev_studio_return
    return

## ── 结尾返回标题选项 ────────────────────────────────────────
screen dev_studio_return():
    modal True
    add Solid("#0000008c")

    textbutton "返回标题":
        xalign 0.5
        yalign 0.90
        action [Function(set_bgm, None, fadeout=1.0), MainMenu(confirm=False)]
