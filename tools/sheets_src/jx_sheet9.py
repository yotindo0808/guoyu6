# 句型練習單（B5 直書）：以老師調整過的第七課 PowerPoint（v2）為版型，換成其他課的內容
# 用法：python3 jx_sheet.py 版型.pptx 輸出.pptx 輸出_教師版.pptx
import sys, copy, re
from pptx import Presentation
from pptx.dml.color import RGBColor
from lxml import etree

NO = '第九課'
NAMES = ['有的……有的……有的……', '倘若……', '如果……就……']
P = [
    {'plain': '把一群人或東西分成幾種情形來說。',
     'pick': [('動物園裡的動物**有的**在睡覺，', '**有的**在吃，**有的**在玩', '就在吃東西', 'Ａ'),
              ('書架上的書**有的**是故事書，', '倘若是漫畫書', '**有的**是漫畫書，**有的**是字典', 'Ｂ')],
     'front': '公園裡的人**有的**在散步，', 'back': '，**有的**在畫畫，**有的**在寫書法。',
     'fref': '有的在跑步，有的在打太極拳', 'bref': '美術教室裡的同學有的在捏陶土',
     'chk': '□ 有用到三個「有的」'},
    {'plain': '「倘若」就是「如果」，先說假設的情況。',
     'pick': [('**倘若**明天下大雨，', '有的在下雨', '運動會就要延期', 'Ｂ'),
              ('**倘若**你肚子餓了，', '冰箱裡有麵包可以吃', '有的人肚子餓', 'Ａ')],
     'front': '**倘若**你明天有空，', 'back': '，記得帶雨傘出門。',
     'fref': '我們一起去圖書館看書吧！', 'bref': '倘若天空烏雲密布',
     'chk': '□ 有用到「倘若」'},
    {'plain': '如果發生前面這件事，就會有後面的結果。',
     'pick': [('**如果**你每天練習，', '有的會進步', '**就**會越來越進步', 'Ｂ'),
              ('**如果**明天放晴，', '我們**就**去爬山', '倘若去爬山', 'Ａ')],
     'front': '**如果**你遇到困難，', 'back': '，**就**可以準時到學校。',
     'fref': '就來找我幫忙', 'bref': '如果你早一點出門',
     'chk': '□ 有用到「如果」和「就」'},
]
DESC = ['把一群人或東西分成幾種情形來說', '假設的情況（「倘若」就是「如果」）', '假如發生前面的事，就會有後面的結果']
MIX = [  # 情境、答案（第幾個句型）；倘若和如果……就……都是假設句，教師版寫「Ｂ或Ｃ」
    ('媽媽在煮菜，爸爸在掃地，哥哥在看書，你想說說家裡每個人在做什麼。', 0),
    ('天氣預報說明天可能下大雨。如果真的下雨，校外教學會延期。', 'Ｂ或Ｃ'),
    ('書架上的書有故事書、漫畫書，還有字典。', 0),
    ('老師說：大家都準時交作業的話，下週可以看一部電影。', 'Ｂ或Ｃ'),
    ('動物園裡，猴子在盪鞦韆，大象在噴水，獅子在睡覺。', 0),
    ('你想提醒弟弟：要是在遊樂園找不到家人，要去服務臺。', 'Ｂ或Ｃ'),
]
ABC = 'ＡＢＣ'
RED = RGBColor(0xC0, 0x1F, 0x1F)

def segs(t):  # **粗體** → [(文字, 粗體)]
    return [(x, k % 2 == 1) for k, x in enumerate(re.split(r'\*\*', t)) if x]

def rewrite(sh, parts, keep_tail=0):
    """parts: [(文字, 粗體)]；沿用原本第一個一般字與粗體字的格式；keep_tail 保留最後幾個 run（例如括號空格）"""
    para = sh.text_frame.paragraphs[0]; runs = list(para.runs)
    plain = next((r for r in runs if not r.font.bold and r.text.strip()), runs[0])
    bold = next((r for r in runs if r.font.bold), None)
    tail = runs[len(runs) - keep_tail:] if keep_tail else []
    tpl_p = copy.deepcopy(plain._r); tpl_b = copy.deepcopy(bold._r) if bold is not None else None
    for r in runs:
        if r not in tail: para._p.remove(r._r)
    anchor = tail[0]._r if tail else None
    for x in parts:
        text, b = x[0], x[1]
        nr = copy.deepcopy(tpl_b if (b and tpl_b is not None) else tpl_p)
        nr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}t').text = text
        rpr = nr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}rPr')
        if b and tpl_b is None and rpr is not None: rpr.set('b', '1')
        if len(x) > 2 and x[2]:
            from pptx.text.text import _Run
            rr = _Run(nr, para); rr.font.color.rgb = RED; rr.font.bold = True
        if anchor is not None: anchor.addprevious(nr)
        else:
            end = para._p.find('{http://schemas.openxmlformats.org/drawingml/2006/main}endParaRPr')
            (end.addprevious(nr) if end is not None else para._p.append(nr))

def add_red(sh, text, before=None):
    para = sh.text_frame.paragraphs[0]; base = para.runs[0]
    nr = copy.deepcopy(base._r); para._p.append(nr) if before is None else before._r.addprevious(nr)
    from pptx.text.text import _Run
    r = _Run(nr, para); r.text = text; r.font.color.rgb = RED; r.font.bold = True
    return r

def by(slide, name, k=0):
    xs = [s for s in slide.shapes if s.name == name]; return xs[k]

def build(src, out, teacher):
    pr = Presentation(src)
    S = pr.slides
    for i, p in enumerate(P):
        f, b = S[2 * i], S[2 * i + 1]
        num = '句型' + '一二三'[i] + '　'
        for sl in (f, b): rewrite(by(sl, '標題'), [(num + NAMES[i], False)])
        rewrite(by(f, '標題', 1), [(NO, False), (' ', False), ('句型練習', False)])
        rewrite(by(f, 'Text 4'), [(p['plain'], False)])
        for k, (stem, a, bb, ans) in enumerate(p['pick']):
            tb = by(f, 'Text 7' if k == 0 else 'Text 9'); ob = by(f, 'Text 8' if k == 0 else 'Text 10')
            blank = [('(      ', False), (ans if teacher else ' ', False, teacher), ('      )', False)]
            rewrite(tb, [('一、' if k == 0 else '二、', False)] + segs(stem) + blank)
            rewrite(ob, [('Ａ　', False)] + segs(a) + [('　　Ｂ　', False)] + segs(bb))
        rewrite(by(f, 'Text 12'), [('一、', False)] + segs(p['front']))
        rewrite(by(f, 'Text 14'), segs(p['back']))
        if teacher:
            add_red(by(f, 'Text 12'), p['fref'] + ('' if p['fref'].endswith(('？', '。')) else '。'))
            t13 = by(f, 'Text 13'); t13.height = by(f, 'Text 14').top - t13.top - 20000
            add_red(t13, p['bref'])
        rewrite(by(b, '小標'), [('自己寫　用「' + NAMES[i] + '」寫一句話。可以從下面的情境挑一個。', False)])
        grp = [s for s in b.shapes if s.shape_type == 6]
        for g in grp:
            for s2 in g.shapes:
                if s2.has_text_frame and s2.text_frame.text.startswith('□ 有用到'):
                    rewrite(s2, [(p['chk'], False)])
    choice = '　　'.join(f'{ABC[k]}　{n}' for k, n in enumerate(NAMES))
    for j in (6, 7):
        sl = S[j]
        for k in range(3):
            rewrite(by(sl, f'Text {4 + k}'), [(f'{ABC[k]}　', False), (NAMES[k] + '：', False), (DESC[k], False), ('。', False)])
        for q in range(3):
            n = j * 3 - 18 + q
            txt, ans = MIX[n]
            rewrite(by(sl, f'Text {8 + 2 * q}'), [('一二三四五六'[n] + '、' + txt, False)])
            cb = by(sl, f'Text {9 + 2 * q}'); rewrite(cb, [(choice, False)])
            if teacher: add_red(cb, '　→ ' + (ABC[ans] if isinstance(ans, int) else ans))
    pr.save(out)

if __name__ == '__main__':
    src, out, tout = sys.argv[1:4]
    build(src, out, False); build(src, tout, True)
