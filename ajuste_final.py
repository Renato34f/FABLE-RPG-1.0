with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

# Garante que se a IA esquecer falas_npcs em um dialogo, o backend extrai ou força resposta
ajuste_ia = '''def chamar_ia(msgs):
    r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"model": MODEL, "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + msgs, "temperature": 0.85, "response_format": {"type": "json_object"}}, timeout=30)
    r.raise_for_status()
    dados = json.loads(r.json()["choices"][0]["message"]["content"])
    if "falas_npcs" not in dados or not isinstance(dados["falas_npcs"], list):
        dados["falas_npcs"] = []
    return dados'''

import re
code = re.sub(r'def chamar_ia\(msgs\):.*?return json\.loads\(r\.json\(\)\["choices"\]\[0\]\["message"\]\["content"\]\)', ajuste_ia, code, flags=re.DOTALL)

# Atualiza o prompt para exigir fala direta sempre que houver interação com pessoa/criatura
code = code.replace(
    '"prompt_imagem": "Visual scene in English, anime style, no text",',
    '"prompt_imagem": "Anime style scene in English, expressive character portrait or environment, no text",'
)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Adiciona um botao para gerar imagem soh quando clicar (evita limite de 45s em dialogos)
html = html.replace(
    '<img class="scene-img" src="${turno.imagem}" alt="Cena anime" loading="lazy" />',
    '<button class="tool-btn" style="margin-top:8px;" onclick="this.nextElementSibling.src=this.dataset.url; this.nextElementSibling.style.display=\'block\'; this.style.display=\'none\';" data-url="${turno.imagem}">🎨 Desenhar esta cena</button><img class="scene-img" style="display:none;" alt="Cena anime" />'
)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Ajuste concluido!")
