with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

head_part = html.split("<div id=\"sugestoes\">")[0]
tail_part = "<div id=\"sugestoes\">" + html.split("<div id=\"sugestoes\">")[1]

# Garante que head_part termina logo apos o fechamento do #hud (ou </header> se nao houver #hud)
if 'id="invBox"' in head_part:
    idx = head_part.find('id="invBox"')
    close_inv = head_part.find('</div>', idx)
    close_hud = head_part.find('</div>', close_inv + 6)
    head_part = head_part[:close_hud + 6]
else:
    idx = head_part.find('</header>')
    head_part = head_part[:idx + 9]

meio_html = '''
  <div id="setup" style="position:relative; z-index:1;">
    <div id="salvosBox" style="display:none; margin-bottom: 18px;">
      <h3 style="color:#fbbf24; margin: 0 0 10px 0; text-shadow: 0 2px 6px rgba(0,0,0,0.9); display:flex; align-items:center; gap:8px;">📜 Crônicas Salvas</h3>
      <div id="listaSalvos"></div>
      <div style="display:flex; align-items:center; gap:10px; margin: 18px 0 8px 0;">
        <div style="flex:1; height:1px; background:linear-gradient(90deg, transparent, #b45309);"></div>
        <span style="color:#fbbf24; font-size:0.9rem;">✦ ⚔️ ✦</span>
        <div style="flex:1; height:1px; background:linear-gradient(90deg, #b45309, transparent);"></div>
      </div>
    </div>

    <h2 style="margin-top:0;">Escolha uma aventura ou crie a sua</h2>
    <button class="preset" onclick="escolherPreset('Fantasia medieval: Você acabou de roubar a chave mestra do castelo e entrou numa taverna cheia de espiões.')">🏰 Fantasia: A Chave Roubada</button>
    <button class="preset" onclick="escolherPreset('Ficção científica: A inteligência artificial da estação espacial trancou os setores e algo está arranhando as tubulações.')">🚀 Sci-Fi: Estação Silenciosa</button>
    <button class="preset" onclick="escolherPreset('Isekai cômico: Você reencarnou como um padeiro num mundo de lordes demônios e decidiu abrir a melhor padaria do reino.')">🥐 Isekai: Padaria Lendária</button>
    <input id="nomeInput" type="text" placeholder="Nome do seu personagem (ex: Kael)" />
    <input id="aparenciaInput" type="text" placeholder="Gênero e aparência (ex: Homem jovem, cabelo preto curto, barba rala...)" />
    <input id="roupasInput" type="text" placeholder="Roupas e aparência (ex: Capa escura gasta, trajes nobres...)" />
    <input id="personalidadeInput" type="text" placeholder="Personalidade (ex: Sarcástico, corajoso, ganancioso)" />
    <textarea id="mundoInput" rows="3" placeholder="Ou descreva seu próprio mundo em uma frase..."></textarea>
    <button class="primary" onclick="iniciarJogo()">Começar Aventura</button>
  </div>

  <div id="chat" style="position:relative; z-index:1;"></div>
'''

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(head_part + "\n" + meio_html + "\n  " + tail_part)

print("Estrutura da tela inicial reconstruida com sucesso!")
