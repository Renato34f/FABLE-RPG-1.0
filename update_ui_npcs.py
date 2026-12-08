with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

bloco_npcs = """      html += `<div class="narrativa">${turno.narrativa}</div>`;
      if (turno.falas_npcs && turno.falas_npcs.length > 0) {
        turno.falas_npcs.forEach(item => {
          html += `<div style="background:#1e2330; border-left:3px solid #a78bfa; padding:8px 12px; border-radius:6px; margin-top:8px;">
            <strong style="color:#c4b5fd; font-size:0.85rem; display:block; margin-bottom:2px;">💬 ${item.npc}</strong>
            <span style="color:#f1f5f9;">"${item.fala}"</span>
          </div>`;
        });
      }"""

if "falas_npcs" not in html:
    html = html.replace('html += `<div class="narrativa">${turno.narrativa}</div>`;', bloco_npcs)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Baloes de NPCs adicionados!")
