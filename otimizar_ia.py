with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

# Envia apenas os ultimos 10 turnos para a IA responder rapido e nao travar, e aumenta timeout para 60s
old_chamar = '''def chamar_ia(msgs):
    r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"model": MODEL, "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + msgs, "temperature": 0.85, "response_format": {"type": "json_object"}}, timeout=30)'''

new_chamar = '''def chamar_ia(msgs):
    recentes = msgs[-10:] if len(msgs) > 10 else msgs
    r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"model": MODEL, "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + recentes, "temperature": 0.85, "response_format": {"type": "json_object"}}, timeout=60)'''

code = code.replace(old_chamar, new_chamar)

# Adiciona tratamento de erro caso a API falhe, para nunca ficar preso no "escrevendo..."
code = code.replace(
    'res = chamar_ia(h["historico"])',
    'try:\n        res = chamar_ia(h["historico"])\n    except Exception as e:\n        if h["historico"] and h["historico"][-1]["role"] == "user": h["historico"].pop()\n        return jsonify({"erro": f"Erro na IA: {str(e)}"}), 500'
)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Otimizacao de velocidade concluida!")
