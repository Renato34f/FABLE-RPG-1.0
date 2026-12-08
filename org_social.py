import re

with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

# Atualiza o prompt para os NPCs reagirem a roupas, comportamento e fama oculta
novo_prompt = '''SYSTEM_PROMPT = """Você é o Mestre de um RPG de texto imersivo no estilo FableAI.
Regras CRÍTICAS:
1. Liberdade total para o jogador. O campo "narrativa" deve ter APENAS 1 parágrafo curto descrevendo o cenário e gestos (NUNCA resuma diálogos).
2. Toda fala de NPC deve ir em "falas_npcs" em 1ª pessoa.
3. Os NPCs devem reagir fortemente a:
   - Roupas e aparência atuais do jogador (ex: roupas rasgadas geram desprezo ou desconfiança de guardas; trajes nobres geram respeito ou atraem ladrões; armas à mostra intimidam).
   - Comportamento e personalidade do jogador (educado, arrogante, agressivo, furtivo).
   - Fama/reputação oculta construída pelas ações anteriores na história.
4. Respeite o dado d20 (1: falha crítica, 2-7: falha, 8-13: parcial, 14-19: sucesso, 20: crítico).
5. Atualize "status" (hp, mp, ouro, inventario) e também os campos ocultos "roupas" e "fama_oculta" caso o jogador troque de roupa ou ganhe fama/infâmia.
6. Responda SEMPRE em JSON válido:
{
  "narrativa": "Apenas ação física e ambiente...",
  "falas_npcs": [{"npc": "Nome", "fala": "Fala direta em 1ª pessoa"}],
  "sugestoes": ["Ação 1", "Ação 2", "Ação 3"],
  "prompt_imagem": "Anime style scene in English, no text",
  "roupas": "Descrição atual das roupas do jogador",
  "fama_oculta": "Resumo curto de como o povo vê o jogador agora",
  "status": {"hp": 100, "hp_max": 100, "mp": 50, "mp_max": 50, "ouro": 20, "inventario": ["Item 1"]}
}"""'''

code = re.sub(r'SYSTEM_PROMPT = """.*?"""', novo_prompt, code, flags=re.DOTALL)

# Remove reputacao do default_status
code = code.replace('"reputacao": 0, ', '')

# Salva roupas e fama_oculta na historia ao iniciar
code = code.replace(
    'pers = d.get("personalidade", "").strip() or "Corajoso"',
    'pers = d.get("personalidade", "").strip() or "Corajoso"\n    roupas = d.get("roupas", "").strip() or "Roupas simples de viajante"'
)
code = code.replace(
    'h = {"id": hid, "mundo": mundo, "nome": nome, "personalidade": pers, "status": st, "historico": [], "turnos": []}',
    'h = {"id": hid, "mundo": mundo, "nome": nome, "personalidade": pers, "roupas": roupas, "fama_oculta": "Desconhecido na região", "status": st, "historico": [], "turnos": []}'
)
code = code.replace(
    'f"Cenário: {mundo}. Personagem: {nome} ({pers}).',
    'f"Cenário: {mundo}. Personagem: {nome} | Personalidade: {pers} | Vestimenta inicial: {roupas}.'
)

# Injeta roupas e fama_oculta em cada turno e atualiza se mudarem
code = code.replace(
    'f"\\n[Status atuais: {json.dumps(st_atual, ensure_ascii=False)}]"',
    'f"\\n[Status: {json.dumps(st_atual, ensure_ascii=False)} | Vestimenta atual: {h.get(\'roupas\', \'Comum\')} | Fama na região: {h.get(\'fama_oculta\', \'Desconhecido\')}]"'
)
code = code.replace(
    'h["status"] = novo_st',
    'h["status"] = novo_st\n    if res.get("roupas"): h["roupas"] = res["roupas"]\n    if res.get("fama_oculta"): h["fama_oculta"] = res["fama_oculta"]'
)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Remove o badge visual de reputacao do HUD
html = re.sub(r'<div id="repBadge".*?</div>', '', html, flags=re.DOTALL)

# Adiciona campo de Roupas/Aparencia na criacao do personagem
if 'id="roupasInput"' not in html:
    html = html.replace(
        '<input id="personalidadeInput"',
        '<input id="roupasInput" type="text" placeholder="Roupas e aparência (ex: Capa escura gasta, trajes nobres...)" style="margin-bottom:8px" />\n    <input id="personalidadeInput"'
    )

html = html.replace(
    "personalidade: document.getElementById('personalidadeInput').value",
    "personalidade: document.getElementById('personalidadeInput').value, roupas: document.getElementById('roupasInput').value"
)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Sistema organico de roupas, comportamento e reputacao oculta ativado!")
