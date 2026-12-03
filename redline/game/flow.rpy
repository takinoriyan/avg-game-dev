# 剧情流程（章节选择）界面 —— Ren'Py 原生设计
# 左：红线节点列表（主线 / 支线 两个标签页，可滚动）
# 右：当前场次的大图预览 + 标题 + 由该场分出的支线卡 + 进入按钮
# 背景：当前场次画面的强模糊版随选择切换（溶解过渡），压在单独的 "flowbg" 图层上
# 素材：gui/storymap/（tools/gen_flow_map.py + tools/gen_flow_ui.py 生成）；数据：flow_map.rpy

default flow_sel = "01"
default flow_tab = "main"

init python:
    ## 预览背景所在的独立图层（在 screens 之下、master 之上）
    if "flowbg" not in config.layers:
        config.layers.insert(config.layers.index("screens"), "flowbg")

    FLOW_BRANCH = {   # 主线场次 → 支线信息
        "04": {"n": 1, "name": "街头红灯", "choice": "闯过红灯"},
        "15": {"n": 2, "name": "缆车让路", "choice": "让宁宁先上车"},
        "32": {"n": 3, "name": "山路告白", "choice": "说出宁宁的好"},
    }
    FLOW_BRANCH_SUBS = {1: ["4-1"], 2: ["15-1", "15-2", "15-3", "15-4", "15-5", "15-6"],
                        3: ["32-1", "32-2"]}
    FLOW_BRANCH_FROM = {1: "04", 2: "15", 3: "32"}
    FLOW_SIDE_LAST = {"4-1", "15-6", "32-2"}
    FLOW_MAIN_END = "37"

    def flow_branch_n(sub):
        return {"4": 1, "15": 2, "32": 3}.get(sub.split("-")[0], 0)

    def flow_thumb_big(id):
        return FLOW_SCENES[id]["thumb"].replace("thumb_", "big_")

    def flow_blur(id):
        return FLOW_SCENES[id]["thumb"].replace("thumb_", "blur_")

    def flow_label(id):
        return side_label_name(id) if "-" in id else "ch" + id

    def flow_is_read(id):
        return side_seen(id) if "-" in id else chapter_seen(int(id))

    def flow_read_count(tab):
        ids = FLOW_SIDE_ORDER if tab == "side" else ["%02d" % n for n, _t in CHAPTERS]
        return sum(1 for i in ids if flow_is_read(i)), len(ids)

    def flow_bg_show(id, trans=True):
        """把 flowbg 图层切到 id 场次的模糊背景（同一张则不动）"""
        if getattr(store, "_flow_bg_cur", None) == id:
            return
        store._flow_bg_cur = id
        renpy.show("flowbg", what=Transform(flow_blur(id), size=(1920, 1080)),
                   layer="flowbg", zorder=0)
        if trans:
            renpy.transition(Dissolve(0.45), layer="flowbg")

    def flow_bg_clear():
        store._flow_bg_cur = None
        renpy.scene(layer="flowbg")
        renpy.transition(None, layer="flowbg")

    def flow_select(id):
        store.flow_sel = id
        flow_bg_show(id)

    def flow_close():
        flow_bg_clear()
        renpy.hide_screen("flow_page")

    class FlowTab(Action):
        """标签页：主线 / 支线；切换后选中该页第一个场次"""
        def __init__(self, tab, first):
            self.tab, self.first = tab, first
        def __call__(self):
            store.flow_tab = self.tab
            flow_select(self.first)
            renpy.restart_interaction()
        def get_selected(self):
            return store.flow_tab == self.tab
        def get_sensitive(self):
            return True

    class FlowSelect(Action):
        """列表行：更新当前选择 + 切换预览背景；get_selected 驱动行高亮"""
        def __init__(self, id):
            self.id = id
        def __call__(self):
            flow_select(self.id)
            renpy.restart_interaction()
        def get_selected(self):
            return store.flow_sel == self.id
        def get_sensitive(self):
            return True


## ── 样式 ────────────────────────────────────────────────
style flow_eyebrow:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(18)
    color "#e0607a"
    bold True

style flow_h1:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(62)
    color "#f6efe5"

style flow_meta:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(17)
    color "#a89f94"

style flow_stat:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(16)
    color "#bfb5a8"

## 标签页（主线 / 支线）
style flowtab_button is button:
    background None
    left_padding gui.scale(4)
    right_padding gui.scale(22)
    top_padding gui.scale(6)
    bottom_padding gui.scale(8)

style flowtab_button_hover is flowtab_button

style flowtab_text is gui_text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(26)
    color "#8c847b"
    bold True

style flowtab_hover_text is flowtab_text:
    color "#e9e1d5"

style flowtab_selected_text is flowtab_text:
    color "#f6efe5"

## 列表
style flowlist_vscrollbar is vscrollbar:
    xsize gui.scale(4)
    base_bar Solid("#ffffff1e")
    thumb Solid("#c9435a")
    unscrollable "hide"

style flowrow_button is button:
    background None
    xsize gui.scale(660)
    ysize gui.scale(62)
    left_padding gui.scale(10)
    right_padding gui.scale(14)

style flowrow_button_hover is flowrow_button:
    background Frame("gui/storymap/row_hover.png", Borders(10, 10, 10, 10))

style flowrow_button_selected is flowrow_button:
    background Frame("gui/storymap/row_sel.png", Borders(10, 10, 10, 10))

style flowrow_button_selected_hover is flowrow_button_selected

style flowrow_num is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(22)
    color "#e0607a"
    bold True
    yalign 0.5
    min_width gui.scale(56)
    text_align 1.0
    hover_color "#ffd9df"
    selected_color "#ffe3e8"

style flowrow_title is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(24)
    color "#cfc6bb"
    yalign 0.5
    hover_color "#f6efe5"
    selected_color "#ffffff"

style flowrow_loc is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(16)
    color "#8c847b"
    yalign 0.5
    hover_color "#bfb5a8"
    selected_color "#d8cfc3"

## 未读场次：更亮更粗
style flowrow_unread_num is flowrow_num:
    color "#ff8a9c"

style flowrow_unread_title is flowrow_title:
    color "#ffffff"
    bold True

style flowrow_group is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(17)
    color "#e0607a"
    bold True
    left_padding gui.scale(56)

## 标签（支线 / 结局）
style flowtag is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(14)
    color "#f0c9cf"
    background Frame("gui/storymap/tag_bg.png", Borders(10, 10, 10, 10))
    left_padding gui.scale(8)
    right_padding gui.scale(8)
    top_padding gui.scale(1)
    bottom_padding gui.scale(1)
    yalign 0.5

## 右栏信息
style flowp_eyebrow:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(20)
    color "#e0607a"
    bold True

style flowp_title:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(58)
    color "#f8f2e9"

style flowp_sub:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(19)
    color "#bfb5a8"

style flowp_lane:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(16)
    color "#a89f94"

## 支线卡
style flowbr_button is button:
    background Frame("gui/storymap/branch_card.png", Borders(16, 16, 16, 16))
    left_padding gui.scale(14)
    right_padding gui.scale(18)
    top_padding gui.scale(12)
    bottom_padding gui.scale(12)

style flowbr_button_hover is flowbr_button:
    background Frame("gui/storymap/branch_card_hover.png", Borders(16, 16, 16, 16))

style flowbr_num is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(16)
    color "#e0607a"
    bold True

style flowbr_name is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(28)
    color "#f6efe5"

style flowbr_note is text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(15)
    color "#a89f94"

## 按钮
style flowbtn_button is button:
    background Frame("gui/storymap/btn_wine.png", Borders(20, 20, 20, 20))
    left_padding gui.scale(34)
    right_padding gui.scale(34)
    top_padding gui.scale(12)
    bottom_padding gui.scale(12)

style flowbtn_button_hover is flowbtn_button:
    background Frame("gui/storymap/btn_wine_hover.png", Borders(20, 20, 20, 20))

style flowbtn_text is gui_text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(22)
    color "#fff6ee"
    bold True

style flowbtn_hover_text is flowbtn_text:
    color "#ffe3ea"

style flowghost_button is button:
    background Frame("gui/storymap/btn_ghost.png", Borders(12, 12, 12, 12))
    left_padding gui.scale(22)
    right_padding gui.scale(22)
    top_padding gui.scale(10)
    bottom_padding gui.scale(10)

style flowghost_button_hover is flowghost_button:
    background Frame("gui/storymap/btn_ghost_hover.png", Borders(12, 12, 12, 12))

style flowghost_text is gui_text:
    font "fonts/SourceHanSansLite.ttf"
    size gui.scale(18)
    color "#d8cfc3"

style flowghost_hover_text is flowghost_text:
    color "#ffffff"


## ── 组件 ────────────────────────────────────────────────
screen flow_row(id, title, tag=None):
    ## 列表行：红线段 + 节点 + 编号 + 标题 …… 标签 + 地点・时间
    button:
        style_prefix "flowrow"
        action FlowSelect(id)
        fixed:
            add Solid("#c9435a80", xsize=2, ysize=gui.scale(62)) xpos gui.scale(23)
            add ("gui/storymap/dot_on.png" if flow_sel == id else "gui/storymap/dot_off.png"):
                xpos gui.scale(0)
                yalign 0.5
            hbox:
                spacing gui.scale(14)
                yfill True
                null width gui.scale(50)
                text id:
                    style ("flowrow_unread_num" if not flow_is_read(id) else "flowrow_num")
                text title:
                    style ("flowrow_unread_title" if not flow_is_read(id) else "flowrow_title")
                    xsize gui.scale(230)
            hbox:
                xalign 1.0
                yfill True
                spacing gui.scale(8)
                if tag:
                    text tag:
                        style "flowtag"
                text (FLOW_SCENES[id]["loc"] + "・" + FLOW_SCENES[id]["time"]):
                    style "flowrow_loc"


screen flow_branch_card(sub):
    $ _b = FLOW_BRANCH[FLOW_BRANCH_FROM[flow_branch_n(sub)]]
    button:
        style_prefix "flowbr"
        action Start(side_label_name(sub))
        hbox:
            spacing gui.scale(18)
            add im.Scale(flow_thumb_big(sub), gui.scale(150), gui.scale(73)) yalign 0.5
            vbox:
                yalign 0.5
                spacing gui.scale(2)
                text "支线%d・%s" % (_b["n"], _b["name"]):
                    style "flowbr_num"
                text FLOW_SCENES[sub]["title"]:
                    style "flowbr_name"
                    size gui.scale(24)
                text "%d 个分场　独立结局" % len(FLOW_BRANCH_SUBS[_b["n"]]):
                    style "flowbr_note"


## ── 主界面 ──────────────────────────────────────────────
screen flow_page():
    modal True
    zorder 200

    on "show" action Function(flow_bg_show, flow_sel, False)
    on "hide" action Function(flow_bg_clear)

    add "gui/storymap/overlay_flow.png"

    ## ── 标题区 ──
    vbox:
        xpos gui.scale(110)
        ypos gui.scale(52)
        spacing gui.scale(4)
        text "故事脉络":
            style "flow_eyebrow"
        text "剧情流程":
            style "flow_h1"

    $ _rm, _tm = flow_read_count("main")
    $ _rs, _ts = flow_read_count("side")
    text "已读主线 %d / %d　　支线 %d / %d" % (_rm, _tm, _rs, _ts):
        style "flow_stat"
        xalign 1.0
        xoffset gui.scale(-110)
        yalign 0.0
        yoffset gui.scale(100)

    ## ── 左：标签页 + 列表 ──
    vbox:
        xpos gui.scale(92)
        ypos gui.scale(190)
        spacing gui.scale(6)

        hbox:
            spacing gui.scale(4)
            $ _on = Solid((0xd9, 0x47, 0x5f), ysize=gui.scale(3))
            $ _off = Solid((255, 255, 255, 34), ysize=gui.scale(3))
            vbox:
                spacing gui.scale(8)
                textbutton "主线  %d 场" % len(CHAPTERS):
                    style_prefix "flowtab"
                    action FlowTab("main", "01")
                if flow_tab == "main":
                    add _on xsize gui.scale(150)
                else:
                    add _off xsize gui.scale(150)
            vbox:
                spacing gui.scale(8)
                textbutton "支线  %d 分场" % len(FLOW_SIDE_ORDER):
                    style_prefix "flowtab"
                    action FlowTab("side", "4-1")
                if flow_tab == "side":
                    add _on xsize gui.scale(170)
                else:
                    add _off xsize gui.scale(170)

        viewport:
            ysize gui.scale(760)
            xsize gui.scale(680)
            mousewheel True
            draggable True
            scrollbars "vertical"
            style_prefix "flowlist"
            vbox:
                spacing gui.scale(2)
                if flow_tab == "main":
                    for _n, _t in CHAPTERS:
                        $ _id = "%02d" % _n
                        use flow_row(_id, FLOW_SCENES[_id]["title"],
                                     "支线" if _id in FLOW_BRANCH else ("结局" if _id == FLOW_MAIN_END else None))
                else:
                    for _bn in (1, 2, 3):
                        $ _b = FLOW_BRANCH[FLOW_BRANCH_FROM[_bn]]
                        null height gui.scale(10)
                        text "支线%d・%s　—　从第 %s 场「%s」分出" % (
                            _bn, _b["name"], FLOW_BRANCH_FROM[_bn], _b["choice"]):
                            style "flowrow_group"
                        for _sub in FLOW_BRANCH_SUBS[_bn]:
                            use flow_row(_sub, FLOW_SCENES[_sub]["title"],
                                         "结局" if _sub in FLOW_SIDE_LAST else None)

    ## ── 右：预览 ──
    fixed:
        xpos gui.scale(880)
        ypos gui.scale(190)
        xysize (gui.scale(930), gui.scale(780))

        add AlphaMask(im.Scale(flow_thumb_big(flow_sel), gui.scale(930), gui.scale(450)),
                      im.Scale("gui/storymap/round_mask.png", gui.scale(930), gui.scale(450))):
            yalign 0.0

        ## 标题块（左）+ 支线卡（右）同一行
        hbox:
            ypos gui.scale(484)
            xfill True
            vbox:
                xsize gui.scale(500)
                spacing gui.scale(6)
                text ("%s　%s・%s" % (flow_sel, FLOW_SCENES[flow_sel]["loc"], FLOW_SCENES[flow_sel]["time"])):
                    style "flowp_eyebrow"
                text FLOW_SCENES[flow_sel]["title"]:
                    style "flowp_title"
                if flow_sel in FLOW_BRANCH:
                    $ _b = FLOW_BRANCH[flow_sel]
                    text "此处的选择会分出支线%d・%s（%s）" % (_b["n"], _b["name"], _b["choice"]):
                        style "flowp_lane"
                elif "-" in flow_sel:
                    $ _bn = flow_branch_n(flow_sel)
                    text "所属支线%d・%s　—　%2d / %d" % (
                        _bn, FLOW_BRANCH[FLOW_BRANCH_FROM[_bn]]["name"],
                        FLOW_BRANCH_SUBS[_bn].index(flow_sel) + 1, len(FLOW_BRANCH_SUBS[_bn])):
                        style "flowp_lane"
                else:
                    text ("全剧终　主线结局" if flow_sel == FLOW_MAIN_END
                          else "主线场次 %s / %d" % (flow_sel, len(CHAPTERS))):
                        style "flowp_lane"
            hbox:
                xalign 1.0
                if flow_sel in FLOW_BRANCH:
                    $ _b = FLOW_BRANCH[flow_sel]
                    use flow_branch_card(FLOW_BRANCH_SUBS[_b["n"]][0])

        hbox:
            yalign 1.0
            spacing gui.scale(14)
            textbutton ("进入本分场" if "-" in flow_sel else "进入第 %s 场" % flow_sel):
                style_prefix "flowbtn"
                action Start(flow_label(flow_sel))
            if flow_tab == "main" and flow_sel != "01":
                textbutton "从第 01 场开始":
                    style_prefix "flowghost"
                    action Start("ch01")

        hbox:
            xalign 1.0
            yalign 1.0
            spacing gui.scale(10)
            textbutton "翌日・夜路　玩法试玩":
                style_prefix "flowghost"
                action Start("yiyi_demo")
            textbutton "返回":
                style_prefix "flowghost"
                action Function(flow_close)

    key "game_menu" action Function(flow_close)
