import os, json, random, urllib.parse, requests
from flask import Flask, render_template, request, jsonify, send_from_directory
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

API_KEY = os.getenv("API_KEY", "")
API_URL = "https://api." + "groq" + "." + "com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """Você é o Mestre de um RPG de texto imersivo no estilo FableAI.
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
  "prompt_imagem": "Exact English visual description of the current scene in anime style: explicitly specify the gender, age, clothes, and physical action of EVERY NPC and the protagonist present in this exact moment, plus the exact setting/objects (e.g. 'an old male merchant with a beard behind a wooden market stall talking to a young male traveler, medieval street'). Never omit gender (male/female) of NPCs. No text.",
  "roupas": "Descrição atual das roupas do jogador",
  "fama_oculta": "Resumo curto de como o povo vê o jogador agora",
  "status": {"hp": 100, "hp_max": 100, "mp": 50, "mp_max": 50, "ouro": 20, "inventario": ["Item 1"]}
}"""

def default_status():
    return {"hp": 100, "hp_max": 100, "mp": 50, "mp_max": 50, "ouro": 20, "inventario": ["Mochila de viagem", "Cantil"]}

def chamar_ia(msgs):
    recentes = msgs[-10:] if len(msgs) > 10 else msgs
    r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"model": MODEL, "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + recentes, "temperature": 0.85, "response_format": {"type": "json_object"}}, timeout=60)
    r.raise_for_status()
    dados = json.loads(r.json()["choices"][0]["message"]["content"])
    if "falas_npcs" not in dados or not isinstance(dados["falas_npcs"], list):
        dados["falas_npcs"] = []
    return dados

def gerar_img(prompt):
    enc = urllib.parse.quote(f"anime style illustration, detailed background, {prompt}")
    base = "https://image." + "pollinations" + "." + "ai/prompt/"
    return f"{base}{enc}?width=768&height=432&nologo=true&seed={random.randint(1,999999)}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/iniciar", methods=["POST"])
def iniciar():
    d = request.json
    mundo = d.get("mundo", "Taverna misteriosa")
    nome = d.get("nome", "").strip() or "Aventureiro"
    pers = d.get("personalidade", "").strip() or "Corajoso"
    roupas = d.get("roupas", "").strip() or "Roupas simples de viajante"
    st = default_status()
    msg_user = {"role": "user", "content": f"Cenário: {mundo}. Personagem: {nome} | Personalidade: {pers} | Vestimenta inicial: {roupas}. Status iniciais: {json.dumps(st, ensure_ascii=False)}. Comece a aventura e defina itens iniciais condizentes com o cenário."}
    try:
        res = chamar_ia([msg_user])
    except Exception as e:
        return jsonify({"erro": f"Erro na IA: {str(e)}"}), 500
    novo_st = res.get("status", st)
    t = {
        "nome": nome, "jogador": None, "dado": None,
        "narrativa": res["narrativa"], "falas_npcs": res.get("falas_npcs", []),
        "sugestoes": res.get("sugestoes", []),
        "imagem": gerar_img(res.get("prompt_imagem", mundo)),
        "status": novo_st,
        "roupas": res.get("roupas", roupas),
        "fama_oculta": res.get("fama_oculta", "Desconhecido na região"),
        "msg_user": msg_user,
        "msg_assistant": {"role": "assistant", "content": json.dumps(res, ensure_ascii=False)}
    }
    return jsonify(t)

@app.route("/jogar", methods=["POST"])
def jogar():
    d = request.json
    h = d.get("historia", {})
    historico = list(h.get("historico", []))
    cont = d.get("continuar", False)
    dado = random.randint(1, 20) if (d.get("usar_dado") and not cont) else None
    st_atual = h.get("status", default_status())
    nome = h.get("nome", "Aventureiro")
    exib = "[Continuar]" if cont else f"({d.get('tipo','FAZER')}): {d.get('texto','')}"
    msg_txt = (f"Continue a cena para {nome}." if cont else f"{nome} {exib}" + (f" [d20: {dado}]" if dado else "")) + f"\n[Status: {json.dumps(st_atual, ensure_ascii=False)} | Vestimenta atual: {h.get('roupas', 'Comum')} | Fama na região: {h.get('fama_oculta', 'Desconhecido')}]"
    msg_user = {"role": "user", "content": msg_txt}
    historico.append(msg_user)
    try:
        res = chamar_ia(historico)
    except Exception as e:
        return jsonify({"erro": f"Erro na IA: {str(e)}"}), 500
    novo_st = res.get("status", st_atual)
    t = {
        "nome": nome, "jogador": exib, "dado": dado,
        "narrativa": res["narrativa"], "falas_npcs": res.get("falas_npcs", []),
        "sugestoes": res.get("sugestoes", []),
        "imagem": gerar_img(res.get("prompt_imagem", "")),
        "status": novo_st,
        "roupas": res.get("roupas", h.get("roupas", "Comum")),
        "fama_oculta": res.get("fama_oculta", h.get("fama_oculta", "Desconhecido")),
        "msg_user": msg_user,
        "msg_assistant": {"role": "assistant", "content": json.dumps(res, ensure_ascii=False)}
    }
    return jsonify(t)

@app.route("/manifest.json")
def manifest_rota():
    return send_from_directory("static", "manifest.json", mimetype="application/manifest+json")

@app.route("/sw.js")
def sw_rota():
    return send_from_directory("static", "sw.js", mimetype="application/javascript")

@app.route("/.well-known/assetlinks.json")
def assetlinks():
    return app.send_static_file("assetlinks.json")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
