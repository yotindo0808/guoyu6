# 第十～十二課 照樣寫短語．照樣造句練習單（B5 直書，鷹架逐步撤除）
# ① 數字數、看問題 → ② 判斷結構和字數 → ③ 補一格 → ④ 看情境補兩格 → ⑤ 考試這樣考（只給格子）
# 格子數＝原句每個括號的字數。題目、選項、參考答案皆自編，避開試卷原答案。
# 用法：python3 zy_scaffold.py 字型.ttf 輸出資料夾 → <課>/zy.pdf、zy_teacher.pdf（以 Chrome 列印）
import sys, os, re, html, asyncio

# 例句：字串＝固定字，(字, 問題)＝要照樣替換的部分
LESSONS = {
 '10': ('第十課', [
  dict(kind='照樣寫短語', ex=[('熱騰騰', '形'), '的', ('晚飯', '名')],
       pick=[('冷冰冰的汽水', '冰冷的汽水', 'Ａ'), ('好香的雞湯', '香噴噴的雞湯', 'Ｂ')],
       one=[('冷冰冰的[汽水]', '名詞'), ('[香噴噴]的蛋糕', '形容詞')],
       two=[('冬天的早晨', '[熱呼呼]的[豆漿]'), ('夏天的果園', '[紅通通]的[蘋果]')],
       exam='白茫茫的大霧'),
  dict(kind='照樣寫短語', ex=['對', ('女兒', '名'), '表現出', ('滿滿', '形'), '的', ('愛護', '名'), '和', ('體貼', '名')],
       pick=[('對老師表現出深深的敬意和感謝', '對老師表現出深深的尊敬', 'Ａ'), ('對小狗表現出很多的疼愛和照顧', '對小狗表現出滿滿的疼愛和照顧', 'Ｂ')],
       one=[('對奶奶表現出[濃濃]的關心和照顧', '形容詞'), ('對同學表現出大大的熱情和[歡迎]', '名詞')],
       two=[('母親節', '對[媽媽]表現出[滿滿]的[感謝]和[愛意]'), ('迎接新生', '對[新生]表現出[濃濃]的[熱情]和[友善]')],
       exam='對爺爺表現出深深的關心和照顧'),
  dict(kind='照樣造句', ex=[('佩斯', '名'), ('彈', '動'), '著', ('老舊', '形'), '的', ('鋼琴', '名'), '。'],
       pick=[('爺爺穿著厚厚的毛衣。', '爺爺穿著毛衣。', 'Ａ'), ('妹妹抱著娃娃睡覺。', '妹妹抱著可愛的娃娃。', 'Ｂ')],
       one=[('哥哥背著[沉重]的書包。', '形容詞'), ('媽媽[撐]著漂亮的雨傘。', '動詞')],
       two=[('音樂課', '[老師][吹]著[銀色]的[長笛]。'), ('下雨天', '[弟弟][穿]著[黃色]的[雨衣]。')],
       exam='爸爸開著新買的汽車', end='。'),
 ]),
 '11': ('第十一課', [
  dict(kind='照樣寫短語', ex=[('美景', '名'), '如', ('畫', '名')],
       pick=[('光陰如箭', '時間像箭', 'Ａ'), ('揮汗如大雨', '揮汗如雨', 'Ｂ')],
       one=[('膚白如[雪]', '名詞'), ('[堆積]如山', '名詞')],
       two=[('秋天的楓葉', '[紅葉]如[火]'), ('平靜的湖', '[水平]如[鏡]')],
       exam='心急如焚'),
  dict(kind='照樣寫短語', ex=[('迴盪', '動'), '在', ('山野間', '名'), ('歡喜', '形'), '的', ('歌聲', '名')],
       pick=[('飄散在廚房裡香甜的氣味', '飄散在廚房香甜的氣味', 'Ａ'), ('閃在夜空中明亮的星光', '閃爍在夜空中明亮的星光', 'Ｂ')],
       one=[('飛舞在花叢間[美麗]的蝴蝶', '形容詞'), ('拍打在[沙灘上]雪白的浪花', '名詞')],
       two=[('春天的花園', '[盛開]在[花園裡][美麗]的[花朵]'), ('夜晚的天空', '[懸掛]在[天空中][明亮]的[月亮]')],
       exam='流動在小溪裡清涼的溪水'),
  dict(kind='照樣造句', ex=[('珍珠', '名'), '般', ('閃耀', '形'), '的', ('星星', '名'), ('發出', '動'), ('溫柔', '形'), '的', ('光芒', '名'), '。'],
       pick=[('棉花般柔軟的白雲飄過蔚藍的天空。', '白雲像棉花一樣柔軟，飄過天空。', 'Ａ'), ('雪花般白的羽毛落在湖面。', '雪花般潔白的羽毛飄落寧靜的湖面。', 'Ｂ')],
       one=[('鏡子般平靜的湖面映出[青翠]的山影。', '形容詞'), ('[玉盤]般明亮的月亮照亮漆黑的夜空。', '名詞')],
       two=[('夜空的煙火', '[花朵]般[燦爛]的煙火照亮漆黑的夜空。'), ('秋天的落葉', '蝴蝶般輕盈的落葉[飄落][安靜]的小路。')],
       exam='寶石般晶亮的露珠點綴翠綠的草地', end='。'),
 ]),
 '12': ('第十二課', [
  dict(kind='照樣寫短語', ex=[('一道道', '量'), ('乾裂', '形'), '的', ('痕跡', '名')],
       pick=[('一朵朵鮮紅的玫瑰', '一朵鮮紅的玫瑰', 'Ａ'), ('很多高大的樹木', '一棵棵高大的樹木', 'Ｂ')],
       one=[('一片片[翠綠]的葉子', '形容詞'), ('[一條條]活潑的小魚', '量詞')],
       two=[('海邊', '[一朵朵][雪白]的浪花'), ('夜空', '[一顆顆][閃亮]的星星')],
       exam='一間間整齊的房屋'),
  dict(kind='照樣寫短語', ex=[('蒼茫', '形'), '的', ('暮色', '名'), ('籠罩', '動'), '著', ('鎮郊', '名')],
       pick=[('溫暖的陽光照亮著教室', '溫暖的陽光照著教室', 'Ａ'), ('濃的花香瀰漫著花園', '濃濃的花香瀰漫著花園', 'Ｂ')],
       one=[('厚厚的白雪[覆蓋]著屋頂', '動詞'), ('灰暗的烏雲籠罩著[城市]', '名詞')],
       two=[('清晨的山谷', '[濃濃]的[霧氣]籠罩著山谷'), ('傍晚的海邊', '[火紅]的夕陽照耀著[海面]')],
       exam='明亮的燈光照亮著街道'),
 ]),
}

# ── 版面尺寸（mm）
PW, PH, M = 182, 257, 9
H = PH - 2 * M            # 直行可用長度
HALF = (H - 6) / 2
FS, SQ, SM = 6.6, 8.2, 4.2   # 主字、格子、小字
W = {'title': 10.6, 'label': 8.2, 'main': 10.6, 'head': 11.2}
CN = '一二三'

def tok(s):  # '冷冰冰的[汽水]' → [('t','冷冰冰的'),('sq','汽水')]
    out = []
    for k, x in enumerate(re.split(r'\[|\]', s)):
        if x: out.append(('sq' if k % 2 else 't', x))
    return out

def L(tokens):  # 估算直行長度
    n = 0
    for k, x in tokens:
        if k in ('t', 'b', 'g', 'r'): n += len(x) * FS
        elif k == 'sq': n += len(x) * (SQ + .5) + 1.5
        elif k == 's': n += len(x) * SM
        elif k == 'p': n += FS * 3
    return n + 2

def E(x): return html.escape(x)

def render(tokens, teacher):
    o = []
    for k, x in tokens:
        if k == 't': o.append(E(x))
        elif k == 'b': o.append(f'<b>{E(x)}</b>')
        elif k == 'g': o.append(f'<b class="g">{E(x)}</b>')
        elif k == 'r': o.append(f'<span class="ref">{E(x)}</span>' if teacher else '')
        elif k == 's': o.append(f'<span class="sm">{E(x)}</span>')
        elif k == 'sq': o.append('<span class="grp">' + ''.join(f'<span class="sq">{E(c) if teacher else ""}</span>' for c in x) + '</span>')
        elif k == 'p': o.append(f'（<span class="pa">{E(x) if teacher else ""}</span>）')
    return ''.join(o)

def item_lines(p, idx_title):
    """回傳 [(type, [cells])]；cell＝tokens；同一段的 cells 之後再兩兩配成一直行"""
    out = []
    ex = []
    for s in p['ex']:
        ex.append(('g', s[0]) if isinstance(s, tuple) else ('b', s))
    out.append(('title', [[('t', idx_title)], [('t', '例　')] + ex]))
    poss = [s[1] for s in p['ex'] if isinstance(s, tuple)]
    leg = 'Ａ名詞（人、東西、地方、心意）　Ｂ動詞（動作）　Ｃ形容詞（樣子）' + ('　Ｄ量詞（一＋疊字量詞）' if '量' in poss else '')
    out.append(('label', [[('t', '① 每個部分是哪一種詞？寫代號。')]]))
    out.append(('label', [[('t', leg)]]))
    code = {'名': 'Ａ', '動': 'Ｂ', '形': 'Ｃ', '量': 'Ｄ'}
    slots = [s for s in p['ex'] if isinstance(s, tuple)]
    cells = []
    for i in range(0, len(slots), 2):
        c = []
        for s in slots[i:i + 2]: c += [('t', '「' + s[0] + '」'), ('p', code[s[1]]), ('t', '　')]
        cells.append(c)
    out.append(('main', cells))
    out.append(('label', [[('t', '② 哪一個和例子的結構、字數都一樣？寫代號。')]]))
    cells = []
    for k, (a, b, ans) in enumerate(p['pick']):
        cells += [[('t', CN[k] + '、'), ('p', ans), ('t', 'Ａ ' + a)], [('t', '　　Ｂ ' + b)]]
    out.append(('main', cells))
    out.append(('label', [[('t', '③ 補一格：照詞性和格子的字數寫。')]]))
    out.append(('main', [tok(s) + [('s', '　' + q)] for s, q in p['one']]))
    out.append(('label', [[('t', '④ 補兩格以上：看情境，照格子的字數寫。')]]))
    out.append(('main', [[('s', '【' + c + '】')] + tok(s) for c, s in p['two']]))
    out.append(('label', [[('t', '⑤ 考試這樣考：' + p['kind'] + '。自己數字數，寫在格子裡。')]]))
    exs = ''.join(s[0] if isinstance(s, tuple) else s for s in p['ex'])
    out.append(('main', [[('t', '例 ' + exs)], [('t', '→ '), ('sq', p['exam'])] + ([('t', p['end'])] if p.get('end') else [])]))
    return out

MEAS = {}
def LL(c): return MEAS.get(id(c), L(c))

def columns(lines):
    cols = []
    for typ, cells in lines:
        if typ == 'label':
            cols.append(('label', cells)); continue
        i = 0
        while i < len(cells):
            if i + 1 < len(cells) and LL(cells[i]) <= HALF and LL(cells[i + 1]) <= HALF:
                cols.append((typ, cells[i:i + 2])); i += 2
            else:
                cols.append((typ, cells[i:i + 1])); i += 1
    return cols

def paginate(cols):
    pages, cur, w = [], [], 0
    cap = PW - 2 * M - W['head']
    for k, c in enumerate(cols):
        cw = W[c[0]]
        need = cw + sum(W[x[0]] for x in cols[k + 1:k + 4]) if c[0] == 'title' else cw + (W[cols[k + 1][0]] if c[0] == 'label' and k + 1 < len(cols) else 0)
        if w + need > cap and cur:
            pages.append(cur); cur, w = [], 0
        cur.append(c); w += cw
    if cur: pages.append(cur)
    return pages

CSS = '''@font-face{font-family:Iansui;src:url(data:font/ttf;base64,FONT)}
@page{size:182mm 257mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Iansui;color:#111}
.page{width:182mm;height:257mm;padding:9mm;writing-mode:vertical-rl;display:flex;flex-direction:column;flex-wrap:nowrap;page-break-after:always;overflow:hidden}
.col{display:flex;flex-direction:row;height:100%;flex:0 0 auto;align-items:flex-start}
.cell{flex:0 0 50%;padding-block-start:0}
.cell.full{flex:0 0 100%}
.main{width:10.6mm;font-size:6.6mm;line-height:10.6mm}
.title{width:10.6mm;font-size:6.6mm;line-height:10.6mm}
.title .cell:first-child{flex:0 0 auto;margin-inline-end:6mm}
.title .cell:first-child{font-weight:bold;background:#fff200;line-height:1;padding:1mm .6mm;height:auto;align-self:center}
.label{width:6.6mm;font-size:4.2mm;line-height:6mm;background:#e6e6e6;margin:0 .8mm 0 .8mm;padding-block-start:1mm}
.head{width:9mm;font-size:5mm;line-height:9mm;font-weight:bold;border-left:.4mm solid #111;margin-left:1.5mm;justify-content:space-between}
.head .cell{flex:0 0 auto}
.head .nm{font-weight:normal;font-size:4.2mm}
b{font-weight:bold}.g{color:#00a050}
.sm{font-size:4.2mm;color:#555}
.grp{display:inline-block;margin-inline:.6mm;line-height:0;vertical-align:middle}
.sq{display:inline-block;width:8.2mm;height:8.2mm;border:.35mm solid #333;margin-block-end:.5mm;font-size:6mm;line-height:7.6mm;text-align:center;color:#c01f1f;font-weight:bold}
.pa{display:inline-block;min-height:9mm;color:#c01f1f;font-weight:bold;text-align:center}
.ref{color:#c01f1f}
.note{color:#c01f1f;font-size:4mm}
'''

def page_html(cols, no, teacher, first):
    h = ['<div class="page">']
    nm = ('<span class="ref">③～⑤為參考答案</span>' if teacher else '姓名：＿＿＿＿＿＿') if first else ''
    h.append(f'<div class="col head"><div class="cell">{no}　照樣寫短語．照樣造句{"（教師版）" if teacher else ""}</div><div class="cell nm">{nm}</div></div>')
    for typ, cells in cols:
        h.append(f'<div class="col {typ}">')
        for c in cells:
            cls = 'cell' + (' full' if len(cells) == 1 and typ != 'title' else '')
            h.append(f'<div class="{cls}">{render(c, teacher)}</div>')
        h.append('</div>')
    h.append('</div>')
    return ''.join(h)

def build_lines(no, items, teacher):
    lines = []
    cnt = {}
    for p in items:
        cnt[p['kind']] = cnt.get(p['kind'], 0) + 1
        same = sum(1 for q in items if q['kind'] == p['kind'])
        lines += item_lines(p, p['kind'] + (CN[cnt[p['kind']] - 1] if same > 1 else ''))
    return lines

def measure_html(lines, teacher, font):
    cells = [c for t, cs in lines for c in cs if t == 'main']
    body = ''.join(f'<div class="m main"><span class="mc">{render(c, teacher)}</span></div>' for c in cells)
    css = CSS.replace("FONT", subset(font, body)) + '.m{writing-mode:vertical-rl;height:auto;white-space:nowrap;display:block}.mc{display:inline-block}'
    return cells, f'<!doctype html><meta charset="utf-8"><style>{css}</style><div style="writing-mode:vertical-rl">{body}</div>'

def build_html(no, lines, teacher, font):
    pages = paginate(columns(lines))
    body = ''.join(page_html(c, no, teacher, i == 0) for i, c in enumerate(pages))
    return f'<!doctype html><meta charset="utf-8"><style>{CSS.replace("FONT", subset(font, body))}</style>{body}', len(pages)

def subset(font, text):
    import base64, io
    from fontTools import subset as fs
    from fontTools.ttLib import TTFont
    f = TTFont(font); o = fs.Options(); o.layout_features = ['*']
    sb = fs.Subsetter(o); sb.populate(text=html.unescape(re.sub(r'<[^>]+>', '', text)) + '（）＿：，。、「」【】→①②③④⑤ＡＢ0123456789'); sb.subset(f)
    bio = io.BytesIO(); f.save(bio); return base64.b64encode(bio.getvalue()).decode()

async def main(font, outdir):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page()
        for key, (no, items) in LESSONS.items():
            d = os.path.join(outdir, key); os.makedirs(d, exist_ok=True)
            for teacher, name in ((False, 'zy'), (True, 'zy_teacher')):
                lines = build_lines(no, items, teacher)
                cells, mh = measure_html(lines, False, os.path.abspath(font))
                mp = os.path.join(d, name + '_m.html'); open(mp, 'w', encoding='utf-8').write(mh)
                await pg.goto('file://' + os.path.abspath(mp)); await pg.evaluate('document.fonts.ready')
                hs = await pg.evaluate("[...document.querySelectorAll('.mc')].map(e=>e.getBoundingClientRect().height*25.4/96)")
                os.remove(mp)
                MEAS.clear(); MEAS.update({id(c): h + 3 for c, h in zip(cells, hs)})
                over = [h for h in hs if h > H]
                if over: print('TOO LONG', key, over)
                h, n = build_html(no, lines, teacher, os.path.abspath(font))
                open(os.path.join(d, name + '.html'), 'w', encoding='utf-8').write(h)
                await pg.goto('file://' + os.path.abspath(os.path.join(d, name + '.html')))
                await pg.evaluate('document.fonts.ready')
                await pg.pdf(path=os.path.join(d, name + '.pdf'), width='182mm', height='257mm', print_background=True)
                print(key, name, n, 'pages')
        await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2]))
