with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

# Garante que /tentar_novamente tambem envia falas_npcs
code = code.replace(
    '"narrativa": res["narrativa"], "sugestoes": res.get("sugestoes",[])',
    '"narrativa": res["narrativa"], "falas_npcs": res.get("falas_npcs", []), "sugestoes": res.get("sugestoes",[])'
)

# Garante reforco de fala tambem no /tentar_novamente
code = code.replace(
    'res = chamar_ia(h["historico"])',
    'res = chamar_ia(h["historico"])'
)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Substitui a funcao renderizarTurno para sempre exibir falas_npcs e colocar botao de imagem sob demanda
import re

novo_render = '''function renderizarTurno(turno) {
      if (turno.status) atualizarHUD(turno.status);
      const chat = document.getElementById('chat');
      const card = document.createElement('div');
      card.className = 'card';

      let html = '';
      if (turno.jogador) {
        const autor = turno.nome || nomePersonagem;
        html += `<div class="player-msg">${autor} ${turno.jogador}`;
        if (turno.dado) html += `<span class="dice-badge">🎲 d20: ${turno.dado}</span>`;
        html += `</div>`;
      }
      html += `<div class="narrativa">${turno.narrativa}</div>`;
      if (turno.falas_npcs && turno.falas_npcs.length > 0) {
        turno.falas_npcs.forEach(item => {
          html += `<div style="background:#1e2330; border-left:3px solid #a78bfa; padding:10px 12px; border-radius:6px; margin-top:10px;">
            <strong style="color:#c4b5fd; font-size:0.85rem; display:block; margin-bottom:3px;">💬 ${item.npc}</strong>
            <span style="color:#f8fafc; font-size:0.95rem;">"${item.fala}"</span>
          </div>`;
        });
      }
      if (turno.imagem) {
        const imgId = 'img_' + Math.random().toString(36).substr(2, 9);
        html += `<div style="margin-top:10px;">
          <button class="tool-btn" onclick="document.getElementById('${imgId}').src='${turno.imagem}'; document.getElementById('${imgId}').style.display='block'; this.style.display='none';">🎨 Ver ilustração da cena</button>
          <img id="${imgId}" class="scene-img" style="display:none;" alt="Cena anime" />
        </div>`;
      }
      card.innerHTML = html;
      chat.appendChild(card);
      chat.scrollTop = chat.scrollHeight;

      const sugDiv = document.getElementById('sugestoes');
      sugDiv.innerHTML = '';
      (turno.sugestoes || []).forEach(s => {
        const btn = document.createElement('button');
        btn.className = 'sug-btn';
        btn.innerText = s;
        btn.onclick = () => {
          document.getElementById('acaoInput').value = s;
          enviarAcao();
        };
        sugDiv.appendChild(btn);
      });
    }'''

html = re.sub(r'function renderizarTurno\(turno\) \{.*?\n    \}', novo_render, html, flags=re.DOTALL)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Correcao aplicada com sucesso!")
