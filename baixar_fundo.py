import urllib.parse, requests

prompt = urllib.parse.quote("epic medieval fantasy castle at night, glowing lanterns, mystical purple and golden magic particles, tavern street, anime RPG key art background, no text")
url = "https://image." + "pollinations" + "." + "ai/prompt/" + prompt + "?width=720&height=1280&nologo=true&seed=777"

print("Baixando imagem medieval para o fundo...")
r = requests.get(url, timeout=60)
if r.status_code == 200 and len(r.content) > 5000:
    with open("static/bg_rpg.jpg", "wb") as f:
        f.write(r.content)
    print("Imagem salva em static/bg_rpg.jpg com sucesso!")
else:
    print("Aviso: nao baixou a imagem agora, tente rodar baixar_fundo.py de novo em 45s.")

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Atualiza o fundo para usar a imagem local /static/bg_rpg.jpg + camada escura suave
import re
html = re.sub(
    r'background-image:.*?;',
    "background-image: linear-gradient(180deg, rgba(10, 8, 18, 0.62) 0%, rgba(12, 9, 24, 0.82) 100%), url('/static/bg_rpg.jpg');",
    html,
    flags=re.DOTALL
)

# Adiciona efeito de particulas magicas / brasas flutuando no fundo da tela
particulas_html = """<canvas id="rpgParticles" style="position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:0;"></canvas>"""
if 'id="rpgParticles"' not in html:
    html = html.replace('<body>', '<body>\n' + particulas_html)

particulas_js = """
    const cvs = document.getElementById('rpgParticles');
    if (cvs) {
      const ctx = cvs.getContext('2d');
      let w = cvs.width = window.innerWidth, h = cvs.height = window.innerHeight;
      window.addEventListener('resize', () => { w = cvs.width = window.innerWidth; h = cvs.height = window.innerHeight; });
      const pts = Array.from({length: 35}, () => ({
        x: Math.random() * w, y: Math.random() * h,
        r: Math.random() * 2.2 + 0.8,
        dy: -(Math.random() * 0.6 + 0.2),
        dx: (Math.random() - 0.5) * 0.4,
        cor: Math.random() > 0.4 ? 'rgba(251, 191, 36, 0.65)' : 'rgba(167, 139, 250, 0.65)'
      }));
      function animarParticulas() {
        ctx.clearRect(0, 0, w, h);
        pts.forEach(p => {
          p.x += p.dx; p.y += p.dy;
          if (p.y < 0) { p.y = h; p.x = Math.random() * w; }
          ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
          ctx.fillStyle = p.cor; ctx.shadowBlur = 8; ctx.shadowColor = p.cor; ctx.fill();
        });
        requestAnimationFrame(animarParticulas);
      }
      animarParticulas();
    }
"""

if "animarParticulas" not in html:
    html = html.replace("</script>", particulas_js + "\n  </script>")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Efeitos de particulas e fundo medieval aplicados!")
