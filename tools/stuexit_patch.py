"""學生模式「老師」按鈕：移到畫面上方看得到的地方，並可用課文密碼解除（沒有註冊帳號的老師也能用）。
build_lock.py 會自動套用；同一個檔案重跑不會重複修改。"""
import sys, re
JS_OLD = [
    ('const b = el("button", { type: "button", id: "tunlock", title: "老師用：解除學生模式" }, "老師");',
     'const b = el("button", { type: "button", id: "tunlock", title: "老師用：輸入老師帳號密碼或課文密碼，解除學生模式" }, "🔑 老師");'),
    ('if (!a.value.trim() || !p.value) { msg.textContent = "請輸入帳號和密碼。"; return; }',
     'if (!p.value) { msg.textContent = "請輸入密碼。"; return; }'),
    ('try { await doLogin(a.value, p.value); location.replace(location.pathname + "?t" + location.hash); }',
     '/* 帳號空著：當作課文密碼，能打開加密課文就算通過 */\n      try { if (a.value.trim()) await doLogin(a.value, p.value); else { try { await openWithKey(await deriveKey(p.value)); } catch (e2) { throw { pw: 1 }; } } location.replace(location.pathname + "?t" + location.hash); }'),
    # 建置後的檔案在「不對」中間可能夾了選字符號，所以只比對前半段
    ('catch (e) { msg.textContent = e && e.ok === false ? errMsg(e)',
     'catch (e) { msg.textContent = e && e.pw ? "課文密碼不對，請再試一次。" : e && e.ok === false ? errMsg(e)'),
    ('"這台裝置目前是學生模式。輸入老師的帳號和密碼，就能恢復投影上課與教師管理。"',
     '"這台裝置目前是學生模式。輸入老師的帳號和密碼，就能恢復投影上課與教師管理。<br>沒有註冊帳號的話，帳號空著，密碼欄輸入課文密碼。"'),
]
CSS_OLD = "#tunlock { position: fixed; left: 6px; bottom: 6px; z-index: 61; font-family: var(--ui); font-size: 12px; color: var(--muted); background: transparent; border: 1px solid transparent; border-radius: 6px; padding: 2px 6px; opacity: .45; }"
CSS_NEW = ("/* 學生模式的「老師」按鈕：放在上方標題列中間，名字視窗開著時也按得到 */\n"
           "#tunlock { position: fixed; left: 50%; top: 7px; transform: translateX(-50%); z-index: 61; font-family: var(--ui); font-size: 14px; color: #fff; background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.6); border-radius: 8px; padding: 4px 12px; cursor: pointer; }")
CSS_OLD2 = "#tunlock:hover, #tunlock:focus { opacity: 1; border-color: var(--line); }"
CSS_NEW2 = "#tunlock:hover, #tunlock:focus { background: rgba(255,255,255,.25); border-color: #fff; }"
def apply(s):
    i = s.find("function teacherUnlockBtn()")
    if i >= 0:
        j = s.find("\nfunction ", i + 10); j = len(s) if j < 0 else j
        body = s[i:j]
        for a, b in JS_OLD:
            if a in body: body = body.replace(a, b, 1)
        s = s[:i] + body + s[j:]
    for a, b in [(CSS_OLD, CSS_NEW), (CSS_OLD2, CSS_NEW2)]:
        if a in s: s = s.replace(a, b, 1)
    return s
