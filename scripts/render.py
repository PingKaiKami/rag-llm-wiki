"""把投影片 JSON 轉成一個單檔 HTML（不用任何外部套件，離線也能開）。"""
import html

REPO = "https://github.com/PingKaiKami/rag-llm-wiki/blob/main/wiki/"

CSS = """
* { box-sizing: border-box; }
body { margin: 0; font-family: "Microsoft JhengHei", "Noto Sans TC", sans-serif;
       background: #f3f1ea; color: #2b2b2b; }
.deck { width: 100vw; height: 100vh; position: relative; overflow: hidden; }
.slide { position: absolute; inset: 0; padding: 6vh 9vw 12vh; display: none; flex-direction: column; }
.slide.on { display: flex; }
.slide h2 { font-size: clamp(26px, 4vw, 44px); margin: 0 0 3vh; color: #1d4e89;
            border-left: 10px solid #f2a541; padding-left: 16px; }
.slide ul { font-size: clamp(18px, 2.3vw, 28px); line-height: 1.7; margin: 0; padding-left: 1.2em; }
.slide li { margin-bottom: .4em; }
.cover { justify-content: center; align-items: flex-start; background: #1d4e89; color: #fff; }
.cover h2 { color: #fff; border-color: #f2a541; font-size: clamp(34px, 6vw, 68px); }
.cover ul { list-style: none; padding: 0; opacity: .9; }
.example { margin-top: 3vh; background: #fff8e6; border: 2px dashed #f2a541; border-radius: 12px;
           padding: 14px 20px; font-size: clamp(16px, 2vw, 24px); }
.example b { color: #b26b00; }
table { border-collapse: collapse; font-size: clamp(15px, 1.8vw, 22px); margin-top: 2vh; background: #fff; }
td, th { border: 1px solid #c9c4b5; padding: 8px 14px; text-align: left; }
th { background: #dfe9f5; }
.quiz { margin-bottom: 2.5vh; font-size: clamp(17px, 2vw, 24px); }
.quiz p { margin: 0 0 .5em; font-weight: bold; }
.quiz button { font: inherit; font-size: .9em; margin: 0 8px 6px 0; padding: 6px 14px; border-radius: 8px;
               border: 2px solid #1d4e89; background: #fff; cursor: pointer; }
.quiz button.right { background: #c9f2c7; border-color: #2e8b57; }
.quiz button.wrong { background: #f8cccc; border-color: #c0392b; }
.quiz .why { display: none; color: #555; font-size: .9em; }
.src { position: absolute; left: 9vw; bottom: 5vh; font-size: 14px; color: #777; }
.src a { color: #1d4e89; }
.note { display: none; position: absolute; right: 2vw; top: 2vh; width: 30vw; background: #333; color: #eee;
        padding: 12px; border-radius: 8px; font-size: 14px; }
body.shownote .note { display: block; }
.bar { position: fixed; left: 0; bottom: 0; height: 6px; background: #f2a541; transition: width .3s; }
.nav { position: fixed; right: 2vw; bottom: 2.5vh; font-size: 14px; color: #666; }
.nav button { font-size: 18px; padding: 4px 12px; margin-left: 6px; cursor: pointer; }
"""

JS = """
const slides = document.querySelectorAll('.slide');
let cur = 0;
function show(i) {
  cur = Math.max(0, Math.min(slides.length - 1, i));
  slides.forEach((s, k) => s.classList.toggle('on', k === cur));
  document.getElementById('num').textContent = (cur + 1) + ' / ' + slides.length;
  document.querySelector('.bar').style.width = ((cur + 1) / slides.length * 100) + '%';
  location.hash = cur + 1;
}
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') show(cur + 1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') show(cur - 1);
  if (e.key === 'n' || e.key === 'N') document.body.classList.toggle('shownote');
});
// 測驗：點選項就顯示對錯和解釋
document.querySelectorAll('.quiz button').forEach(b => b.onclick = () => {
  const q = b.parentElement;
  b.classList.add(b.dataset.ok === '1' ? 'right' : 'wrong');
  q.querySelector('[data-ok="1"]').classList.add('right');
  q.querySelector('.why').style.display = 'block';
});
show(parseInt(location.hash.slice(1) || '1') - 1);
"""


def e(s):
    return html.escape(str(s or ""))


def render_slide(s):
    kind = s.get("kind", "content")
    out = [f'<section class="slide {"cover" if kind == "cover" else ""}">', f"<h2>{e(s.get('title'))}</h2>"]
    if s.get("bullets"):
        out.append("<ul>" + "".join(f"<li>{e(b)}</li>" for b in s["bullets"]) + "</ul>")
    if s.get("example"):
        out.append(f'<div class="example"><b>🌰 例子：</b>{e(s["example"])}</div>')
    if s.get("table"):
        head, *rows = s["table"]
        out.append("<table><tr>" + "".join(f"<th>{e(c)}</th>" for c in head) + "</tr>"
                   + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows)
                   + "</table>")
    for q in s.get("quiz") or []:
        btns = "".join(f'<button data-ok="{1 if k == q["answer"] else 0}">{e(o)}</button>'
                       for k, o in enumerate(q["options"]))
        out.append(f'<div class="quiz"><p>Q：{e(q["q"])}</p>{btns}<div class="why">💡 {e(q.get("why"))}</div></div>')
    if kind != "cover":
        links = "、".join(f'<a href="{REPO}{e(p)}" target="_blank">{e(p)}</a>' for p in s.get("sources", []))
        out.append(f'<div class="src">📚 Wiki 來源：{links}</div>')
    if s.get("note"):
        out.append(f'<div class="note">🎤 講者備註：{e(s["note"])}</div>')
    out.append("</section>")
    return "\n".join(out)


def render_html(topic, slides):
    body = "\n".join(render_slide(s) for s in slides)
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(topic)}｜教學簡報</title>
<style>{CSS}</style>
</head>
<body>
<div class="deck">
{body}
</div>
<div class="bar"></div>
<div class="nav">← → 換頁　N 講者備註　<span id="num"></span>
<button onclick="show(cur-1)">‹</button><button onclick="show(cur+1)">›</button></div>
<script>{JS}</script>
</body>
</html>
"""
