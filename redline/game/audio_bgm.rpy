# ============================================================
# 背景音乐统一管理
#   日常 / 正常剧情（ch*、side*）：循环播放 bgm_daily.wav
#   恐怖 / 翌日玩法（yiyi_segment）：循环播放 bgm_horror.wav
#   开发者工作室 / 彩蛋场景（dev*）：循环播放 bgm_devstudio.wav
#
# 所有 BGM 切换均通过 set_bgm() 进行，_bgm_now 记录当前曲目，
# 避免在相邻场次里重复播放导致音乐从头开始。
# ============================================================

init python:
    BGM_DAILY     = "audio/bgm_daily.wav"
    BGM_HORROR    = "audio/bgm_horror.wav"
    BGM_DEVSTUDIO = "audio/bgm_devstudio.wav"

    _bgm_now = None

    def set_bgm(which, fadeout=1.0, fadein=1.5):
        """切换 music 声道的 BGM。which=None 表示停止。"""
        global _bgm_now
        if _bgm_now == which:
            return
        _bgm_now = which
        if which is None:
            renpy.music.stop(channel="music", fadeout=fadeout)
        else:
            renpy.music.play(which, channel="music", loop=True,
                             fadeout=fadeout, fadein=fadein)

    def _bgm_label_watch(label, abnormal):
        # 进入任意主线/支线场次 = 正常剧情，恢复「日常」循环 BGM。
        # 这样从主菜单「剧情流程」直接跳到任意场次也有音乐。
        if not label:
            return
        if (label.startswith("ch") and label[2:].isdigit()) or label.startswith("side_"):
            set_bgm(BGM_DAILY)

    config.label_callbacks.append(_bgm_label_watch)
