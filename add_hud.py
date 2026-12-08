with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

hud_html = """<div id="hud" style="display:none; background:#13161f; border-bottom:1px solid #262b38; padding:8px 14px; font-size:0.85rem;">
  <div style="display:flex; gap:10px; align-items:center; justify-content:space-between; margin-bottom:6px;">
    <div style="flex:1;">
      <div style="display:flex; justify-content:space-between; color:#f87171; font-weight:bold;"><span>❤️ Vida</span><span id="hpTxt">100/100</span></div>
      <div style="background:#262b38; height:7px; border-radius:4px; overflow:hidden; margin-top:2px;"><div id="hpBar" style="background:#ef4444; width:100%; height:100%; transition:0.3s;"></div></div>
    </div>
    <div style="flex:1;">
      <div style="display:flex; justify-content:space-between; color:#60a5fa; font-weight:bold;"><span>💧 Magia</span><span id="mpTxt">50/50</span></div>
      <div style="background:#262b38; height:7px; border-radius:4px; overflow:hidden; margin-top:2px;"><div id="mpBar" style="background:#3b82f6; width:100%; height:100%; transition:0.3s;"></div></div>
    </div>
    <div style="background:#1e2330; border:1px solid #333a4f; padding:4px 8px; border-radius:6px; color:#fbbf24; font-weight:bold;">🪙 <span id="ouroTxt">20</span></div>
    <button onclick="toggleInv()" style="background:#7c3aed; color:#fff; border:none; padding:5px 9px; border-radius:6px; font-weight:bold; cursor:pointer;">🎒 Itens (<span id="invCount">0</span>)</button>
  </div>
  <div id="invBox" style="display:none; background:#171a23; border:1px solid #2e3446; border-radius:8px; padding:8px; margin-top:4px; color:#e2e8f0;"></div>
</div>"""

if 'id="hud"' not in html:
    html = html.replace('</header>', '</header>\n' + hud_html)

hud_js = """
function toggleInv() {
  const b = document.getElementById('invBox');
  b.style.display = b.style.display === 'none' ? 'block' : 'none';
}

function atualizarHUD(st) {
  if (!st) return;
  document.getElementById('hud').style.display = 'block';
  const hp = st.hp ?? 100, hpMax = st.hp_max || 100;
  const mp = st.mp ?? 50, mpMax = st.mp_max || 50;
  document.getElementById('hpTxt').innerText = `${hp}/${hpMax}`;
  document.getElementById('hpBar').style.width = Math.max(0, Math.min(100, (hp/hpMax)*100)) + '%';
  document.getElementById('mpTxt').innerText = `${mp}/${mpMax}`;
  document.getElementById('mpBar').style.width = Math.max(0, Math.min(100, (mp/mpMax)*100)) + '%';
  document.getElementById('ouroTxt').innerText = st.ouro ?? 0;
  const itens = st.inventario || [];
  document.getElementById('invCount').innerText = itens.length;
  document.getElementById('invBox').innerHTML = itens.length > 0
    ? '<strong>🎒 Inventário:</strong> ' + itens.map(i => `<span style="display:inline-block;background:#222736;border:1px solid #333a4f;padding:2px 8px;border-radius:12px;margin:2px;">${i}</span>`).join('')
    : '<span style="color:#94a3b8;">Mochila vazia</span>';
}
"""

if "function atualizarHUD" not in html:
    html = html.replace("function renderizarTurno(turno) {", hud_js + "\nfunction renderizarTurno(turno) {\n  if (turno.status) atualizarHUD(turno.status);")

html = html.replace("d.atual.turnos.forEach(renderizarTurno);", "d.atual.turnos.forEach(renderizarTurno); if (d.atual.status) atualizarHUD(d.atual.status);")
html = html.replace("data.turnos.forEach(renderizarTurno);", "data.turnos.forEach(renderizarTurno); if (data.status) atualizarHUD(data.status);")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("HUD de Vida, Magia, Ouro e Inventario adicionado!")
