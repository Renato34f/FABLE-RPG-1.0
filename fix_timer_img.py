import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

timer_js = """
    let cooldownImg = 0;
    setInterval(() => {
      if (cooldownImg > 0) cooldownImg--;
      document.querySelectorAll('.draw-btn').forEach(btn => {
        if (cooldownImg > 0) {
          btn.disabled = true;
          btn.innerText = `⏳ Aguarde ${cooldownImg}s para desenhar...`;
          btn.style.opacity = '0.6';
        } else {
          btn.disabled = false;
          btn.innerText = '🎨 Desenhar esta cena';
          btn.style.opacity = '1';
        }
      });
    }, 1000);

    function desenharCena(uid, url) {
      if (cooldownImg > 0) return;
      cooldownImg = 46;
      const img = document.getElementById(uid);
      const sep = url.includes('?') ? '&' : '?';
      img.src = url + sep + 't=' + Date.now();
      document.getElementById('box_' + uid).style.display = 'block';
      document.getElementById('btn_' + uid).style.display = 'none';
    }
"""

if "function desenharCena" not in html:
    html = html.replace("function renderizarTurno(turno) {", timer_js + "\n    function renderizarTurno(turno) {")

novo_bloco_img = '''if (turno.imagem) {
        const uid = 'img_' + Math.random().toString(36).substr(2, 9);
        html += `<div style="margin-top:10px;">
          <button id="btn_${uid}" class="tool-btn draw-btn" onclick="desenharCena('${uid}', '${turno.imagem}')">🎨 Desenhar esta cena</button>
          <div id="box_${uid}" style="display:none;">
            <img id="${uid}" class="scene-img" alt="Cena anime" />
            <button class="tool-btn draw-btn" style="margin-top:6px;" onclick="desenharCena('${uid}', '${turno.imagem}')">🎨 Desenhar esta cena</button>
          </div>
        </div>`;
      }'''

html = re.sub(r'if \(turno\.imagem\) \{.*?\n      \}', novo_bloco_img, html, flags=re.DOTALL)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Temporizador de 45s adicionado aos botoes de imagem!")
