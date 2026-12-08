with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

estilo_rpg = """
    body {
      margin: 0;
      color: #f3e8ff;
      display: flex;
      flex-direction: column;
      height: 100vh;
      background-color: #0b0914;
      background-image:
        radial-gradient(circle at 50% 15%, rgba(124, 58, 237, 0.25), transparent 60%),
        radial-gradient(circle at 85% 80%, rgba(217, 119, 6, 0.15), transparent 50%),
        linear-gradient(180deg, rgba(11, 9, 20, 0.82) 0%, rgba(15, 12, 29, 0.94) 100%),
        url('https://pollinations.ai');
      background-size: cover;
      background-position: center;
      background-attachment: fixed;
    }
    header {
      padding: 12px 16px;
      background: rgba(18, 14, 32, 0.9);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid rgba(245, 158, 11, 0.35);
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 4px 15px rgba(0,0,0,0.5);
    }
    header h1 {
      margin: 0;
      font-size: 1.15rem;
      color: #fbbf24;
      text-shadow: 0 0 10px rgba(251, 191, 36, 0.4);
      letter-spacing: 0.5px;
    }
    #setup {
      padding: 20px 16px;
      max-width: 600px;
      margin: auto;
      overflow-y: auto;
      width: 100%;
    }
    #setup h2, #setup h3 {
      color: #fde68a;
      text-shadow: 0 2px 8px rgba(0,0,0,0.8);
    }
    .preset {
      background: rgba(24, 20, 42, 0.85);
      backdrop-filter: blur(6px);
      border: 1px solid rgba(167, 139, 250, 0.35);
      color: #f3e8ff;
      padding: 11px 12px;
      border-radius: 10px;
      width: 100%;
      text-align: left;
      margin-bottom: 8px;
      cursor: pointer;
      transition: 0.2s;
      box-shadow: 0 2px 8px rgba(0,0,0,0.4);
    }
    .preset:hover {
      border-color: #fbbf24;
      background: rgba(38, 30, 66, 0.95);
    }
    textarea, input {
      width: 100%;
      background: rgba(16, 13, 28, 0.88);
      backdrop-filter: blur(6px);
      border: 1px solid rgba(167, 139, 250, 0.35);
      color: #fff;
      padding: 12px;
      border-radius: 10px;
      font-size: 0.95rem;
      margin-bottom: 8px;
    }
    textarea:focus, input:focus {
      outline: none;
      border-color: #fbbf24;
      box-shadow: 0 0 10px rgba(251, 191, 36, 0.25);
    }
    button.primary {
      background: linear-gradient(135deg, #7c3aed 0%, #5b21b6 100%);
      color: #fef3c7;
      border: 1px solid rgba(251, 191, 36, 0.5);
      padding: 13px 16px;
      border-radius: 10px;
      font-weight: bold;
      cursor: pointer;
      width: 100%;
      font-size: 1rem;
      box-shadow: 0 4px 15px rgba(124, 58, 237, 0.45);
    }
"""

import re
html = re.sub(r'body \{.*?button\.primary \{.*?\}', estilo_rpg, html, flags=re.DOTALL)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Tema visual de RPG aplicado com sucesso!")
