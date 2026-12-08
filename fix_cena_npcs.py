with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

nova_regra_img = '''"prompt_imagem": "Exact English visual description of the current scene in anime style: explicitly specify the gender, age, clothes, and physical action of EVERY NPC and the protagonist present in this exact moment, plus the exact setting/objects (e.g. 'an old male merchant with a beard behind a wooden market stall talking to a young male traveler, medieval street'). Never omit gender (male/female) of NPCs. No text."'''

import re
code = re.sub(r'"prompt_imagem": ".*?",', nova_regra_img + ',', code)

# Garante que gerar_img use o prompt detalhado da cena sem sobrescrever o foco quando houver NPCs
old_gerar = '''def gerar_img(prompt, aparencia=""):
    prefixo = f"{aparencia}, " if aparencia else ""
    enc = urllib.parse.quote(f"anime key visual illustration, {prefixo}{prompt}, high quality, consistent character design, cinematic lighting")
    base = "https://image." + "pollinations" + "." + "ai/prompt/"
    return f"{base}{enc}?width=768&height=432&nologo=true&model=flux&seed={random.randint(1,999999)}"'''

new_gerar = '''def gerar_img(prompt, aparencia=""):
    detalhe = f"{prompt} (protagonist appearance: {aparencia})" if aparencia else prompt
    enc = urllib.parse.quote(f"anime illustration, accurate scene depiction, {detalhe}, detailed environment, cinematic lighting, no text")
    base = "https://image." + "pollinations" + "." + "ai/prompt/"
    return f"{base}{enc}?width=768&height=432&nologo=true&model=flux&seed={random.randint(1,999999)}"'''

code = code.replace(old_gerar, new_gerar)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Regras de coerencia visual de NPCs e cenas atualizadas!")
