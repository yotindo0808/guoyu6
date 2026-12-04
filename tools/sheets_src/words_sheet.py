# 詞語選詞填寫紙本（第八～十二課）：A4 一頁，詞庫含兩個用不到的詞；學生版、教師版（紅字答案）
# 版面沿用第七課 sheets/7/words.docx；高年級不用注音體
import sys, random, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = 'Iansui 0.93'
RED = RGBColor(0xC0, 0x39, 0x2B)
# 課次: (標題, [(句子（＿＿是空格）, 答案)], 干擾詞)
L = {
 '8': ('第八課〈狐假虎威〉', [
    ('這本書詳細的＿＿了一位探險家的旅程。', '記述'),
    ('老師花了一年的時間，＿＿了一本班級作文集。', '編纂'),
    ('他不＿＿困難，遇到問題總是勇敢面對。', '畏懼'),
    ('迷路時，可以向路旁的警察＿＿方向。', '詢問'),
    ('漫畫家畫了一隻驕傲的孔雀，＿＿愛炫耀的人。', '諷刺'),
    ('不要被廣告誇大的說法＿＿，買東西前要仔細比較。', '蒙蔽'),
    ('這幅畫已經很完美了，再加上幾朵花反而是＿＿。', '畫蛇添足'),
    ('野貓看到大狗衝過來，嚇得＿＿。', '落荒而逃'),
    ('鑰匙掉進水溝裡，弟弟＿＿，用磁鐵把它吸了上來。', '急中生智'),
   ], ['狐假虎威', '作威作福']),
 '9': ('第九課〈空城計〉', [
    ('老師依照每個人的專長，＿＿園遊會的工作。', '調度'),
    ('警察在銀行附近＿＿，等搶匪出現。', '埋伏'),
    ('奶奶＿＿在椅子上，專心聽我唱歌。', '端坐'),
    ('聽到地震警報，弟弟＿＿，不知道該往哪裡躲。', '驚慌失措'),
    ('比賽到了最後關頭，他仍然＿＿的投出好球。', '氣定神閒'),
    ('巷口突然傳來熱鬧的鑼鼓聲，大家都跑出去＿＿。', '一探究竟'),
    ('他在圖書館裡大聲講電話，＿＿。', '旁若無人'),
    ('颱風來襲，球賽＿＿只好延期。', '迫不得已'),
    ('魔術師的表演又精彩又神奇，讓觀眾都＿＿了。', '折服'),
   ], ['神機妙算', '輕率']),
 '10': ('第十課〈耶誕節〉', [
    ('＿＿時分，天邊染上一片淡淡的橘紅色。', '薄暮'),
    ('老師的一句話＿＿了我，我終於知道自己哪裡做錯了。', '點醒'),
    ('他只想到自己，從不幫助別人，真是＿＿。', '自私自利'),
    ('這種花很＿＿，好幾年才會開一次。', '罕見'),
    ('冬天鑽進＿＿的被窩，真是舒服。', '暖烘烘'),
    ('我＿＿感謝老師這一年來的照顧。', '衷心'),
    ('同一款遊戲玩了一整個暑假，弟弟已經＿＿了。', '厭倦'),
    ('同學誤會小明偷拿東西，我站出來為他＿＿。', '辯護'),
    ('外公笑起來很＿＿，大家都喜歡親近他。', '慈祥'),
   ], ['稍微', '貧窮']),
 '11': ('第十一課〈下午茶風波〉', [
    ('妹妹穿上圍裙，＿＿的學媽媽煮菜。', '有模有樣'),
    ('第一次上臺表演，他緊張得＿＿。', '手足無措'),
    ('爸爸發現新車被刮傷，氣得＿＿。', '暴跳如雷'),
    ('看完這部感人的電影，姐姐＿＿。', '淚流滿面'),
    ('聽到自己得了第一名，他＿＿了好幾秒才回過神來。', '愣住'),
    ('他不是故意撞倒你的，這只是＿＿。', '無心之過'),
    ('弟弟一直＿＿媽媽帶他去動物園。', '央求'),
    ('我把事情的經過說清楚後，朋友終於＿＿了我。', '諒解'),
    ('救難人員＿＿的搜救，終於找到受困的登山客。', '不眠不休'),
   ], ['垂頭喪氣', '和好如初']),
 '12': ('第十二課〈橘子〉', [
    ('他寫功課＿＿，錯了好幾題。', '漫不經心'),
    ('感冒的弟弟躺在床上，說話＿＿。', '有氣無力'),
    ('這部電影的劇情太老套，看起來＿＿。', '索然無味'),
    ('練習了好久還是沒有入選，他感到＿＿。', '心灰意冷'),
    ('看到同學被欺負，我們不能＿＿。', '冷眼旁觀'),
    ('最後一棒的選手＿＿，衝向終點。', '卯足全力'),
    ('考試時，大家都＿＿的寫考卷。', '全神貫注'),
    ('聽了老師的說明，我才＿＿，原來是自己看錯題目。', '恍然大悟'),
    ('一場大雨，把沒帶傘的我淋得很＿＿。', '狼狽'),
   ], ['此時此刻', '全然不同']),
}

def font(run, size, bold=False, color=None):
    run.font.name = FONT; run.font.size = Pt(size); run.font.bold = bold
    if color: run.font.color.rgb = color
    rpr = run._r.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for k in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(k), FONT)

def para(doc, text='', size=14, bold=False, after=4, align=None, line=None):
    p = doc.add_paragraph(); pf = p.paragraph_format; pf.space_after = Pt(after); pf.space_before = Pt(0)
    if line: pf.line_spacing = line
    if align: p.alignment = align
    if text: font(p.add_run(text), size, bold)
    return p

def border(cell, sz=8):
    tcPr = cell._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
    for e in ('top', 'left', 'bottom', 'right'):
        x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), str(sz)); x.set(qn('w:color'), '555555'); b.append(x)
    tcPr.append(b)

def build(no, teacher, out):
    title, items, extra = L[no]
    bank = [a for _, a in items] + extra
    random.Random(int(no) * 7).shuffle(bank)
    doc = Document(); s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(1.8); s.top_margin = Cm(1.4); s.bottom_margin = Cm(1.2)
    p = para(doc, after=2); font(p.add_run(f'{title}｜詞語選詞填寫'), 16, True)
    if teacher: font(p.add_run('　教師版'), 12, True, RED)
    font(p.add_run('　姓名：＿＿＿＿＿＿'), 12)
    para(doc, '從詞庫中選出適合的詞語，把詞語寫在（　　）裡。詞庫有兩個詞用不到。', 14, after=8)
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0); border(c, 10)
    p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; font(p.add_run('詞　庫'), 13)
    for i in range(0, len(bank), 4):
        q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER; q.paragraph_format.space_after = Pt(8)
        font(q.add_run('　　'.join(bank[i:i + 4])), 20)
    para(doc, after=4)
    for k, (sent, ans) in enumerate(items, 1):
        p = para(doc, after=14, line=1.6); p.paragraph_format.left_indent = Cm(0.9); p.paragraph_format.first_line_indent = Cm(-0.9)
        a, b = sent.split('＿＿')
        font(p.add_run(f'{k}.　{a}'), 18)
        if teacher:
            font(p.add_run('（　'), 18); font(p.add_run(ans), 18, True, RED); font(p.add_run('　）'), 18)
        else: font(p.add_run('（　　　　　　）'), 18)
        font(p.add_run(b), 18)
    doc.save(out)

if __name__ == '__main__':
    outdir = sys.argv[1]
    for no in L:
        d = os.path.join(outdir, no); os.makedirs(d, exist_ok=True)
        build(no, False, os.path.join(d, 'words.docx')); build(no, True, os.path.join(d, 'words_teacher.docx'))
    print('ok')
