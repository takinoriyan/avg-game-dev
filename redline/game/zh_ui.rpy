# 引擎内置文案中文化
# screens.rpy 里的界面文字已直接改为中文；这里覆盖 Ren'Py 引擎默认的
# 确认框提示（gui.ARE_YOU_SURE 等定义在 SDK 的 00gui.rpy 中，默认英文）。

init 500 python in gui:
    ARE_YOU_SURE = _("确定吗？")
    DELETE_SAVE = _("确定要删除这个存档吗？")
    OVERWRITE_SAVE = _("确定要覆盖这个存档吗？")
    LOADING = _("读取存档会丢失未保存的进度。\n确定要这样做吗？")
    QUIT = _("确定要退出游戏吗？")
    MAIN_MENU = _("确定要返回标题画面吗？\n这将丢失未保存的进度。")
    CONTINUE = _("确定要从上次停下的地方继续吗？")
    END_REPLAY = _("确定要结束回想吗？")
    SLOW_SKIP = _("确定要开始跳过吗？")
    FAST_SKIP_SEEN = _("确定要跳过到下一个选项吗？")
    FAST_SKIP_UNSEEN = _("确定要跳过未读的对话，直到下一个选项吗？")
    UNKNOWN_TOKEN = _("这个存档是在另一台设备上创建的。恶意构造的存档文件可能危害你的电脑。你是否信任这个存档的创建者以及所有可能修改过它的人？")
    TRUST_TOKEN = _("你是否信任创建此存档的设备？只有当你是该设备的唯一使用者时才应选择“是”。")

## 快速存档的提示消息（SDK 默认参数为英文 "Quick save complete."）
init 999 python:
    _QuickSaveBase = QuickSave

    def QuickSave(message=_("快速存档完成。"), newest=False):
        return _QuickSaveBase(message, newest)
