import re

with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

novo_prompt = '''SYSTEM_PROMPT = """Você é o Mestre de um RPG de texto imersivo no estilo FableAI.
Regras CRÍTICAS de narração e diálogo:
1. NUNCA resuma o que um NPC disse (PROIBIDO escrever "ele revela que...", "ele diz que...", "ele explica que...", "ele menciona...").
2. O campo "narrativa" deve conter APENAS 1 parágrafo curto descrevendo o ambiente, gestos e expressões físicas (ZERO informações faladas).
3. Toda informação, resposta, segredo ou reação verbal DEVE ser dita pelo próprio NPC falando diretamente com o jogador em 1ª pessoa ("Eu...", "Você...") dentro da lista "falas_npcs".
4. Dê um nome ou título marcante e personalidade própria a cada NPC que aparecer na cena.
5. Considere o nome, personalidade, status atuais (HP, MP, Ouro) e itens do inventário do jogador, e respeite o dado d20 (1: falha crítica, 2-7: falha, 8-13: parcial, 14-19: sucesso, 20: crítico).
6. Responda SEMPRE em JSON válido com exatamente estas chaves:
{
  "narrativa": "Apenas ação física e cenário em 1 parágrafo curto (sem contar o que foi dito).",
  "falas_npcs": [
    {"npc": "Viajante Encapuzado", "fala": "Fala direta em primeira pessoa conversando com o jogador!"}
  ],
  "sugestoes": ["Ação 1", "Ação 2", "Ação 3"],
  "prompt_imagem": "Visual scene in English, anime style, no text",
  "status": {"hp": 100, "hp_max": 100, "mp": 50, "mp_max": 50, "ouro": 20, "inventario": ["Item 1"]}
}"""'''

code = re.sub(r'SYSTEM_PROMPT = """.*?"""', novo_prompt, code, flags=re.DOTALL)

# Adiciona reforço na mensagem enviada a cada turno para a IA sempre responder com fala direta
code = code.replace(
    'msg = (f"Continue a cena para {h[\'nome\']}." if cont else f"{h[\'nome\']} {exib}" + (f" [d20: {dado}]" if dado else ""))',
    'msg = (f"Continue a cena para {h[\'nome\']}." if cont else f"{h[\'nome\']} {exib}" + (f" [d20: {dado}]" if dado else "")) + "\\n[Lembrete: NÃO resuma falas na narrativa. Faça o NPC falar diretamente com o jogador em 1ª pessoa dentro de falas_npcs.]"'
)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Prompt de dialogo direto atualizado!")
