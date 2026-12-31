# 期末重點整理（第七～十二課）B5：國字注音摺頁自我測驗＋易混字＋照樣寫結構
# 國字注音：右側答案欄沿虛線往後摺，學生不看課本、自己寫，再翻開對答案。
# 用法：python3 fin_review.py plain.html 字型.ttf 輸出.pdf
import sys, re, json, html, asyncio, base64, io

VS = re.compile('[\U000E0100-\U000E01EF]')
IDS = ['7', '8', '9', '10', '11', '12']

CONF = {  # 易混字：本課字（粗體）＋容易混淆的字
 '7': '仰望／壓抑　緬懷／靦腆　濺起／實踐　裙襬／擺放　恣意／姿勢　捷徑／使勁　謹記／僅差　恰好／洽談',
 '8': '寓言／禮遇　赫赫有名／嚇一跳　順遂／追逐　諷刺／楓葉　蒙蔽／硬幣／利弊　不妨／模仿／拜訪　誘導／透明',
 '9': '旗幟／期待／欺負／下棋　標幟／知識／編織　站崗／大綱／剛才　貴姓／個性　倘若／流淌／躺下／一趟　書僮／撞到／憧憬　撤退／撒落　諸位／情緒　丞相／承認',
 '10': '耶誕節／邪惡　郊外／效果　慈祥／詳細／洋蔥／打烊　劈啪／隔壁／手臂　辯護／分辨／辦法／辮子／花瓣　貧窮／貪玩　稍待／樹梢／銷售／俏皮／消失　衷心／哀傷／衰弱　鋼琴／大綱',
 '11': '活潑／撥打　雪橇／撬開　草莓／發霉／梅花　灌水／鐵罐／觀賞　釀酒／土壤／讓位　煥發／交換／呼喚／渙散　門鈴／玲瓏／伶俐／聆聽',
 '12': '車廂／相反　淒涼／棲息　欄杆／攔下／燦爛／波瀾　隧道／順遂／燧石　柵欄／刪掉／珊瑚　貫注／習慣　岔路／花盆　陰天／樹蔭　亂扔／仍然',
}
ZY = [  # 照樣寫：例子／結構（依詞性）
 ('第十課', '熱騰騰的晚飯', '形容詞（疊字）＋的＋名詞'),
 ('第十課', '對女兒表現出滿滿的愛護和體貼', '對＋名詞＋表現出＋形容詞（疊字）＋的＋名詞＋和＋名詞'),
 ('第十課', '佩斯彈著老舊的鋼琴。', '名詞＋動詞＋著＋形容詞＋的＋名詞'),
 ('第十一課', '美景如畫', '名詞＋如＋名詞'),
 ('第十一課', '迴盪在山野間歡喜的歌聲', '動詞＋在＋名詞（地方）＋形容詞＋的＋名詞'),
 ('第十一課', '珍珠般閃耀的星星發出溫柔的光芒。', '名詞＋般＋形容詞＋的＋名詞＋動詞＋形容詞＋的＋名詞'),
 ('第十二課', '一道道乾裂的痕跡', '量詞（一＋疊字）＋形容詞＋的＋名詞'),
 ('第十二課', '蒼茫的暮色籠罩著鎮郊', '形容詞＋的＋名詞＋動詞＋著＋名詞（地方）'),
]

def load(f):
    s = open(f, encoding='utf-8').read(); k = 'const LESSONS = '; i = s.index(k) + len(k)
    return json.JSONDecoder().raw_decode(s, i)[0]

def E(x): return html.escape(x)

def items(o):
    out = []
    for l in IDS:
        L = o[l]; out.append(('h', f"{VS.sub('', L['no'])}　{VS.sub('', L['title'])}"))
        for k, c in enumerate(L['cards']):
            w = VS.sub('', c['pw']).rstrip('，。！？'); ch = c['c']; z = c['cz']
            i = w.index(ch)
            if k % 2 == 0:   # 看注音寫國字
                q = E(w[:i]) + f'<span class="zy">（{E(z)}）</span>' + E(w[i + 1:]); a = E(w)
            else:            # 看國字寫注音
                q = E(w[:i]) + f'<u>{E(ch)}</u>' + E(w[i + 1:]); a = f'{E(ch)}：{E(z)}'
            out.append(('q', q, a, k % 2))
    return out

CSS = '''@font-face{font-family:F;src:url(data:font/ttf;base64,FONT)}
@page{size:182mm 257mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:F;color:#111}
.page{width:182mm;height:257mm;padding:8mm 8mm 6mm;page-break-after:always;overflow:hidden;position:relative}
h1{font-size:6mm;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:.4mm solid #111;padding-bottom:1mm}
h1 small{font-size:4mm;font-weight:normal}
.how{font-size:3.7mm;margin:1.2mm 0 1.5mm;color:#333}
table{border-collapse:collapse;width:100%}
td{border:.25mm solid #888;height:9.6mm;font-size:5.6mm;padding:0 1.5mm;vertical-align:middle}
td.w{width:24mm}
td.q{width:36mm;white-space:nowrap}
td.f{width:0;border:none;border-left:.5mm dashed #444;padding:0}
td.a{width:21mm;font-size:4.2mm;color:#333;white-space:nowrap;padding:0 1mm}
tr.h td{background:#e6e6e6;font-size:4.4mm;font-weight:bold;height:7mm}
.zy{font-size:4.6mm}
u{text-decoration:underline;text-underline-offset:1mm;font-weight:bold}
.tag{font-size:3.4mm;color:#666;margin-right:1mm}
.fold{position:absolute;right:46mm;top:21mm;font-size:3.2mm;color:#444;background:#fff;padding:0 1mm}
h2{font-size:5mm;margin:2.5mm 0 1.5mm;border-left:1.5mm solid #111;padding-left:1.5mm}
.cf td{font-size:4.4mm;height:auto;padding:1.1mm 1.5mm;line-height:1.45}
.cf td:first-child{width:20mm;font-weight:bold;font-size:4.2mm;white-space:nowrap}
.cf b{font-weight:bold;background:#fff2a8}
.zt td{font-size:4.2mm;height:8mm;padding:.6mm 1.5mm}
.zt td:first-child{width:18mm;font-size:3.8mm;white-space:nowrap}
.zt td:nth-child(2){width:62mm}
.tip{font-size:3.9mm;margin-top:1.5mm;line-height:1.5}
'''

def page_q(rows, first, n, tot):
    h = ['<div class="page">']
    h.append(f'<h1><span>期末重點整理｜國字注音自我測驗</span><small>{"姓名：＿＿＿＿＿＿" if first else ""}　{n}/{tot}</small></h1>')
    if first: h.append('<div class="how">寫法：沿虛線把右邊答案欄往後摺，不看課本，在空格寫出國字或注音；寫完再翻開對答案，寫錯的圈起來再練。</div>')
    h.append('<table>')
    for r in rows:
        if r[0] == 'h': h.append(f'<tr class="h"><td colspan="4">{r[1]}</td><td class="f"></td><td class="a"></td><td class="a"></td></tr>')
        else:
            a, b = r[1], r[2] if len(r) > 2 else None
            cell = lambda x: (f'<td class="q"><span class="tag">{"寫國字" if x[3] == 0 else "寫注音"}</span>{x[1]}</td><td class="w"></td>') if x else '<td class="q"></td><td class="w"></td>'
            h.append(f'<tr>{cell(a)}{cell(b)}<td class="f"></td><td class="a">{a[2] if a else ""}</td><td class="a">{b[2] if b else ""}</td></tr>')
    h.append('</table></div>')
    return ''.join(h)

def page_last():
    h = ['<div class="page"><h1><span>期末重點整理｜易混字．照樣寫</span><small>4/4</small></h1>']
    h.append('<h2>易混字：先看部首想意思，再放進詞語裡判斷</h2><table class="cf">')
    for l, s in CONF.items():
        no = {'7': '第七課', '8': '第八課', '9': '第九課', '10': '第十課', '11': '第十一課', '12': '第十二課'}[l]
        segs = []
        for grp in s.split('　'):
            ws = grp.split('／'); segs.append('<b>' + E(ws[0]) + '</b>／' + '／'.join(E(x) for x in ws[1:]))
        h.append(f'<tr><td>{no}</td><td>{"　".join(segs)}</td></tr>')
    h.append('</table><h2>照樣寫：詞性一樣、字數一樣，固定的字不要改</h2><table class="zt">')
    for no, ex, st in ZY: h.append(f'<tr><td>{no}</td><td>{E(ex)}</td><td>{E(st)}</td></tr>')
    h.append('</table><div class="tip">照樣寫三步驟：① 圈出不能改的字（的、著、如、般、在、和）② 判斷每個部分是名詞、動詞、形容詞還是量詞，數一數有幾個字 ③ 換成詞性和字數都一樣的詞，再讀一次看通不通順。</div></div>')
    return ''.join(h)

def subset(font, text):
    from fontTools import subset as fs
    from fontTools.ttLib import TTFont
    f = TTFont(font); o = fs.Options(); o.layout_features = ['*']
    sb = fs.Subsetter(o); sb.populate(text=html.unescape(re.sub(r'<[^>]+>', '', text)) + '０１２３４５６７８９/'); sb.subset(f)
    b = io.BytesIO(); f.save(b); return base64.b64encode(b.getvalue()).decode()

def build(o, font, per=22):
    its = items(o); rows = []; i = 0
    while i < len(its):
        if its[i][0] == 'h': rows.append(its[i]); i += 1; continue
        pair = [its[i]] + ([its[i + 1]] if i + 1 < len(its) and its[i + 1][0] == 'q' else [])
        rows.append(('r',) + tuple(pair)); i += len(pair)
    pages = []; cur = []
    cap = per
    for r in rows:
        lim = cap - (2 if not pages else 0)
        if len(cur) >= lim or (r[0] == 'h' and len(cur) >= lim - 1):
            pages.append(cur); cur = []
        cur.append(r)
    if cur: pages.append(cur)
    tot = len(pages) + 1
    body = ''.join(page_q(p, k == 0, k + 1, tot) for k, p in enumerate(pages)) + page_last().replace('4/4', f'{tot}/{tot}')
    return f'<!doctype html><meta charset="utf-8"><style>{CSS.replace("FONT", subset(font, body))}</style>{body}', tot

async def main(src, font, out):
    from playwright.async_api import async_playwright
    h, n = build(load(src), font)
    hp = out.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write(h)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = await b.new_page()
        await pg.goto('file://' + hp); await pg.evaluate('document.fonts.ready')
        ov = await pg.evaluate("[...document.querySelectorAll('.page')].map(p=>p.scrollHeight>p.clientHeight+1)")
        await pg.pdf(path=out, width='182mm', height='257mm', print_background=True); await b.close()
    print(n, 'pages', 'overflow', ov)

if __name__ == '__main__':
    asyncio.run(main(*sys.argv[1:4]))
