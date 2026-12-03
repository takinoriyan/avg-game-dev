# -*- coding: utf-8 -*-
"""正式美术素材替换工具。

用法：
    1. 把美术交付的 PNG 按素材表的逻辑名命名，放进 tools/new_art/ 目录
       例如：小帅-立绘1.png、宁宁-立绘30.png、image.1.png（或 image1.png）
    2. 运行  python tools/import_art.py
    3. 脚本会按《素材映射.csv》把文件复制到 game/images/ 下并覆盖占位图。

注意：正式素材必须是 PNG；尺寸建议背景 1920×1080、立绘 900×1400（竖图，底边对齐）。
"""
import csv, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
INBOX = os.path.join(HERE, 'new_art')
MAP = os.path.join(PROJ, '素材映射.csv')

if not os.path.isdir(INBOX):
    os.makedirs(INBOX)
    print('已创建素材收件目录:', INBOX)
    print('请把正式素材（PNG，按逻辑素材名命名）放进去后重新运行本脚本。')
    sys.exit(0)

with open(MAP, encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))

ok, miss, bad = 0, [], []
for r in rows:
    logical = r['逻辑素材名']
    dst = os.path.join(PROJ, 'game', r['项目内文件'].replace('/', os.sep))
    src = None
    for cand in (logical + '.png', logical.replace('-', '_') + '.png',
                 logical + '.PNG', logical.replace('.', '') + '.png'):
        p = os.path.join(INBOX, cand)
        if os.path.isfile(p):
            src = p
            break
    if not src:
        miss.append(logical)
        continue
    shutil.copy2(src, dst)
    ok += 1
    print('替换', logical, '->', r['项目内文件'])

if bad:
    print('\n以下文件不是 PNG，请先转换格式：', ', '.join(bad))
print('\n完成 %d 张；缺少 %d 张（占位图保留）。' % (ok, len(miss)))
if miss and len(miss) <= 12:
    print('缺少：', ', '.join(miss))
else:
    print('缺少清单已写入 tools/missing.txt')
    with open(os.path.join(HERE, 'missing.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(miss))
