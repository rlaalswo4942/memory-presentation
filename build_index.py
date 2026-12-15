import hashlib, json, sys, os
os.chdir(sys.argv[1])
notes = json.load(open("notes.json", encoding="utf8"))
n = len(notes)
ver = hashlib.sha1(open("Memory_Final_Presentation.pptx", "rb").read()).hexdigest()[:8]  # 새로 올리면 옛 캐시를 안 쓰게
html = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MEMORY 잃어버린 조각 · 최종 발표</title>
<style>
  html, body { margin: 0; height: 100%; background: #1d201e; color: #f7f5ef;
    font-family: "Malgun Gothic", "Apple SD Gothic Neo", sans-serif; overflow: hidden; }
  #wrap { display: flex; flex-direction: column; height: 100%; }
  #stage { flex: 1; display: flex; align-items: center; justify-content: center; min-height: 0; cursor: pointer; }
  #slide { max-width: 100%; max-height: 100%; aspect-ratio: 16 / 9; object-fit: contain; display: block; }
  #bar { display: flex; gap: 12px; align-items: center; padding: 8px 16px; background: #282d2a; font-size: 14px; }
  #bar button, #bar a { background: #416451; color: #f7f5ef; border: 0; border-radius: 6px; padding: 6px 12px;
    font: inherit; cursor: pointer; text-decoration: none; }
  #bar button:focus-visible, #bar a:focus-visible { outline: 2px solid #e7ede4; outline-offset: 2px; }
  #count { min-width: 56px; text-align: center; }
  #hint { margin-left: auto; color: #b9c1b8; }
  #notes { display: none; max-height: 32vh; overflow: auto; padding: 12px 20px; background: #f7f5ef; color: #282d2a;
    font-size: 17px; line-height: 1.6; white-space: pre-wrap; }
  body.show-notes #notes { display: block; }
  :fullscreen #bar { display: none; }
</style>
</head>
<body>
<div id="wrap">
  <div id="stage" aria-live="polite"><img id="slide" alt=""></div>
  <div id="notes"></div>
  <div id="bar">
    <button id="prev" aria-label="이전 장">◀</button>
    <span id="count"></span>
    <button id="next" aria-label="다음 장">▶</button>
    <button id="toggleNotes">노트 (N)</button>
    <button id="full">전체 화면 (F)</button>
    <a href="Memory_Final_Presentation.pptx?v=__VER__" download>PPT 내려받기</a>
    <span id="hint">← → · 스페이스 · 클릭으로 넘기기</span>
  </div>
</div>
<script>
const NOTES = __NOTES__;
const N = NOTES.length;
const img = document.getElementById("slide");
let i = 0;
for (let k = 1; k <= N; k++) new Image().src = "slides/" + k + ".jpg?v=__VER__";  // 미리 받아 두기
function show(k) {
  i = Math.max(0, Math.min(N - 1, k));
  img.src = "slides/" + (i + 1) + ".jpg?v=__VER__";
  img.alt = (i + 1) + "번째 장";
  document.getElementById("count").textContent = (i + 1) + " / " + N;
  document.getElementById("notes").textContent = NOTES[i] || "(노트 없음)";
  history.replaceState(null, "", "#" + (i + 1));
}
function full() {
  if (document.fullscreenElement) document.exitFullscreen();
  else document.documentElement.requestFullscreen();
}
document.getElementById("prev").onclick = () => show(i - 1);
document.getElementById("next").onclick = () => show(i + 1);
document.getElementById("full").onclick = full;
document.getElementById("toggleNotes").onclick = () => document.body.classList.toggle("show-notes");
document.getElementById("stage").onclick = e => show(e.clientX < innerWidth / 3 ? i - 1 : i + 1);
addEventListener("keydown", e => {
  if (e.target.tagName === "BUTTON" && (e.key === " " || e.key === "Enter")) return;
  const k = e.key;
  if (["ArrowRight", "ArrowDown", "PageDown", " ", "Enter"].includes(k)) { e.preventDefault(); show(i + 1); }
  else if (["ArrowLeft", "ArrowUp", "PageUp", "Backspace"].includes(k)) { e.preventDefault(); show(i - 1); }
  else if (k === "Home") show(0);
  else if (k === "End") show(N - 1);
  else if (k === "f" || k === "F") full();
  else if (k === "n" || k === "N") document.body.classList.toggle("show-notes");
});
let x0 = null;
addEventListener("touchstart", e => x0 = e.touches[0].clientX, { passive: true });
addEventListener("touchend", e => {
  if (x0 === null) return;
  const dx = e.changedTouches[0].clientX - x0;
  if (Math.abs(dx) > 40) show(dx < 0 ? i + 1 : i - 1);
  x0 = null;
});
show((parseInt(location.hash.slice(1), 10) || 1) - 1);
</script>
</body>
</html>
"""
open("index.html", "w", encoding="utf8").write(html.replace("__VER__", ver).replace("__NOTES__", json.dumps(notes, ensure_ascii=False)))
print("index.html", n, "slides")
