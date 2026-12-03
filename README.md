# 《红线》AVG 游戏开发

基于 **Ren'Py 8.6.1** 的视觉小说（AVG）项目。

> 本仓库只包含游戏项目本体，`renpy-sdk`（Ren'Py 引擎本体）不入库。
> 请前往 [renpy.org](https://www.renpy.org/latest.html) 下载 Ren'Py 8.6.1 SDK，解压后与本仓库内容放在同一目录即可运行。

## 目录结构

```
红线-RenPy/
├── redline/            《红线》游戏项目（本仓库上传内容）
│   ├── game/
│   │   ├── script.rpy      剧本（36 场 / 645 句，由 Excel 表自动生成）
│   │   ├── images.rpy      背景与立绘定义、立绘站位缩放
│   │   ├── characters.rpy  角色名与名字颜色
│   │   ├── options.rpy     游戏名、版本
│   │   ├── gui.rpy         分辨率 1920x1080、中文字体
│   │   ├── screens.rpy     界面布局
│   │   ├── images/bg/      背景图（image1.png ~ image28.png）
│   │   ├── images/sprites/ 立绘（按角色命名）
│   │   ├── audio/          BGM 与音效
│   │   └── fonts/          思源黑体
│   └── tools/
│       ├── build_script.py 表格更新后重新生成剧本
│       └── import_art.py   正式美术一键替换占位图
├── 说明.txt            开发说明（详细）
└── 启动游戏.bat        本地一键运行脚本（需 renpy-sdk）
```

## 快速开始

1. 下载并解压 Ren'Py 8.6.1 SDK（`renpy-sdk` 文件夹）
2. 把 `redline` 文件夹添加为 Ren'Py 项目（启动器里选择）
3. 点击「启动项目」运行游戏

## 常用操作

- **改台词**：直接编辑 `redline/game/script.rpy`，保存后重新运行
- **改立绘大小/站位**：编辑 `redline/game/images.rpy` 里的 transform
- **换正式美术**：把 PNG 按「小帅-立绘1.png」「image.1.png」命名放进 `redline/tools/new_art/`，运行 `python redline/tools/import_art.py`
- **表格更新后重建剧本**：`python redline/tools/build_script.py`

## 特性

- 主菜单「剧情流程」：可查看 36 场章节列表，点击任意场次跳转；已读场次标注「已读」
- 1920×1080 分辨率，中文界面
