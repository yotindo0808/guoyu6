# 第十～十二課 照樣寫短語．照樣造句練習單（B5 直書）
# 沿用句型練習單（jx_sheet9.py）的正面版型：看例子 → 選出可以接在後面的 → 在框裡接出前半或後半。
# 不放背面的「自己寫＋格子」。題目、選項與參考答案都是自編，避開試卷原答案。
# 用法：python3 zy_lessons.py 句型練習單.pptx（任一課的 jx.pptx 當版型） 輸出資料夾
import sys, os, copy
from pptx import Presentation
import jx_sheet9 as J
from jx_sheet9 import segs, rewrite, add_red, by

LESSONS = {
 '10': ('第十課', [
  dict(kind='照樣寫短語', ex='熱騰騰**的**晚飯', form='結構：（疊字）的（東西）',
       pick=[('冷冰冰**的**', '汽水', '很冷', 'Ａ'), ('香噴噴**的**', '好香', '烤雞', 'Ｂ')],
       front='白茫茫**的**', fref='大霧', back='**的**稻田', bref='綠油油'),
  dict(kind='照樣寫短語', ex='**對**女兒**表現出**滿滿**的**愛護**和**體貼', form='結構：對（誰）表現出（疊字）的（心意）和（心意）',
       pick=[('**對**老師**表現出**深深**的**', '敬意和感謝', '很尊敬', 'Ａ'), ('**對**小狗**表現出**滿滿**的**', '好可愛', '關心和疼愛', 'Ｂ')],
       front='**對**轉學生**表現出**濃濃**的**', fref='熱情和關心', back='**的**鼓勵和支持', bref='對參賽的哥哥表現出大大'),
  dict(kind='照樣造句', ex='佩斯彈**著**老舊**的**鋼琴。', form='結構：（誰）（做什麼）著（怎麼樣）的（東西）。',
       pick=[('爺爺穿**著**', '很舊', '厚厚的毛衣。', 'Ｂ'), ('妹妹抱**著**', '軟綿綿的娃娃。', '在睡覺。', 'Ａ')],
       front='哥哥背**著**', fref='沉重的書包。', back='**的**雨傘。', bref='媽媽撐著鮮紅'),
 ]),
 '11': ('第十一課', [
  dict(kind='照樣寫短語', ex='美景**如**畫', form='結構：（什麼）如（像什麼）　「如」就是「像」',
       pick=[('光陰**如**', '箭', '很快', 'Ａ'), ('揮汗**如**', '很熱', '雨', 'Ｂ')],
       front='膚白**如**', fref='雪', back='**如**山', bref='堆積'),
  dict(kind='照樣寫短語', ex='迴盪**在**山野間歡喜**的**歌聲', form='結構：（動作）在（地方）（怎麼樣）的（東西）',
       pick=[('飄散**在**廚房裡', '香甜的氣味', '很好吃', 'Ａ'), ('閃爍**在**夜空中', '好漂亮', '明亮的星光', 'Ｂ')],
       front='飛舞**在**花叢間', fref='美麗的蝴蝶', back='**的**浪花', bref='拍打在岸邊雪白'),
  dict(kind='照樣造句', ex='珍珠**般**閃耀**的**星星發出溫柔**的**光芒。', form='結構：（像什麼）般（怎麼樣）的（東西）（動作）（怎麼樣）的（東西）。',
       pick=[('棉花**般**柔軟**的**白雲', '飄過蔚藍的天空。', '很柔軟。', 'Ａ'), ('雪花**般**潔白**的**羽毛', '很白。', '落在寧靜的湖面。', 'Ｂ')],
       front='鏡子**般**平靜**的**湖面', fref='映出青翠的山影。', back='照亮漆黑**的**夜空。', bref='玉盤般明亮的月亮'),
 ]),
 '12': ('第十二課', [
  dict(kind='照樣寫短語', ex='一道道乾裂**的**痕跡', form='結構：（一＋疊字量詞）（怎麼樣）的（東西）',
       pick=[('一朵朵', '鮮紅的玫瑰', '很漂亮', 'Ａ'), ('一棵棵', '好高', '高大的樹木', 'Ｂ')],
       front='一片片', fref='翠綠的葉子', back='**的**小魚', bref='一條條活潑'),
  dict(kind='照樣寫短語', ex='蒼茫**的**暮色籠罩**著**鎮郊', form='結構：（怎麼樣）的（東西）（動作）著（地方）',
       pick=[('溫暖**的**陽光', '照亮著教室', '很溫暖', 'Ａ'), ('濃濃**的**花香', '好香', '瀰漫著花園', 'Ｂ')],
       front='厚厚**的**白雪', fref='覆蓋著屋頂', back='籠罩**著**城市', bref='灰暗的烏雲'),
 ]),
}
CN = '一二三'

def drop_slide(pr, idx):
    sid = pr.slides._sldIdLst[idx]; pr.part.drop_rel(sid.rId); pr.slides._sldIdLst.remove(sid)

def build(src, out, no, items, teacher):
    pr = Presentation(src)
    keep = [0, 2, 4][:len(items)]
    for i in reversed(range(len(pr.slides))):
        if i not in keep: drop_slide(pr, i)
    nk = {}
    for i, (f, p) in enumerate(zip(pr.slides, items)):
        nk[p['kind']] = nk.get(p['kind'], 0) + 1
        same = sum(1 for q in items if q['kind'] == p['kind'])
        title = p['kind'] + (CN[nk[p['kind']] - 1] if same > 1 else '')
        rewrite(by(f, '標題'), [(title, False)])
        rewrite(by(f, '標題', 1), [(no, False), (' ', False), ('照樣寫', False)])
        t4 = by(f, 'Text 4'); t4.left += 80000; t4.height = 8429040
        rewrite(t4, [('例　', False)] + segs(p['ex']))
        hint = by(f, '小標', 0)
        fm = copy.deepcopy(hint._element); hint._element.addprevious(fm)
        fs = [s for s in f.shapes if s._element is fm][0]; fs.name = '結構'
        fs.left = t4.left - fs.width - 40000
        rewrite(fs, [(p['form'], False)])
        for r in fs.text_frame.paragraphs[0].runs: r.font.size = 177800
        rewrite(hint, [('選出可以接在後面的，寫代號。', False)])
        for k, (stem, a, bb, ans) in enumerate(p['pick']):
            tb = by(f, 'Text 7' if k == 0 else 'Text 9'); ob = by(f, 'Text 8' if k == 0 else 'Text 10')
            blank = [('(      ', False), (ans if teacher else ' ', False, teacher), ('      )', False)]
            rewrite(tb, [(CN[k] + '、', False)] + segs(stem) + blank)
            rewrite(ob, [('Ａ　', False)] + segs(a) + [('　　Ｂ　', False)] + segs(bb))
        rewrite(by(f, '小標', 1), [('在框裡照樣接出後半或前半。', False)])
        rewrite(by(f, 'Text 12'), [('一、', False)] + segs(p['front']))
        rewrite(by(f, 'Text 14'), segs(p['back']))
        if teacher:
            add_red(by(f, 'Text 12'), p['fref'])
            t13 = by(f, 'Text 13'); t13.height = by(f, 'Text 14').top - t13.top - 20000
            add_red(t13, p['bref'])
    pr.save(out)

if __name__ == '__main__':
    src, outdir = sys.argv[1:3]
    for no, (name, items) in LESSONS.items():
        o = os.path.join(outdir, no); os.makedirs(o, exist_ok=True)
        build(src, os.path.join(o, 'zy.pptx'), name, items, False)
        build(src, os.path.join(o, 'zy_teacher.pptx'), name, items, True)
    print('ok')
