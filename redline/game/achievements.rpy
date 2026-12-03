# ============================================================
# 成就系统
# 达成成就后右下角弹出提示框（带配图），约 5 秒后自动消失。
# 每次达成都会弹出；达成记录同时保存在 persistent 中。
#
# 用法：在任意剧本/label 中调用  $ ach_grant("成就key")
# 新增成就：在下方 ACHIEVEMENTS 表里加一行即可
# （配图可选，放 game/images/achievements/ 下，无图则不显示图框）。
# ============================================================

## 已达成的成就（持久化，跨周目保留）
default persistent.achievements = set()

## 成就定义表：key → (标题, 描述, 配图路径)
define ach.ACHIEVEMENTS = {
    "yiyi_player": ("翌日玩家", "完成了「翌日・夜路」", "images/achievements/ach_yiyi_player.png"),
    "speed_bump":  ("我还以为是减速带呢", "被货车撞死", "images/achievements/ach_speed_bump.jpg"),
}

init python:
    def ach_grant(key):
        """达成成就：右下角弹出提示框（每次达成都会弹出）。"""
        persistent.achievements.add(key)
        name, desc, img = ach.ACHIEVEMENTS.get(key, (key, "", None))
        renpy.show_screen("ach_popup", name=name, desc=desc, img=img)

## 弹框动画：从右侧滑入 → 停留 → 淡出（总时长约 5.1s，与 timer 配合）
transform ach_popup_life:
    xoffset 560 alpha 0.0
    easein 0.35 xoffset 0 alpha 1.0
    pause 4.4
    easeout 0.4 xoffset 80 alpha 0.0

## 配图：统一裁成 72×72 方块（居中裁满，短图放大对齐）
transform ach_thumb:
    xysize (72, 72)
    fit "cover"
    align (0.5, 0.5)

screen ach_popup(name, desc, img=None):
    zorder 900
    frame at ach_popup_life:
        xpos 0.995 xanchor 1.0
        ypos 0.985 yanchor 1.0
        background Frame("#141019e8", 12, 12)
        padding (18, 14)
        hbox spacing 14 yfill True:
            if img:
                add Transform(img) at ach_thumb
            vbox spacing 4 yalign 0.5:
                text "成就解锁":
                    size 16
                    color "#d43a3a"
                    bold True
                text name:
                    size 26
                    color "#f5efe8"
                    bold True
                if desc:
                    text desc:
                        size 17
                        color "#a89f94"
    timer 5.0 action Hide("ach_popup")
