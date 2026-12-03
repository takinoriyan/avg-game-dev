# -*- coding: utf-8 -*-
"""由《立绘素材状态表(3)》生成 Ren'Py 脚本：主线 37 场 + 3 条支线。

用法：
    python tools/build_script.py [xlsx路径]

产出：
    game/images.rpy    背景/立绘 image 定义 + 立绘站位 transform
    game/script.rpy    主线剧本（含 3 处支线入口菜单）+ 支线剧本（side_* 标签）
    game/chapters.rpy  主线章节 + 支线分场数据、已读进度记录
"""
import os, re, sys, zipfile
from xml.etree import ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
# 「翌日・夜路」插入位置：在第 N 场结束后插入（设为 None 则不插入主线）
YIYI_AFTER_SCENE = None

PROJ = os.path.dirname(HERE)
DEFAULT_XLSX = r'C:\Users\黑大帅\Documents\xwechat_files\wxid_23cgl1yocvlp22_6472\msg\file\2026-11\立绘素材状态表(3).xlsx'

CHAR_EN = {'小帅': 'xiaoshuai', '小美': 'xiaomei', '宁宁': 'ningning',
           '医生': 'yisheng', '女生甲': 'nvshengjia', '男人': 'nanren'}
# Ren'Py 变量名 → 显示名 / 名字颜色
CHAR_DEF = {
    '小帅':   ('xs', '#5B8FD6'),
    '小美':   ('xm', '#E58BA8'),
    '宁宁':   ('nn', '#A98BD4'),
    '医生':   ('ys', '#7CC08F'),
    '女生甲': ('nsj', '#DDB259'),
    '男人':   ('nr', '#B8B8B8'),
    '同学甲': ('tx_a', '#C8C8C8'),
    '同学乙': ('tx_b', '#C8C8C8'),
    '同学丙': ('tx_c', '#C8C8C8'),
    '同学丁': ('tx_d', '#C8C8C8'),
    '主持人': ('host', '#D8C48A'),
    '房东':   ('landlord', '#D8C48A'),
}
# 主线场次 → 支线编号（支线表 A 列前缀 = 主线场次）
SIDE_BRANCH_NAME = {1: '支线一 · 街头红灯', 2: '支线二 · 缆车让路', 3: '支线三 · 山路告白'}
M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'


def _grid(z, sheet):
    ss = ET.fromstring(z.read('xl/sharedStrings.xml'))
    shared = [''.join(t.text or '' for t in si.iter(M + 't')) for si in ss.findall(M + 'si')]
    ws = ET.fromstring(z.read(sheet))
    grid = {}
    for row in ws.iter(M + 'row'):
        for c in row.findall(M + 'c'):
            v = c.find(M + 'v')
            val = v.text if v is not None else ''
            if c.get('t') == 's' and val:
                val = shared[int(val)]
            grid[c.get('r')] = val
    return grid


def load_rows(z, sheet, cols, first_row=4, key_col='A'):
    grid = _grid(z, sheet)
    rows, r = [], first_row
    while grid.get('%s%d' % (key_col, r)):
        rows.append({k: grid.get('%s%d' % (k, r), '') for k in cols})
        r += 1
    return rows


def esc(text):
    text = text.replace('\u00b7', '\u30fb')
    return (text.replace('\\', '\\\\').replace('"', '\\"')
                .replace('{', '{{').replace('}', '}}').replace('%', '%%'))


SPEAKER_PREFIX = re.compile(r'^([\u4e00-\u9fa5A-Za-z·／/]{1,8})(（[^）]*）)?[：:](.*)$')


def strip_prefix(text):
    m = SPEAKER_PREFIX.match(text)
    if m:
        name = m.group(1)
        if name in ('小帅', '小美', '宁宁', '医生', '女生', '女生甲', '男人',
                    '同学', '同学甲', '同学乙', '同学丙', '同学丁', '房东', '主持人',
                    '宁宁／小美', '宁宁/小美', '小帅／小美', '小帅/小美'):
            return m.group(3).strip()
    return text.strip()


def speaker_var(e):
    """E 列 → (renpy变量, 说明)"""
    if e in CHAR_DEF:
        return CHAR_DEF[e][0]
    if e.endswith('·旁白'):
        return None
    if e.endswith('·画外音'):
        base = e.split('·')[0]
        return CHAR_DEF.get(base, (None,))[0]
    if e.endswith('·短信'):
        base = e.split('·')[0]
        return CHAR_DEF.get(base, (None,))[0]
    return None


def slots(row):
    out = []
    for names in (('F', 'G'), ('I', 'J'), ('L', 'M')):
        char, num = row[names[0]].strip(), row[names[1]].strip()
        m = re.match(r'立绘(\d+)', num)
        if char and m:
            out.append((char, int(m.group(1))))
        elif char:
            out.append((char, None))
    return out


def emit_dialogue(out, r, tag):
    """按 E/P 列输出一句台词/提示，返回是否输出了内容"""
    e = r['E'].strip()
    text = r['P'].strip()
    if e == '场景':
        return False
    text = strip_prefix(text)
    if not text:
        return False
    if e in ('动作提示', '转场'):
        out.append(tag)
        out.append('    act "%s"' % esc(text))
    elif e.endswith('·旁白'):
        out.append(tag)
        out.append('    "%s"' % esc(text))
    else:
        var = speaker_var(e)
        out.append(tag)
        if var:
            out.append('    %s "%s"' % (var, esc(text)))
        else:
            out.append('    "%s"' % esc(text))
    out.append('')
    return True


def emit_sprites(out, r, prev):
    """按三个角色槽输出 show/hide；prev 记录在画状态 {(char, num)}"""
    cur = slots(r)
    cur_set = []
    seen = set()
    for char, num in cur:
        if char in seen:
            continue
        seen.add(char)
        cur_set.append((char, num))
    for i, (char, num) in enumerate(cur_set):
        en = CHAR_EN.get(char)
        if not en or num is None:
            continue
        pos = ({1: ['ch_center'], 2: ['ch_left', 'ch_right'],
                3: ['ch_left', 'ch_center', 'ch_right']}.get(
                    len(cur_set), ['ch_left', 'ch_center', 'ch_right'])[i])
        if prev.get(char) == (num, pos):
            continue
        out.append('    show %s s%02d at %s with dissolve' % (en, num, pos))
        prev[char] = (num, pos)
    for char in list(prev.keys()):
        if char not in seen:
            en = CHAR_EN.get(char)
            if en:
                out.append('    hide %s with dissolve' % en)
            prev.pop(char)


def build():
    xlsx = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_XLSX
    z = zipfile.ZipFile(xlsx)
    rows = load_rows(z, 'xl/worksheets/sheet2.xml', 'ABCDEFGHIJKLMNOPQ')
    side_rows = load_rows(z, 'xl/worksheets/sheet5.xml', 'ABCDEFGHIJKLMNOPQR')

    # ---------- 支线预处理 ----------
    # 分组：sub_id(如 '4-1') → 行列表；分支号 = 场次前缀 4/15/32 → 支1/2/3
    subs, order = {}, []
    for r in side_rows:
        sub = r['A'].strip()
        if sub not in subs:
            subs[sub] = []
            order.append(sub)
    for r in side_rows:
        subs[r['A'].strip()].append(r)

    def branch_no(sub):
        # 支线表 A 列前缀是主线场次（4/15/32）→ 按出现顺序映射为支线号 1/2/3
        return BRANCH_ORD[sub.split('-')[0]]

    BRANCH_ORD = {}
    for _sub in order:
        BRANCH_ORD.setdefault(_sub.split('-')[0], len(BRANCH_ORD) + 1)

    def branch_subs(no):
        return [s for s in order if branch_no(s) == no]

    def side_label(sub):
        return 'side_' + sub.replace('-', '_')

    def sub_title(sub):
        for r in subs[sub]:
            if r['E'].strip() == '场景':
                t = re.sub(r'（image\.\d+）', '', r['B']).strip()
                if t:
                    return t
        return '支线分场 ' + sub

    # 各分支第一个"支线·黑字"行 → 菜单选项文本
    branch_first_black = {}
    for sub in order:
        no = branch_no(sub)
        if no in branch_first_black:
            continue
        for r in subs[sub]:
            if r['Q'].strip() == '支线·黑字':
                t = strip_prefix(r['P'].strip()) or r['D'].strip()
                t = re.sub(r'^支\d+-\d+\.\s*', '', t)
                branch_first_black[no] = (sub, t.strip('。'))
                break

    # ---------- images.rpy ----------
    img = ['# 由 tools/build_script.py 自动生成，请勿手工修改',
           '# 素材替换：把同名文件换掉即可（见《素材映射.csv》）', '',
           'init -1:', '']
    bgs = []
    for rows_ in (rows, side_rows):
        for r in rows_:
            m = re.search(r'image\.(\d+)', r['B'])
            if m and m.group(1) not in bgs:
                bgs.append(m.group(1))
    for n in sorted(bgs, key=int):
        img.append('    image bg image%s = "images/bg/image%s.png"' % (n, n))
    img.append('')
    sprites = set()
    for rows_ in (rows, side_rows):
        for r in rows_:
            for char, num in slots(r):
                if char in CHAR_EN and num:
                    sprites.add((CHAR_EN[char], num, char))
    for en, num, char in sorted(sprites, key=lambda t: (t[0], t[1])):
        img.append('    image %s s%02d = "images/sprites/%s_%02d.png"' % (en, num, en, num))
    img.append('')
    img.append('''# 立绘站位（占位图 900×1400，按身高缩放到底边）
transform ch_left:
    xcenter 0.24 yalign 1.0 zoom 0.52
transform ch_center:
    xcenter 0.50 yalign 1.0 zoom 0.52
transform ch_right:
    xcenter 0.76 yalign 1.0 zoom 0.52
transform ch_farleft:
    xcenter 0.13 yalign 1.0 zoom 0.49
transform ch_farright:
    xcenter 0.87 yalign 1.0 zoom 0.49
''')
    with open(os.path.join(PROJ, 'game', 'images.rpy'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(img))

    # ---------- characters.rpy ----------
    ch = ['# 角色定义（由 tools/build_script.py 生成）', '']
    for cn, (var, color) in CHAR_DEF.items():
        ch.append('define %s = Character("%s", who_color="%s")' % (var, cn, color))
    ch.append('define act = Character(None, what_color="#a9bccf", what_italic=True)  # 动作提示')
    ch.append('define sms = Character("短信", who_color="#D8C48A")')
    with open(os.path.join(PROJ, 'game', 'characters.rpy'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(ch) + '\n')

    # ---------- script.rpy：主线 ----------
    out = ['# 《红线》剧本 —— 由「场景拆解」「支线场景拆解」表自动生成',
           '# 每行前的 #N 是原表全剧编号（支线为 支N-xxx），便于回查台词',
           '', 'label start:', '    jump ch01', '']

    cur_scene = None
    prev = {}
    chapters = []
    for idx, r in enumerate(rows):
        scene_no = r['A'].strip()
        if not scene_no.isdigit():
            continue
        scene_no = int(scene_no)
        if scene_no != cur_scene:
            if cur_scene is not None:
                if YIYI_AFTER_SCENE == cur_scene:
                    out.append('    call yiyi_segment  # 翌日・夜路')
                out.append('    jump ch%02d' % scene_no)
                out.append('')
            cur_scene = scene_no
            prev = {}
            out.append('label ch%02d:' % scene_no)
            m = re.search(r'image\.(\d+)', r['B'])
            title = re.sub(r'（image\.\d+）', '', r['B']).strip()
            title = title or ('第%d场' % scene_no)
            chapters.append((scene_no, title))
            out.append('    # 第%d场 · %s' % (scene_no, title))
            if m:
                out.append('    scene bg image%s with fade' % m.group(1))
        else:
            m = re.search(r'image\.(\d+)', r['B'])
            if m:
                out.append('    scene bg image%s with dissolve' % m.group(1))
                prev = {}

        num_tag = re.match(r'^(\d+)\.', r['D'])
        emit_sprites(out, r, prev)
        emit_dialogue(out, r, '    # %s' % (num_tag.group(1) if num_tag else '-'))

        # 支线入口：Q 列以「分流点」开头 → 插入选择菜单
        q = r['Q'].strip()
        if q.startswith('分流点'):
            m = re.search(r'支(\d)\s*→', q)
            if m:
                no = int(m.group(1))
                pair = branch_first_black.get(no) or (branch_subs(no)[0], '进入支线')
                first_sub, btext = pair
                nxt = rows[idx + 1]['D'] if idx + 1 < len(rows) else ''
                mtext = re.sub(r'^\d+\.\s*', '', nxt.strip()) or '继续主线'
                out.append('    menu:')
                out.append('        "……要怎么做？"')
                out.append('        "%s":' % esc(btext))
                out.append('            jump %s' % side_label(first_sub))
                out.append('        "%s":' % esc('继续主线 · ' + mtext))
                out.append('            pass')
                out.append('')

    # 收尾
    if cur_scene is not None:
        out.append('    jump ending  # 全剧结束，进入结局页')
    out.append('')

    # ---------- script.rpy：支线 ----------
    out.append('# ============================================================') 
    out.append('# 支线剧本（3 条支线 · 9 个分场）—— 由「支线场景拆解」表自动生成')
    out.append('# 红字（与主线共用）行已跳过：进入支线前主线已播放')
    out.append('# ============================================================')
    out.append('')

    side_chapters = []     # (branch_no, sub_id, title)
    for bi, sub in enumerate(order):
        no = branch_no(sub)
        side_chapters.append((no, sub, sub_title(sub)))
        out.append('label %s:' % side_label(sub))
        out.append('    # 支线%d 分场 %s · %s' % (no, sub, sub_title(sub)))
        if sub == branch_subs(no)[0]:
            # 分支起点：清空主线遗留立绘
            for en in sorted(set(CHAR_EN.values())):
                out.append('    hide %s' % en)
            out.append('    $ persistent.side_entered = set((persistent.side_entered or set()) | {"%s"})' % sub)
        prev = {}
        b_rows = subs[sub]
        last_of_branch = (sub == branch_subs(no)[-1])
        for ri, r in enumerate(b_rows):
            if r['Q'].strip() == '重合·红字':
                continue
            m = re.search(r'image\.(\d+)', r['B'])
            if m:
                out.append('    scene bg image%s with fade' % m.group(1))
                prev = {}
            num_tag = re.match(r'^(支\d+-\d+)\.', r['D'])
            emit_sprites(out, r, prev)
            emit_dialogue(out, r, '    # %s' % (num_tag.group(1) if num_tag else '-'))
        if last_of_branch:
            out.append('    jump ending  # 本支线以「全剧终」结束')
        out.append('')

    with open(os.path.join(PROJ, 'game', 'script.rpy'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')

    # ---------- chapters.rpy（主线章节 + 支线分场 + 进度记录） ----------
    ch_lines = ['# 由 tools/build_script.py 自动生成：章节列表与已读进度', '',
                'init -2 python:', '    CHAPTERS = [']
    for n, t in chapters:
        ch_lines.append('        (%d, "%s"),' % (n, t.replace('\u00b7', '\u30fb')))
    ch_lines.append('    ]')
    ch_lines.append('')
    ch_lines.append('    SIDE_CHAPTERS = [   # (支线号, 分场id, 标题)')
    for no, sub, t in side_chapters:
        ch_lines.append('        (%d, "%s", "%s"),' % (no, sub, esc(t)))
    ch_lines.append('    ]')
    ch_lines.append('')
    ch_lines.append('    SIDE_NAMES = %r' % SIDE_BRANCH_NAME)
    ch_lines.append('''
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
''')
    with open(os.path.join(PROJ, 'game', 'chapters.rpy'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(ch_lines))
    print('main scenes:', cur_scene, 'rows:', len(rows),
          '| side subs:', len(order), 'side rows:', len(side_rows))


if __name__ == '__main__':
    build()
