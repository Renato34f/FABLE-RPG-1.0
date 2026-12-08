import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

fontes = '<link href="https://googleapis.com" rel="stylesheet">'
if "Cinzel" not in html:
    html = html.replace("<title>", fontes + "\n<title>")

novo_css = '''<style>
* { box-sizing: border-box; font-family: 'Crimson Text', Georgia, serif; }
h1, h2, h3, button, .mode-btn, .tool-btn, .dice-badge { font-family: 'Cinzel', serif; letter-spacing: 0.6px; }
body {
  margin: 0; color: #f3e8ff; display: flex; flex-direction: column; height: 100vh;
  background-color: #0b0914;
  background-image: linear-gradient(180deg, rgba(10, 8, 18, 0.62) 0%, rgba(12, 9, 24, 0.86) 100%), url('/static/bg_rpg.jpg');
  background-size: cover; background-position: center; background-attachment: fixed;
}
header {
  padding: 12px 16px; background: rgba(18, 14, 32, 0.92); backdrop-filter: blur(8px);
  border-bottom: 1px solid #b45309; display: flex; justify-content: space-between; align-items: center;
  position: relative; z-index: 2;
}
header h1 { margin: 0; font-size: 1.15rem; color: #fbbf24; text-shadow: 0 0 10px rgba(251, 191, 36, 0.45); }
#setup { padding: 16px; max-width: 600px; margin: auto; overflow-y: auto; width: 100%; position: relative; z-index: 2; }
h2, h3 { color: #fde68a; text-shadow: 0 2px 6px rgba(0,0,0,0.9); }
textarea, input[type="text"], input:not([type]) {
  width: 100%; background-color: #2b1a10;
  background-image:
    radial-gradient(circle at 12px 12px, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
    radial-gradient(circle at calc(100% - 12px) 12px, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
    radial-gradient(circle at 12px calc(100% - 12px), #78716c 2px, #1c1917 3.5px, transparent 4.5px),
    radial-gradient(circle at calc(100% - 12px) calc(100% - 12px), #78716c 2px, #1c1917 3.5px, transparent 4.5px),
    repeating-linear-gradient(-3deg, rgba(20, 11, 6, 0.35) 0px, rgba(20, 11, 6, 0.35) 2px, transparent 2px, transparent 7px),
    linear-gradient(180deg, #3b2314 0%, #24140b 50%, #1c0f08 100%);
  border: 2px solid #5c3a21; border-top-color: #855834;
  clip-path: polygon(10px 0%, calc(100% - 10px) 0%, 100% 10px, 100% calc(100% - 10px), calc(100% - 10px) 100%, 10px 100%, 0% calc(100% - 10px), 0% 10px);
  box-shadow: inset 0 2px 6px rgba(255, 200, 140, 0.12), 0 5px 12px rgba(0, 0, 0, 0.75);
  color: #fef3c7; padding: 13px 20px; font-size: 1.08rem; margin-bottom: 10px;
}
textarea::placeholder, input::placeholder { color: #b89f82; font-style: italic; }
textarea:focus, input:focus { outline: none; border-color: #fbbf24; }
.preset, .save-item {
  background-color: #26170e;
  background-image:
    radial-gradient(circle at 10px 50%, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
    radial-gradient(circle at calc(100% - 10px) 50%, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
    repeating-linear-gradient(2deg, rgba(15, 8, 4, 0.3) 0px, rgba(15, 8, 4, 0.3) 3px, transparent 3px, transparent 9px),
    linear-gradient(180deg, #362013 0%, #1f1109 100%);
  border: 1.5px solid #855834; border-top-color: #b45309; color: #fde68a;
  clip-path: polygon(12px 0%, calc(100% - 12px) 0%, 100% 50%, calc(100% - 12px) 100%, 12px 100%, 0% 50%);
  padding: 12px 24px; width: 100%; text-align: left; margin-bottom: 8px; cursor: pointer;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.65);
}
.save-item {
  clip-path: polygon(10px 0%, calc(100% - 10px) 0%, 100% 10px, 100% calc(100% - 10px), calc(100% - 10px) 100%, 10px 100%, 0% calc(100% - 10px), 0% 10px);
  display: flex; justify-content: space-between; align-items: center; gap: 8px; padding: 12px 18px;
}
.del-btn {
  background: radial-gradient(circle at 30% 30%, #991b1b, #450a0a);
  color: #fecaca; border: 1.5px solid #b45309; padding: 8px 11px; border-radius: 8px; cursor: pointer;
}
button.primary {
  background: linear-gradient(180deg, #b45309 0%, #581c87 100%); border: 2px solid #fbbf24;
  clip-path: polygon(16px 0%, calc(100% - 16px) 0%, 100% 50%, calc(100% - 16px) 100%, 16px 100%, 0% 50%);
  padding: 13px 22px; color: #fef3c7; font-weight: 700; width: 100%; font-size: 1rem; cursor: pointer;
}
#chat { flex: 1; overflow-y: auto; padding: 16px; display: none; flex-direction: column; gap: 16px; position: relative; z-index: 2; }
.card { background: rgba(20, 17, 34, 0.92); border: 1px solid #855834; border-radius: 12px; padding: 14px; }
.player-msg { color: #38bdf8; font-weight: 600; margin-bottom: 6px; font-size: 1rem; }
.dice-badge { display: inline-block; background: #f59e0b; color: #000; font-weight: bold; padding: 2px 8px; border-radius: 12px; font-size: 0.8rem; margin-left: 6px; }
.scene-img { width: 100%; border-radius: 8px; margin-top: 10px; display: block; background: #0b0d12; min-height: 150px; object-fit: cover; }
.narrativa { font-size: 1.12rem; line-height: 1.65; white-space: pre-line; color: #f5efe6; }
#sugestoes { display: flex; gap: 6px; overflow-x: auto; padding: 6px 12px; background: rgba(15, 12, 26, 0.9); position: relative; z-index: 2; }
.sug-btn { background: #26170e; color: #fde68a; border: 1px solid #855834; border-radius: 16px; padding: 6px 12px; white-space: nowrap; font-size: 0.9rem; cursor: pointer; }
#controls { display: none; flex-direction: column; background: rgba(18, 14, 32, 0.95); border-top: 1px solid #b45309; padding: 10px; gap: 8px; position: relative; z-index: 2; }
.row { display: flex; gap: 6px; align-items: center; }
.mode-btn { padding: 8px 12px; border-radius: 10px 4px; border: 1px solid #855834; background: #26170e; color: #b89f82; font-weight: bold; cursor: pointer; }
.mode-btn.active { background: #7c3aed; color: #fef3c7; border-color: #fbbf24; }
.tool-btn { background: #26170e; color: #fde68a; border: 1px solid #855834; padding: 6px 10px; border-radius: 10px 4px; font-size: 0.8rem; cursor: pointer; }
.loading { text-align: center; color: #fbbf24; font-style: italic; padding: 10px; }
</style>'''

html = re.sub(r'<style>.*?</style>', novo_css, html, flags=re.DOTALL)

# Adiciona canvas de particulas sem mexer nos outros elementos
if 'id="rpgParticles"' not in html:
    html = html.replace('<body>', '<body>\n<canvas id="rpgParticles" style="position:fixed; inset:0; pointer-events:none; z-index:1;"></canvas>')

js_particulas = '''
const cvs = document.getElementById('rpgParticles');
if (cvs) {
  const ctx = cvs.getContext('2d');
  let w = cvs.width = innerWidth, h = cvs.height = innerHeight;
  const pts = Array.from({length: 28}, () => ({x: Math.random()*w, y: Math.random()*h, r: Math.random()*2+0.8, dy: -(Math.random()*0.5+0.2), cor: Math.random()>0.4 ? 'rgba(251,191,36,0.6)' : 'rgba(167,139,250,0.6)'}));
  (function loop() { ctx.clearRect(0,0,w,h); pts.forEach(p => { p.y += p.dy; if (p.y < 0) p.y = h; ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,Math.PI*2); ctx.fillStyle = p.cor; ctx.fill(); }); requestAnimationFrame(loop); })();
}
'''

if "rpgParticles" in html and "animarParticulas" not in html and "pts.forEach" not in html:
    html = html.replace("carregarEstado();", js_particulas + "\ncarregarEstado();")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Tema medieval aplicado com seguranca!")
