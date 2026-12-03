# 结局页 —— 全剧结束后展示，而不是回到开头
# 由 script.rpy 最后一行的 `jump ending` 进入

image bg black = Solid("#000000")

screen end_card():
    modal True

    add "bg black"

    ## 标题区
    vbox:
        xalign 0.5
        yalign 0.38
        spacing gui.scale(26)
        text "红  线":
            xalign 0.5
            size gui.scale(110)
            color "#f0ece6"
            font "fonts/SourceHanSansLite.ttf"
        text "— 完 —":
            xalign 0.5
            size gui.scale(38)
            color "#8d8d8d"
            font "fonts/SourceHanSansLite.ttf"

    ## 底部选项
    vbox:
        xalign 0.5
        yalign 0.80
        spacing gui.scale(6)
        textbutton "重新开始":
            action Start()
            xalign 0.5
        textbutton "返回标题":
            action MainMenu(confirm=False)
            xalign 0.5
        textbutton "退出游戏":
            action Quit(confirm=False)
            xalign 0.5

    ## 角落提示
    text "感谢游玩":
        xalign 0.5
        yalign 0.95
        size gui.scale(20)
        color "#5a5a5a"


label ending:
    $ set_bgm(None, fadeout=2.0)
    ## 彩蛋：主线结局结束后进入「开发者测试室」（见 egg_after_main.rpy）
    if persistent.last_ending == "main":
        call egg_after_main
        $ set_bgm(None, fadeout=2.0)
    scene bg black with Dissolve(1.5)
    $ renpy.pause(1.0, hard=True)
    call screen end_card
    return
