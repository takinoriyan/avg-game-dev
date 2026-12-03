# 由 tools/build_script.py 自动生成：章节列表与已读进度

init -2 python:
    CHAPTERS = [
        (1, "大学校园・白天"),
        (2, "咖啡厅・白天"),
        (3, "小帅卧室・夜晚"),
        (4, "街头斑马线边・白天"),
        (5, "咖啡厅・白天"),
        (6, "电影院・夜晚"),
        (7, "餐厅・夜晚"),
        (8, "小美卧室・夜晚"),
        (9, "小美家客厅・夜晚"),
        (10, "小美卧室・夜晚"),
        (11, "浴室・夜晚"),
        (12, "小美卧室・夜晚"),
        (13, "露台・夜晚"),
        (14, "山脚游乐场・白天"),
        (15, "缆车・白天"),
        (16, "城市街景・白天"),
        (17, "医院走廊・白天"),
        (18, "小美卧室・夜晚"),
        (19, "宁宁卧室・夜晚"),
        (20, "郊外山路・白天・回忆"),
        (21, "救护车内・白天・回忆"),
        (22, "抢救室门外・白天"),
        (23, "宁宁卧室・夜晚"),
        (24, "小美卧室・夜晚"),
        (25, "郊外山路・白天・回忆"),
        (26, "小美卧室・夜晚"),
        (27, "回忆蒙太奇"),
        (28, "小美卧室・夜晚"),
        (29, "医生办公室・白天"),
        (30, "医院门口・白天"),
        (31, "医生办公室・白天"),
        (32, "郊外山路・白天・回忆"),
        (33, "学校食堂・白天・回忆"),
        (34, "咖啡厅・白天"),
        (35, "小美卧室・夜晚"),
        (36, "医生办公室・白天"),
        (37, "小美家客厅・白天"),
    ]

    SIDE_CHAPTERS = [   # (支线号, 分场id, 标题)
        (1, "4-1", "街头斑马线边・白天"),
        (2, "15-1", "缆车・白天"),
        (2, "15-2", "小美卧室・夜晚"),
        (2, "15-3", "宁宁卧室门外・夜晚"),
        (2, "15-4", "宁宁卧室・夜晚"),
        (2, "15-5", "小美卧室・夜晚"),
        (2, "15-6", "支线分场 15-6"),
        (3, "32-1", "郊外山路・白天・回忆"),
        (3, "32-2", "郊外山路・白天・回忆"),
    ]

    SIDE_NAMES = {1: '支线一・街头红灯', 2: '支线二・缆车让路', 3: '支线三・山路告白'}

    def _mark_chapter(label_name, abnormal):
        if label_name and label_name.startswith("ch") and label_name[2:].isdigit():
            seen = set(persistent.seen_chapters or ())
            seen.add(int(label_name[2:]))
            persistent.seen_chapters = seen
        if label_name and label_name.startswith("side_"):
            sub = label_name[len("side_"):].replace("_", "-")
            seen = set(persistent.seen_sides or ())
            seen.add(sub)
            persistent.seen_sides = seen

    config.label_callbacks.append(_mark_chapter)

    def chapter_seen(n):
        return n in (persistent.seen_chapters or ())

    def chapter_label(n, title):
        return str(n).zfill(2) + "  " + title + ("　已读" if chapter_seen(n) else "")

    def side_seen(sub):
        return sub in (persistent.seen_sides or ())

    def side_label_name(sub):
        return "side_" + sub.replace("-", "_")

    def side_ensure_bg(img):
        """从剧情流程页直进支线时屏上没有背景：兜底补一张（主线正常跳入时 bg 已在显示，不动）。"""
        if "bg" not in renpy.get_showing_tags("master"):
            renpy.scene("bg")
            renpy.show("bg " + img, tag="bg")
