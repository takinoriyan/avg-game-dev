# ============================================================
# 翌日（つぐのひ式）玩法段落 —— 单文件自包含版
# ------------------------------------------------------------
# 借鉴《翌日》的极简机制，作为剧情中的一段插入：
#   · 按住 ←（或 A，或按住鼠标左键）向左走，松开就停下
#   · 停下越久，「侵蚀」越深；停下超过 2 秒，身后的脚步声也会停……
#   · 侵蚀满 100 → 被夜色吞没，本段重走
#   · 走到终点 → 终章抉择 → 两个结局，之后回到主线剧情
#
# ── 插入方法 ─────────────────────────────────────────────
# 在剧本（script.rpy）任意位置加一行（缩进 4 格）：
#       call yiyi_segment
# 本段结束后自动回到主线；结果记录在 YIYI.result（'good' / 'bad'）
# 和 persistent.yiyi_endings 集合里，供后续剧情分支使用。
#
# ── 试玩 ────────────────────────────────────────────────
# 主菜单右下角有「翌日・夜路」按钮（本文件自动挂载），可直接试玩。
#
# ── 素材 ────────────────────────────────────────────────
# 背景卷轴 game/images/yiyi/road.png、音效 game/audio/yiyi_*.wav
# 首次启动时自动从内嵌数据释放（已存在则不覆盖）。
# 美术到位后整张替换 road.png 即可（宽 = YIYI_LEN_PX，高 1080）。
#
# 参数可调：YIYI_SPEED / YIYI_LEN_PX / YIYI_STOP_RATE / YIYI_EVENTS
# ============================================================

init -1 python:

    import math
    import time as _yiyi_time

    try:
        import pygame_sdl2 as _yiyi_pg
        import pygame_sdl2.key as _yiyi_pgkey
        import pygame_sdl2.mouse as _yiyi_pgmouse
    except Exception:
        _yiyi_pg = None

    # ---------------- 可调参数 ----------------
    YIYI_PLAYER_X = 460       # 玩家立绘固定屏幕位置（x 锚点居中，相对靠左）
    YIYI_SPEED = 280.0        # 行走速度（像素/秒）
    YIYI_LEN_PX = 4480.0      # 本段要走的总路程（像素，= 卷轴图宽 6400 - 屏宽 1920：走到终点时图右缘正好贴屏幕右缘）
    YIYI_STOP_RATE = 3.0      # 停下时侵蚀增速（/秒）
    YIYI_WALK_CALM = 2.5      # 行走时侵蚀回复（/秒）
    YIYI_ROAD_W = 6400.0      # 卷轴背景总宽（红线图层右缘与它对齐）

    # 3号槽位（宁宁ex）：第一次闪灯后累计两次「点击」→ 快速横穿屏幕
    YIYI_SLOT3_SECS = 1.0     # 从左到右用时（秒）
    YIYI_SLOT3_X0 = -420.0    # 出发点（屏幕外）
    YIYI_SLOT3_X1 = 2340.0    # 终点（屏幕外）
    YIYI_SLOT3_TOP = 180      # 顶部位置（屏幕高的 1/6）
    YIYI_SLOT3_BOT = 864      # 底部位置（距底 1080 的 1/5）
    YIYI_SLOT3_ZOOM = (YIYI_SLOT3_BOT - YIYI_SLOT3_TOP) / 1536.0  # 宁宁ex.png 高 1536
    YIYI_GHOST_NORM = 1600.0 / 768.0  # 身后男人新旧立绘高度衔接（旧 1600 → 新 768）

    # 玩法状态（单例）
    class YiyiState(object):

        def __init__(self):
            self.reset(0.0)
            self.auto_hold = False        # 自动化测试用

        def reset(self, corrupt):
            self.corrupt = corrupt        # 侵蚀度 0-100
            self.scroll = 0.0             # 已走像素
            self.dist = 0.0               # 路程百分比
            self.now = 0.0                # 上次 tick 时刻
            self.holding = False
            self.last_key = -99.0         # 最近一次方向键事件
            self.steps = 0                # 脚步声计数
            self.stop_t = 0.0             # 连续停下时长
            self.stop_flag = False        # 本次「停步低语」是否已触发
            self.flash = 0.0              # 闪屏剩余秒数
            self.flash_col = "#ffffff"
            self.shake = 0.0              # 抖动剩余秒数
            self.dark = False             # 路程后半是否压暗
            self.msg = None               # (文字, 消失时刻)
            self.hint_until = 0.0
            self.ghost_on = False
            self.ghost_x = 0.0            # 人影世界坐标（px，对应卷轴位置）
            self.ghost_y = 990
            self.ghost_zoom = 0.5
            self.ghost_speed = 30.0
            self.campx = 0.0              # 终章运镜：镜头左移量（px）
            self.campx_target = 0.0       # 镜头左移目标量
            self.ghost_alpha = 1.0        # 人影透明度（终章淡出用）
            self.finale_t = 0.0           # 终章运镜起始时刻
            self.event_flags = set()
            self.phase = 'walk'           # walk / finale / dead / arrived
            self.result = None            # good / bad
            self.count_clicks = False     # 闪灯后是否在等待两次点击
            self.clicks = 0               # 闪灯后已累计的点击次数
            self._held_prev = False       # 上一帧是否按住（用于识别「点击」）
            self.slot3_on = False         # 3号槽位是否正在横穿
            self.slot3_t0 = 0.0           # 横穿起始时刻
            self.slot3_x = YIYI_SLOT3_X0  # 当前屏幕 x（锚点居中）

    YIYI = YiyiState()

    def yiyi_keydown():
        YIYI.last_key = _yiyi_time.time()

    def yiyi_held():
        d = YIYI
        if d.auto_hold:
            return True
        if _yiyi_pg is not None:
            # SDL 键盘状态：真实反映「按住」
            try:
                ks = _yiyi_pg.key.get_pressed()
                n = len(ks)
                checks = [_yiyi_pg.K_LEFT, _yiyi_pg.K_a]
                try:
                    checks.append(_yiyi_pg.key.get_scancode_from_key(_yiyi_pg.K_LEFT))
                except Exception:
                    pass
                for k in checks:
                    if 0 <= k < n and ks[k]:
                        return True
            except Exception:
                pass
            # 按住鼠标左键也能走
            try:
                mb = _yiyi_pg.mouse.get_pressed()
                if mb and mb[0]:
                    return True
            except Exception:
                pass
        # 兜底：0.35s 内有方向键事件（连打也行）
        return (_yiyi_time.time() - d.last_key) < 0.35

    def yiyi_bob():
        # 行走时的轻微起伏
        if YIYI.holding:
            return int(-abs(math.sin(YIYI.scroll * 0.05)) * 6)
        return 0

    def yiyi_shake():
        d = YIYI
        if d.shake > 0:
            t = _yiyi_time.time()
            return int(7 * d.shake * math.sin(t * 67)), int(5 * d.shake * math.cos(t * 83))
        return 0, 0

    def yiyi_tick():
        d = YIYI
        t = _yiyi_time.time()

        # 终章运镜：镜头左移把人影推到画面中心，再缓缓淡出
        if d.phase == 'finale':
            ft = t - d.finale_t
            prog = min(1.0, ft / 2.2)
            prog = prog * prog * (3.0 - 2.0 * prog)     # smoothstep 缓入缓出
            d.campx = d.campx_target * prog
            if ft >= 3.0:                                # 运镜完成，开始淡出
                d.ghost_alpha = max(0.0, 1.0 - (ft - 3.0) / 2.4)
            if ft >= 5.8:
                d.phase = 'arrived'
                return 'arrived'
            renpy.restart_interaction()
            return None

        if d.phase != 'walk':
            return None

        dt = 0.04 if d.now == 0.0 else min(0.15, t - d.now)
        d.now = t

        held = yiyi_held()
        d.holding = held

        # 3号槽位触发：第一次闪灯后，累计两次「点击」（按下行走键 / 按下鼠标）
        if held and not d._held_prev:
            if d.count_clicks:
                d.clicks += 1
                if d.clicks >= 2:
                    d.count_clicks = False
                    d.slot3_on = True
                    d.slot3_t0 = t
                    d.slot3_x = YIYI_SLOT3_X0
                    renpy.sound.play("audio/yiyi_whisper.wav")
        d._held_prev = held

        # 3号槽位横穿动画：约 1 秒从屏幕左边冲到右边
        if d.slot3_on:
            prog = (t - d.slot3_t0) / YIYI_SLOT3_SECS
            if prog >= 1.0:
                d.slot3_on = False
            else:
                d.slot3_x = YIYI_SLOT3_X0 + prog * (YIYI_SLOT3_X1 - YIYI_SLOT3_X0)

        if held:
            d.scroll += YIYI_SPEED * dt
            d.dist = min(100.0, d.scroll / YIYI_LEN_PX * 100.0)
            d.corrupt = max(0.0, d.corrupt - YIYI_WALK_CALM * dt)
            d.stop_t = 0.0
            d.stop_flag = False
            if int(d.scroll / 150.0) != d.steps:
                d.steps = int(d.scroll / 150.0)
                renpy.sound.play("audio/yiyi_step.wav")
        else:
            d.stop_t += dt
            d.corrupt = min(100.0, d.corrupt + YIYI_STOP_RATE * dt)
            if d.stop_t > 2.0 and not d.stop_flag:
                d.stop_flag = True
                d.corrupt = min(100.0, d.corrupt + 4.0)
                renpy.sound.play("audio/yiyi_whisper.wav")
                d.msg = ("身后的脚步声，也停了。", t + 2.8)

        # 心跳：侵蚀高时出现
        if d.corrupt >= 55 and not getattr(d, 'heart_on', False):
            d.heart_on = True
            renpy.music.play("audio/yiyi_heartbeat.wav", channel="heart", loop=True)
        elif d.corrupt < 45 and getattr(d, 'heart_on', False):
            d.heart_on = False
            renpy.music.stop(channel="heart")

        # 人影：始终跟在角色左后方（绝不会走到角色右侧）；你停下时它跟得最快
        if d.ghost_on:
            pw = d.scroll + YIYI_PLAYER_X          # 角色的世界坐标
            d.ghost_x += d.ghost_speed * (3.0 if not held else 1.0) * dt
            gap = pw - d.ghost_x                   # 间距（正值 = 在角色左侧）
            if gap < 150:                          # 最近 150px，绝不越过角色
                d.ghost_x = pw - 150
                gap = 150
            elif gap > 260:                        # 落后太多就自动跟上来（完整保持在画面内、角色左侧）
                d.ghost_x = pw - 260
                gap = 260
            if gap < 220:                          # 贴得太近 → 侵蚀加快
                d.corrupt = min(100.0, d.corrupt + 2.0 * dt)

        # 闪屏 / 抖动衰减
        d.flash = max(0.0, d.flash - dt * 2.2)
        d.shake = max(0.0, d.shake - dt)

        # 路程事件
        for dist, fn in YIYI_EVENTS:
            if d.dist >= dist and dist not in d.event_flags:
                d.event_flags.add(dist)
                fn()

        # 终止条件
        if d.corrupt >= 100.0:
            d.phase = 'dead'
            return 'dead'
        if d.dist >= 100.0:
            if d.ghost_on:
                # 终章：镜头左移，让左后方的男人走到画面中心
                d.phase = 'finale'
                d.holding = False
                d.msg = None
                d.finale_t = t
                gx = d.ghost_x - d.scroll
                d.campx_target = max(320.0, 960.0 - gx)
                renpy.sound.play("audio/yiyi_whisper.wav")
                return None
            d.phase = 'arrived'
            return 'arrived'

        renpy.restart_interaction()
        return None

    # ---------------- 沿途异变事件 ----------------
    def yiyi_msg(text, secs=2.6):
        YIYI.msg = (text, _yiyi_time.time() + secs)

    def _ev_ghost(x_off, speed):
        YIYI.ghost_on = True
        YIYI.ghost_x = YIYI.scroll + x_off
        YIYI.ghost_speed = speed

    def _ev_lamp():
        YIYI.flash = 0.45
        YIYI.flash_col = "#dfe6ff"
        YIYI.count_clicks = True       # 从这次闪灯起，开始等待两次点击
        YIYI.clicks = 0
        yiyi_msg("路灯闪了一下。")

    def _ev_ghost1():
        # 第一次出现：从角色左后方现身，缓缓跟进
        YIYI.ghost_on = True
        YIYI.ghost_zoom = 0.44
        YIYI.ghost_speed = 30.0
        YIYI.ghost_x = YIYI.scroll + YIYI_PLAYER_X - 260
        renpy.sound.play("audio/yiyi_whisper.wav")
        yiyi_msg("身后……传来了脚步声。")

    def _ev_dark():
        YIYI.dark = True
        yiyi_msg("灯，灭了一半。")

    def _ev_sting():
        renpy.sound.play("audio/yiyi_stinger.wav")
        YIYI.shake = 0.55
        YIYI.corrupt = min(100.0, YIYI.corrupt + 8.0)
        yiyi_msg("——！", 1.2)

    def _ev_ghost_off():
        # 第一次移动结束：人影消失
        YIYI.ghost_on = False
        yiyi_msg("脚步声，消失了。")

    def _ev_ghost_near():
        # 第二次出现：更近、更大，继续向角色逼近
        YIYI.ghost_on = True
        YIYI.ghost_zoom = 0.5
        YIYI.ghost_speed = 42.0
        YIYI.ghost_x = YIYI.scroll + YIYI_PLAYER_X - 230
        renpy.sound.play("audio/yiyi_whisper.wav")
        yiyi_msg("它又跟上来了。")

    def _ev_last():
        yiyi_msg("就快到家了。别停。", 3.2)

    # (路程百分比, 事件函数) —— 想改异变节奏改这里
    YIYI_EVENTS = [
        (15, _ev_lamp),
        (30, _ev_ghost1),    # 男人第一次出现（左后方跟进）
        (48, _ev_dark),
        (62, _ev_ghost_off), # 第一次移动结束、消失
        (68, _ev_sting),
        (80, _ev_ghost_near),# 男人第二次出现（更近、更大）
        (92, _ev_last),
    ]

    # ---------------- 流程辅助 ----------------
    def yiyi_retry():
        d = YIYI
        res = d.result
        d.reset(0.0)
        d.result = res
        d.heart_on = False

    renpy.music.register_channel("amb", mixer="sfx", loop=True)
    renpy.music.register_channel("heart", mixer="sfx", loop=False)


# ============================================================
# 画面
# ============================================================

# 自包含角色定义（不依赖宿主项目的角色名；按需修改名字/颜色）
define yiyi_xs = Character("小帅", who_color="#5B8FD6")
define yiyi_act = Character(None, what_color="#a9bccf", what_italic=True)

image yiyi road = "images/yiyi/road.png"
# 小帅翌日立绘：放大 2 倍、只露出上半（上 1/2）
image yiyi player = Transform("images/sprites/xiaoshuai_yiri.png", crop=(0, 0, 848, 632), zoom=2.0)
# 身后男人（宁宁ex1）：与小帅同样的处理——放大 2 倍、只露出上 1/2
image yiyi shadow = Transform("images/sprites/ningning_ex1.png", crop=(0, 0, 576, 384), zoom=2.0)
# 3号槽位（宁宁ex 多头怪物）：闪灯后两次点击快速横穿屏幕
image yiyi slot3 = "images/sprites/ningning_ex.png"

screen yiyi_walk():
    modal True
    zorder 300

    # 玩法期间屏蔽系统菜单，方向键只用于行走
    key "game_menu" action Return("quit_ask")
    key "quit" action Return("quit_ask")
    key "rollback" action NullAction()
    key "skip" action NullAction()
    key "K_RIGHT" action NullAction()
    key "K_d" action NullAction()
    key "K_LEFT" action Function(yiyi_keydown)
    key "K_a" action Function(yiyi_keydown)

    add Solid("#000000")

    $ jx, jy = yiyi_shake()

    # 全长卷轴背景：行走时随进度不断展开
    add "images/yiyi/road.png" xpos (-int(YIYI.scroll - YIYI.campx) + jx) ypos jy

    # 侵蚀变暗
    $ dk = int(min(62, YIYI.corrupt * 0.5 + (36 if YIYI.dark else 0)))
    if dk:
        add Solid(("#000000%02x" % dk))

    # 人影（矩形立绘压暗，站在路上）
    if YIYI.ghost_on:
        $ gx = int(YIYI.ghost_x - YIYI.scroll + YIYI.campx) + jx
        if -300 <= gx <= 2260:
            add Transform("yiyi shadow", zoom=YIYI.ghost_zoom * YIYI_GHOST_NORM, matrixcolor=TintMatrix("#180808"), alpha=YIYI.ghost_alpha):
                xpos gx ypos (YIYI.ghost_y + jy) yanchor 1.0 xanchor 0.5

    # 玩家（放大 2 倍、露出上半，行走时轻微起伏）
    add "yiyi player":
        xpos (YIYI_PLAYER_X + int(YIYI.campx) + jx) ypos (990 + yiyi_bob() + jy) yanchor 1.0 xanchor 0.5

    # 3号槽位：闪灯后两次点击 → 快速从屏幕左边冲到右边（约 1 秒）
    if YIYI.slot3_on:
        add Transform("yiyi slot3", zoom=YIYI_SLOT3_ZOOM):
            xpos (int(YIYI.slot3_x) + jx) ypos (YIYI_SLOT3_BOT + jy) yanchor 1.0 xanchor 0.5

    # 红线图层：浮在小帅上层，右缘始终与卷轴背景右缘对齐
    add "images/yiyi/redline.png":
        xpos (int(YIYI_ROAD_W - YIYI.scroll + YIYI.campx) + jx) ypos 500 yanchor 0.5 xanchor 1.0

    # 侵蚀红晕
    $ ca = int(min(88, YIYI.corrupt * 0.95))
    if ca:
        add Solid(("#400000%02x" % ca))

    # 闪屏
    if YIYI.flash > 0:
        $ fa = int(min(210, YIYI.flash * 260))
        add Solid(YIYI.flash_col + ("%02x" % fa))

    # 低语
    if YIYI.msg and _yiyi_time.time() < YIYI.msg[1]:
        text YIYI.msg[0]:
            xalign 0.5
            ypos 0.30
            size gui.scale(32)
            color "#b8bcc6"
            italic True
            outlines [(2, "#000000", 0, 0)]

    # 极简 HUD
    add Solid("#ffffff26"):
        xpos 160 ypos 1046 xysize (1600, 3)
    $ pw = int(1600 * YIYI.dist / 100.0)
    if pw:
        add Solid("#b8434f"):
            xpos 160 ypos 1044 xysize (pw, 6)

    # 操作提示（开头几秒）
    if _yiyi_time.time() < YIYI.hint_until:
        text "按住 ← 或 A 前进 · 松开就停下（停下太久，会被「它」注意到）":
            xalign 0.5
            yalign 0.63
            size gui.scale(26)
            color "#9aa0ad"
            outlines [(2, "#000000", 0, 0)]

    timer 0.04 repeat True action Function(yiyi_tick)


# ============================================================
# 主菜单入口（非侵入式：只在主菜单显示一个小按钮）
# ============================================================

screen yiyi_entry():
    if renpy.get_screen("main_menu"):
        textbutton "翌日・夜路":
            action Start("yiyi_demo")
            xpos 0.98
            ypos 0.02
            xanchor 1.0

init 900 python:
    def _yiyi_entry_hook():
        # 非侵入式：主菜单时显示入口按钮，其他界面自动隐藏
        if renpy.get_screen("main_menu"):
            if not renpy.get_screen("yiyi_entry"):
                renpy.show_screen("yiyi_entry")
        else:
            if renpy.get_screen("yiyi_entry"):
                renpy.hide_screen("yiyi_entry")

    config.interact_callbacks.append(_yiyi_entry_hook)


# ============================================================
# 剧情段落
# ============================================================

label yiyi_segment:
    # 「翌日・夜路」：在剧本任意位置 `call yiyi_segment` 插入
    stop music fadeout 1.5
    scene bg black with Dissolve(0.8)
    $ renpy.pause(0.4, hard=True)
    yiyi_act "△夜。回家的路。"
    yiyi_xs "这段路我走过无数次。路灯、井盖、第几根电线杆，闭着眼都数得出来。"
    yiyi_xs "可那天晚上，总有什么地方……不太一样。"
    call yiyi_walk_seg
    stop amb fadeout 1.5
    stop heart
    $ persistent.yiyi_endings.add(YIYI.result)
    if YIYI.result == 'good':
        scene bg black with Dissolve(1.2)
        yiyi_act "△路灯一盏一盏亮起来，把影子还给了我。"
        yiyi_xs "……到家了。"
        yiyi_xs "梦的尽头，我好像听见有人喊我的名字。"
    else:
        scene bg black with Dissolve(0.6)
        yiyi_xs "……我猛地睁开眼。"
        yiyi_act "△原来只是一场梦。"
        yiyi_xs "可掌心里，还留着一只手的温度。"
    return


label yiyi_walk_seg:
    play amb "audio/yiyi_drone.wav" fadein 1.5
    play sound "audio/yiyi_bell.wav"
    scene bg black with Dissolve(0.6)
    show text "翌  日" with Dissolve(0.8)
    $ renpy.pause(1.4, hard=True)
    hide text with Dissolve(0.6)
    $ renpy.pause(0.3, hard=True)
    $ YIYI.reset(0.0)
    $ YIYI.heart_on = False
    $ YIYI.now = 0.0
    $ YIYI.hint_until = _yiyi_time.time() + 4.5
label yiyi_walk_resume:
    call screen yiyi_walk
    if _return == 'quit_ask':
        call screen yiyi_quit
        if _return:
            $ renpy.quit()
        jump yiyi_walk_resume
    if _return == 'dead':
        call yiyi_swallowed
        jump yiyi_walk_seg
    jump yiyi_final_choice


screen yiyi_quit():
    modal True
    zorder 400
    add Solid("#000000D9")
    text "要退出游戏吗？":
        xalign 0.5 ypos 0.40 size gui.scale(40) color "#d8dce4" outlines [(2, "#000000", 0, 0)]
    textbutton "退出游戏":
        action Return(True)
        xpos 0.5 ypos 0.50 xanchor 0.5 yanchor 0.5
        xysize (420, 72)
        text_size gui.scale(32)
        background Frame("#333a45", 8, 8)
        hover_background Frame("#5B8FD6", 8, 8)
    textbutton "继续走":
        action Return(False)
        xpos 0.5 ypos 0.62 xanchor 0.5 yanchor 0.5
        xysize (420, 72)
        text_size gui.scale(32)
        background Frame("#333a45", 8, 8)
        hover_background Frame("#5B8FD6", 8, 8)


label yiyi_swallowed:
    # 侵蚀满：被夜色吞没，重走本段
    play sound "audio/yiyi_swallow.wav"
    scene bg black with Dissolve(0.35)
    centered "路，没有尽头。" with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    $ yiyi_retry()
    return


label yiyi_final_choice:
    stop amb fadeout 2.0
    stop heart
    scene bg black with Dissolve(1.2)
    $ renpy.pause(0.5, hard=True)
    yiyi_act "△楼下的路灯，一盏一盏亮到了家门口。"
    yiyi_act "△门前站着一个身影，朝我伸出了手。"
    menu:
        "……要回家，就得走过她身边。"
        "握住那只手":
            $ YIYI.result = 'good'
        "后退一步":
            $ YIYI.result = 'bad'
    return


# 独立试玩入口：主菜单「翌日・夜路」按钮
label yiyi_demo:
    call yiyi_segment
    return


# 已达成的翌日结局（供后续剧情分支使用）
default persistent.yiyi_endings = set()
