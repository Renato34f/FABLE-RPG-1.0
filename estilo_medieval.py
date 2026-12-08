import re

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

fontes_link = '''<link rel="preconnect" href="https://googleapis.com">
  <link rel="preconnect" href="https://gstatic.com" crossorigin>
  <link href="https://googleapis.com" rel="stylesheet">'''

if "Cinzel" not in html:
    html = html.replace("<title>", fontes_link + "\n  <title>")

css_medieval = """
    * {
      box-sizing: border-box;
      font-family: 'Crimson Text', Georgia, serif;
    }
    h1, h2, h3, button, .mode-btn, .tool-btn, .dice-badge {
      font-family: 'Cinzel', serif;
      letter-spacing: 0.6px;
    }
    .narrativa {
      font-size: 1.12rem;
      line-height: 1.65;
      color: #f5efe6;
    }
    textarea, input[type="text"], input:not([type]) {
      width: 100%;
      background: linear-gradient(180deg, rgba(28, 21, 16, 0.92) 0%, rgba(19, 14, 11, 0.96) 100%);
      border: 1.5px solid #b45309;
      box-shadow: inset 0 2px 8px rgba(0, 0, 0, 0.75), 0 0 6px rgba(217, 119, 6, 0.2);
      color: #fef3c7;
      padding: 12px 14px;
      border-radius: 6px;
      font-family: 'Crimson Text', Georgia, serif;
      font-size: 1.08rem;
      margin-bottom: 8px;
      transition: 0.25s;
    }
    textarea::placeholder, input::placeholder {
      color: #a89984;
      font-style: italic;
    }
    textarea:focus, input:focus {
      outline: none;
      border-color: #fbbf24;
      box-shadow: inset 0 2px 8px rgba(0, 0, 0, 0.8), 0 0 12px rgba(251, 191, 36, 0.45);
    }
    .preset {
      background: linear-gradient(90deg, rgba(34, 24, 18, 0.9) 0%, rgba(22, 16, 28, 0.9) 100%);
      border: 1px solid rgba(217, 119, 6, 0.55);
      border-left: 4px solid #d97706;
      color: #fde68a;
      font-family: 'Crimson Text', Georgia, serif;
      font-size: 1.05rem;
      padding: 11px 14px;
      border-radius: 6px;
    }
    button.primary {
      background: linear-gradient(180deg, #92400e 0%, #581c87 100%);
      color: #fef3c7;
      border: 1.5px solid #fbbf24;
      border-radius: 6px;
      text-transform: uppercase;
      font-weight: 700;
      letter-spacing: 1px;
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(254, 243, 199, 0.3);
    }
"""

html = html.replace("</style>", css_medieval + "\n  </style>")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Estilo medieval aplicado nas fontes e campos!")
