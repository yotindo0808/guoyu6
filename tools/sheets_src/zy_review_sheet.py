# 照樣寫短語・照樣造句｜考前總複習（第十～十二課）A4 學習單
# 題目來源：大補帖〈語句練習〉第十～十二課的短語、短句（＝段考的照樣寫短語、照樣造句）。
# 第七～九課的大補帖與試卷都沒有這類題目，所以不放。參考答案為自編，避開試卷原答案。
# 用法：python3 zy_review_sheet.py 輸出資料夾   → zy.docx、zy_teacher.docx
import sys, os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = 'Iansui 0.93'
RED = RGBColor(0xC0, 0x39, 0x2B); GRAY = RGBColor(0x66, 0x66, 0x66); BLUE = RGBColor(0x1F, 0x4E, 0x9A)
# (課, 題型, 例, 結構, 第一部分參考, 第二部分參考)
ITEMS = [
    ('第十課', '照樣寫短語', '（熱騰騰）的（晚飯）', '（疊字形容詞）的（東西）', '（綠油油）的（稻田）', '（亮晶晶）的（星星）'),
    ('第十課', '照樣寫短語', '對（女兒）表現出（滿滿）的（愛護）和（體貼）', '對（誰）表現出（疊字形容詞）的（情感）和（情感）', '對（老師）表現出（深深）的（敬意）和（感謝）', '對（弟弟）表現出（濃濃）的（關心）和（照顧）'),
    ('第十課', '照樣造句', '（佩斯）（彈）著（老舊）的（鋼琴）。', '（誰）（做什麼）著（怎麼樣）的（東西）。', '（爺爺）（戴）著（圓圓）的（眼鏡）。', '（媽媽）（拿）著（漂亮）的（雨傘）。'),
    ('第十一課', '照樣寫短語', '（美景）如（畫）', '（什麼）如（像什麼）', '（光陰）如（箭）', '（歲月）如（梭）'),
    ('第十一課', '照樣寫短語', '（迴盪）在（山野間）（歡喜）的（歌聲）', '（動作）在（地方）（形容詞）的（東西）', '（飄散）在（廚房裡）（香甜）的（氣味）', '（閃爍）在（夜空中）（明亮）的（星光）'),
    ('第十一課', '照樣造句', '（珍珠）般（閃耀）的（星星）｜（發出）（溫柔）的（光芒）。', '（像什麼）般（怎麼樣）的（東西）（動作）（怎麼樣）的（東西）。', '（棉花）般（柔軟）的（白雲）（飄過）（蔚藍）的（天空）。', '（雪花）般（潔白）的（羽毛）（飄落）（寧靜）的（湖面）。'),
    ('第十二課', '照樣寫短語', '（一道道）（乾裂）的（痕跡）', '（疊字量詞）（形容詞）的（東西）', '（一顆顆）（閃亮）的（星星）', '（一片片）（翠綠）的（葉子）'),
    ('第十二課', '照樣寫短語', '（蒼茫）的（暮色）（籠罩）著（鎮郊）', '（形容詞）的（東西）（動作）著（地方）', '（溫暖）的（陽光）（照亮）著（教室）', '（濃濃）的（花香）（瀰漫）著（花園）'),
]
NUM = '⒈⒉⒊⒋⒌⒍⒎⒏'

def font(run, size, bold=False, color=None):
    run.font.name = FONT; run.font.size = Pt(size); run.font.bold = bold
    if color: run.font.color.rgb = color
    rpr = run._r.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for k in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(k), FONT)

def para(doc, after=4, before=0, indent=None, keep=False):
    p = doc.add_paragraph(); pf = p.paragraph_format; pf.space_after = Pt(after); pf.space_before = Pt(before); pf.line_spacing = 1.25
    if indent is not None: pf.left_indent = Cm(indent)
    if keep: pf.keep_with_next = True
    return p

def bracket_line(p, s, size, filled=None, color=None):
    """把（…）裡的字放大顯示；filled=None 時括號內留空白讓學生寫；｜是寫字行的換行位置"""
    if filled is None and '｜' in s:
        a, b = s.split('｜'); bracket_line(p, a, size, None); p.add_run().add_break(); font(p.add_run('　　'), size); bracket_line(p, b, size, None); return
    s = s.replace('｜', '')
    parts = re.split(r'(（[^）]*）)', s)
    for x in parts:
        if not x: continue
        if x.startswith('（'):
            inner = x[1:-1]
            if filled is None:
                font(p.add_run('（'), size); font(p.add_run('　' * max(3, len(inner) + 1)), size); font(p.add_run('）'), size)
            else:
                font(p.add_run('（'), size); font(p.add_run(inner), size, True, color); font(p.add_run('）'), size)
        else:
            font(p.add_run(x), size)

def build(teacher, out):
    doc = Document(); sc = doc.sections[0]
    sc.page_width, sc.page_height = Cm(21), Cm(29.7)
    sc.left_margin = sc.right_margin = Cm(1.8); sc.top_margin = Cm(1.4); sc.bottom_margin = Cm(1.2)
    p = para(doc, 0); font(p.add_run('第十～十二課｜照樣寫短語．照樣造句（考前總複習）'), 16, True)
    if teacher: font(p.add_run('　教師版'), 12, True, RED)
    p = para(doc, 2); p.alignment = 2; font(p.add_run('姓名：＿＿＿＿＿＿'), 12)
    p = para(doc, 6); font(p.add_run('括號（　）裡的詞可以換，括號外面的字照抄。換上去的詞，意思要和原本的詞同一類。'), 13)
    # 一、看結構寫
    p = para(doc, 4, 4, keep=True); font(p.add_run('一、先看結構，再照樣寫'), 15, True, BLUE)
    for k, (no, kind, ex, form, r1, r2) in enumerate(ITEMS):
        p = para(doc, 0, 4, 0, True); font(p.add_run(f'{NUM[k]} {kind}（{no}）'), 12, False, GRAY)
        p = para(doc, 0, 0, 0.7, True); font(p.add_run('例　'), 15, True); bracket_line(p, ex, 15, filled=True)
        p = para(doc, 0, 0, 0.7, True); font(p.add_run('結構　'), 12, False, GRAY)
        for x in re.split(r'(（[^）]*）)', form):
            if x: font(p.add_run(x), 12, False, GRAY)
        p = para(doc, 8, 2, 0.7); font(p.add_run('寫　'), 15, True)
        bracket_line(p, r1 if teacher else ex, 15, filled=True if teacher else None, color=RED)
    # 二、考試這樣考
    doc.add_page_break()
    p = para(doc, 2); font(p.add_run('二、考試這樣考：再寫一個和第一部分不一樣的'), 15, True, BLUE)
    p = para(doc, 8); font(p.add_run('沒有結構提示了。先找出括號外面不能改的字，再把括號裡換成新的詞。'), 13)
    for k, (no, kind, ex, form, r1, r2) in enumerate(ITEMS):
        p = para(doc, 0, 6, 0, True); font(p.add_run(f'{NUM[k]} '), 15); font(p.add_run('例　'), 15, True); bracket_line(p, ex, 15, filled=True)
        p = para(doc, 10, 4, 0.7); font(p.add_run('˙　'), 15, True)
        bracket_line(p, r2 if teacher else ex, 15, filled=True if teacher else None, color=RED)
    if teacher:
        p = para(doc, 0, 10); font(p.add_run('評量原則：括號外的字一字不漏照抄；換上的詞和原詞同一類（例：疊字形容詞換疊字形容詞、地方換地方）；前後搭配合理、讀起來通順。參考答案不是唯一答案。'), 12, False, RED)
    doc.save(out)

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    build(False, os.path.join(o, 'zy.docx')); build(True, os.path.join(o, 'zy_teacher.docx'))
    print('ok')
