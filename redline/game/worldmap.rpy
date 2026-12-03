# 世界地图导览 —— 主菜单「地图查看」入口
# 底图：gui/worldmap/map.jpg（1920x1097，铺满 1920x1080）
# 光点：gui/worldmap/dot.png
# 流程：点光点 → 该地点背景 + 两句 demo 对话 → 多版本则进选项页切背景 → 返回地图

init python:
    # (标识, 地点名, 光点x, 光点y, [该地点背景列表])
    # 光点坐标基于 1920x1080 屏幕；若对不准建筑，改这里的 x / y 即可。
    WM_SPOTS = [
        ("hospital", "医院", 540, 175, [
            "bg image14", "bg image15", "bg image28", "bg image20",
            "bg image21", "bg image18", "bg image25", "bg image26", "bg image27"]),
        ("university", "大学", 1250, 165, [
            "bg image1", "bg image22", "bg image2"]),
        ("xiaoshuai", "小帅家", 295, 400, ["bg image4"]),
        ("xiaomei", "小美家", 1600, 400, [
            "bg image7", "bg image8", "bg image23", "bg image33",
            "bg image9", "bg image10", "bg image24", "bg image19"]),
        ("restaurant", "餐厅", 600, 615, ["bg image6"]),
        ("street", "大街", 960, 595, [
            "bg image13", "bg image29", "bg image30", "bg image3",
            "bg image11", "bg image12", "bg image32", "bg image17"]),
        ("ningning", "宁宁家", 930, 880, [
            "bg image16", "bg image31", "bg cg_ning29", "bg cg_ning30"]),
        ("cinema", "电影院", 1560, 775, ["bg image5"]),
    ]
    wm_cur = 0
    wm_idx = 0

transform wm_glow:
    yoffset 0
    alpha 0.85
    linear 0.6 yoffset -10
    linear 0.6 alpha 1.0
    linear 0.6 yoffset 0
    linear 0.6 alpha 0.85
    repeat

screen world_map_screen():
    modal True

    add "gui/worldmap/map.jpg":
        xysize (1920, 1080)

    for i, spot in enumerate(WM_SPOTS):
        imagebutton:
            xpos spot[2]
            ypos spot[3]
            xanchor 0.5
            yanchor 0.5
            idle "gui/worldmap/dot.png"
            hover "gui/worldmap/dot.png"
            focus_mask True
            action [SetVariable("wm_cur", i), Jump("wm_spot")]
            at wm_glow

    textbutton "返回标题":
        xpos 60
        ypos 60
        text_size 30
        text_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]
        action Return()

screen wm_gallery(name, bgs):
    modal True

    add bgs[wm_idx]:
        xysize (1920, 1080)

    frame:
        xalign 0.5
        ypos 40
        background Solid("#00000099")
        padding (24, 10)
        text "[name]　[wm_idx+1]/[len(bgs)]":
            size 32
            color "#ffffff"

    if wm_idx > 0:
        textbutton "‹":
            xpos 40
            yalign 0.5
            text_size 80
            text_color "#ffffff"
            text_outlines [(2, "#000000", 0, 0)]
            action SetVariable("wm_idx", wm_idx - 1)

    if wm_idx < len(bgs) - 1:
        textbutton "›":
            xpos 1820
            yalign 0.5
            text_size 80
            text_color "#ffffff"
            text_outlines [(2, "#000000", 0, 0)]
            action SetVariable("wm_idx", wm_idx + 1)

    textbutton "返回地图":
        xalign 0.5
        ypos 990
        text_size 30
        text_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]
        action Return()

label world_map:
    call screen world_map_screen
    return

label wm_spot:
    $ _spot = WM_SPOTS[wm_cur]
    $ _bgs = _spot[4]
    $ wm_idx = 0
    scene expression _bgs[0]
    "这是一个demo，地图显示功能暂时还没有加到剧情里面。"
    "但是你可以在这里看背景海报"
    if len(_bgs) > 1:
        call screen wm_gallery(_spot[1], _bgs)
    jump world_map
