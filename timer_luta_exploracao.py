import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Atualiza desenharCena para aceitar o tempo (45s fora da luta, 50s na luta)
nova_func_desenhar = """    function desenharCena(uid, url, segundos = 45) {
      if (cooldownImg > 0) return;
      cooldownImg = segundos;
      const img = document.getElementById(uid);
      const sep = url.includes('?') ? '&' : '?';
      img.src = url + sep + 't=' + Date.now();
      document.getElementById('box_' + uid).style.display = 'block';
      document.getElementById('btn_' + uid).style.display = 'none';
    }"""

html = re.sub(r'function desenharCena\(.*?\n    \}', nova_func_desenhar, html, flags=re.DOTALL)

# Aplica 50s se emLuta for verdadeiro e 45s fora da luta
novo_bloco_img = '''if (turno.imagem) {
        const emLuta = turno.inimigo && turno.inimigo.hp > 0;
        const tempo = emLuta ? 50 : 45;
        const textoBtn = emLuta ? '🎨 Desenhar cena de combate' : '🎨 Desenhar esta cena';
        const uid = 'img_' + Math.random().toString(36).substr(2, 9);
        html += `<div style="margin-top:10px;">
          <button id="btn_${uid}" class="tool-btn draw-btn" onclick="desenharCena('${uid}', '${turno.imagem}', ${tempo})">${textoBtn}</button>
          <div id="box_${uid}" style="display:none;">
            <img id="${uid}" class="scene-img" alt="Cena anime" />
            <button class="tool-btn draw-btn" style="margin-top:6px;" onclick="desenharCena('${uid}', '${turno.imagem}', ${tempo})">🔄 Tentar imagem de novo</button>
          </div>
        </div>`;
      }'''

html = re.sub(r'if \(turno\.imagem\) \{.*?\n      \}', novo_bloco_img, html, flags=re.DOTALL)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Temporizadores configurados: 45s fora da luta e 50s em combate!")
