import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Atualiza o HTML do salvosBox com divisor ornamental medieval
novo_salvos_box = '''<div id="salvosBox" style="display:none; margin-bottom: 18px;">
      <h3 style="color:#fbbf24; margin: 0 0 10px 0; text-shadow: 0 2px 6px rgba(0,0,0,0.9); display:flex; align-items:center; gap:8px;">📜 Crônicas Salvas</h3>
      <div id="listaSalvos"></div>
      <div style="display:flex; align-items:center; gap:10px; margin: 18px 0 8px 0;">
        <div style="flex:1; height:1px; background:linear-gradient(90deg, transparent, #b45309);"></div>
        <span style="color:#fbbf24; font-size:0.9rem;">✦ ⚔️ ✦</span>
        <div style="flex:1; height:1px; background:linear-gradient(90deg, #b45309, transparent);"></div>
      </div>
    </div>'''

html = re.sub(r'<div id="salvosBox".*?</div>\s*</div>', novo_salvos_box, html, flags=re.DOTALL)

# Adiciona classes CSS medievais para o cartao de historia salva e botao de apagar
css_salvos = """
    .chronicle-card {
      background-color: #26170e;
      background-image:
        radial-gradient(circle at 10px 10px, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at calc(100% - 10px) 10px, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at 10px calc(100% - 10px), #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at calc(100% - 10px) calc(100% - 10px), #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        repeating-linear-gradient(-2deg, rgba(15, 8, 4, 0.35) 0px, rgba(15, 8, 4, 0.35) 3px, transparent 3px, transparent 8px),
        linear-gradient(180deg, #3b2314 0%, #1f1109 100%);
      border: 1.5px solid #855834;
      border-top-color: #b45309;
      clip-path: polygon(10px 0%, calc(100% - 10px) 0%, 100% 10px, 100% calc(100% - 10px), calc(100% - 10px) 100%, 10px 100%, 0% calc(100% - 10px), 0% 10px);
      padding: 13px 18px;
      margin-bottom: 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      box-shadow: 0 5px 14px rgba(0, 0, 0, 0.8), inset 0 1px 4px rgba(251, 191, 36, 0.15);
      transition: 0.2s;
    }
    .chronicle-card:hover {
      border-color: #fbbf24;
      transform: translateY(-1px);
    }
    .wax-del-btn {
      background: radial-gradient(circle at 30% 30%, #991b1b, #450a0a);
      color: #fecaca;
      border: 1.5px solid #b45309;
      clip-path: polygon(6px 0%, calc(100% - 6px) 0%, 100% 6px, 100% calc(100% - 6px), calc(100% - 6px) 100%, 6px 100%, 0% calc(100% - 6px), 0% 6px);
      padding: 8px 11px;
      cursor: pointer;
      font-size: 0.95rem;
      box-shadow: 0 3px 8px rgba(0, 0, 0, 0.7), inset 0 1px 2px rgba(255, 255, 255, 0.2);
    }
"""

html = html.replace("</style>", css_salvos + "\n  </style>")

# Atualiza o HTML gerado para cada item da lista de historias salvas
old_item_js = r"div\.style\.cssText = .*?box\.appendChild\(div\);"
new_item_js = """div.className = 'chronicle-card';
            const resumo = x.mundo.length > 52 ? x.mundo.slice(0, 52) + '...' : x.mundo;
            div.innerHTML = `<div onclick="abrirHist('${x.id}')" style="cursor:pointer; flex:1;">
              <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                <span style="font-family:'Cinzel',serif; font-weight:700; color:#fbbf24; font-size:1.05rem; text-shadow:0 1px 3px #000;">⚔️ ${x.nome}</span>
                <span style="background:rgba(180,83,9,0.3); border:1px solid rgba(251,191,36,0.4); color:#fde68a; font-size:0.75rem; padding:1px 7px; border-radius:10px;">${x.qtd} capítulos</span>
              </div>
              <div style="font-size:0.95rem; color:#d6c7b2; font-style:italic; margin-top:4px;">"${resumo}"</div>
            </div>
            <button class="wax-del-btn" title="Queimar crônica" onclick="apagarHist('${x.id}')">🔥</button>`;
            box.appendChild(div);"""

html = re.sub(old_item_js, new_item_js, html, flags=re.DOTALL)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Secao de Historias Salvas personalizada no tema medieval!")
