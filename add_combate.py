with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

regra_combate = '''6. Combate ("inimigo"): Sempre que o jogador entrar em batalha ou enfrentar um oponente hostil, preencha "inimigo": {"nome": "Nome do Inimigo", "hp": 80, "hp_max": 80}. Atualize o HP do inimigo conforme os ataques e o d20 do jogador, e desconte o HP/MP do jogador quando ele sofrer dano ou usar magia. Quando o inimigo for derrotado (hp <= 0) ou a luta acabar, defina "inimigo": null.
7. Atualize "status" (hp, mp, ouro, inventario) e também os campos ocultos "roupas" e "fama_oculta".'''

code = code.replace('6. Atualize "status" (hp, mp, ouro, inventario) e também os campos ocultos "roupas" e "fama_oculta".', regra_combate)

code = code.replace(
    '"loja": [{"item": "Nome do item", "preco": 10, "desc": "Efeito ou detalhe curto"}],',
    '"loja": [{"item": "Nome do item", "preco": 10, "desc": "Efeito ou detalhe curto"}],\n  "inimigo": null,'
)

code = code.replace(
    '"loja": res.get("loja", []),',
    '"loja": res.get("loja", []), "inimigo": res.get("inimigo", None),'
)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Barra visual do inimigo no HUD
enemy_hud = """<div id="enemyHud" style="display:none; background:#2a1215; border:1px solid #ef4444; border-radius:8px; padding:6px 10px; margin-top:6px;">
  <div style="display:flex; justify-content:space-between; color:#fca5a5; font-weight:bold; font-size:0.85rem;">
    <span>👹 <span id="enemyName">Inimigo</span></span>
    <span id="enemyHpTxt">100/100</span>
  </div>
  <div style="background:#450a0a; height:7px; border-radius:4px; overflow:hidden; margin-top:3px;">
    <div id="enemyHpBar" style="background:#dc2626; width:100%; height:100%; transition:0.3s;"></div>
  </div>
</div>"""

if 'id="enemyHud"' not in html:
    html = html.replace('<div id="invBox"', enemy_hud + '\n  <div id="invBox"')

# Botoes rapidos de combate acima do input
combat_btns = """<div id="combatBar" style="display:none; gap:6px; overflow-x:auto; padding-bottom:4px;">
  <button class="tool-btn" style="border-color:#ef4444; color:#fca5a5;" onclick="acaoCombate('Ataco o inimigo com minha arma!')">⚔️ Atacar</button>
  <button class="tool-btn" style="border-color:#3b82f6; color:#93c5fd;" onclick="acaoCombate('Lanço uma magia ofensiva contra o inimigo!')">✨ Magia</button>
  <button class="tool-btn" style="border-color:#10b981; color:#6ee7b7;" onclick="acaoCombate('Assumo postura defensiva e preparo um contra-ataque!')">🛡️ Defender</button>
  <button class="tool-btn" style="border-color:#f59e0b; color:#fcd34d;" onclick="acaoCombate('Uso uma poção ou item da minha mochila!')">🧪 Usar Item</button>
  <button class="tool-btn" style="border-color:#94a3b8; color:#cbd5e1;" onclick="acaoCombate('Tento recuar e fugir do combate!')">🏃 Fugir</button>
</div>"""

if 'id="combatBar"' not in html:
    html = html.replace('<div id="controls">', '<div id="controls">\n    ' + combat_btns)

# Atualiza JS para mostrar/esconder barra do inimigo e botoes de luta
js_combate = """
function acaoCombate(texto) {
  setModo('FAZER');
  document.getElementById('usarDado').checked = true;
  document.getElementById('acaoInput').value = texto;
  enviarAcao();
}

function atualizarInimigo(inimigo) {
  const eHud = document.getElementById('enemyHud');
  const cBar = document.getElementById('combatBar');
  if (inimigo && inimigo.hp > 0) {
    eHud.style.display = 'block';
    cBar.style.display = 'flex';
    document.getElementById('enemyName').innerText = inimigo.nome || 'Inimigo';
    const hp = inimigo.hp, max = inimigo.hp_max || hp;
    document.getElementById('enemyHpTxt').innerText = `${hp}/${max}`;
    document.getElementById('enemyHpBar').style.width = Math.max(0, Math.min(100, (hp/max)*100)) + '%';
  } else {
    eHud.style.display = 'none';
    cBar.style.display = 'none';
  }
}
"""

if "function atualizarInimigo" not in html:
    html = html.replace("function renderizarTurno(turno) {", js_combate + "\nfunction renderizarTurno(turno) {\n  atualizarInimigo(turno.inimigo);")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Sistema de combate adicionado com sucesso!")
