with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

css_madeira = """
    textarea, input[type="text"], input:not([type]) {
      width: 100%;
      /* Textura de veios de madeira antiga + pregos de ferro nos 4 cantos */
      background-color: #2b1a10;
      background-image:
        radial-gradient(circle at 12px 12px, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at calc(100% - 12px) 12px, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at 12px calc(100% - 12px), #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at calc(100% - 12px) calc(100% - 12px), #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        repeating-linear-gradient(
          -3deg,
          rgba(20, 11, 6, 0.35) 0px,
          rgba(20, 11, 6, 0.35) 2px,
          transparent 2px,
          transparent 7px,
          rgba(69, 39, 20, 0.3) 7px,
          rgba(69, 39, 20, 0.3) 11px
        ),
        linear-gradient(180deg, #3b2314 0%, #24140b 50%, #1c0f08 100%);
      border: 2px solid #5c3a21;
      border-top-color: #855834;
      border-bottom-color: #1a0d06;
      border-radius: 14px 6px 14px 6px;
      clip-path: polygon(10px 0%, calc(100% - 10px) 0%, 100% 10px, 100% calc(100% - 10px), calc(100% - 10px) 100%, 10px 100%, 0% calc(100% - 10px), 0% 10px);
      box-shadow:
        inset 0 2px 6px rgba(255, 200, 140, 0.12),
        inset 0 -4px 10px rgba(0, 0, 0, 0.85),
        0 5px 12px rgba(0, 0, 0, 0.75);
      color: #fef3c7;
      text-shadow: 0 1px 2px rgba(0, 0, 0, 0.9);
      padding: 14px 22px;
      font-family: 'Crimson Text', Georgia, serif;
      font-size: 1.1rem;
      margin-bottom: 10px;
      transition: all 0.25s ease;
    }
    textarea::placeholder, input::placeholder {
      color: #b89f82;
      font-style: italic;
    }
    textarea:focus, input:focus {
      outline: none;
      border-color: #d97706;
      box-shadow:
        inset 0 0 14px rgba(245, 158, 11, 0.28),
        inset 0 -4px 10px rgba(0, 0, 0, 0.85),
        0 0 14px rgba(217, 119, 6, 0.45);
    }
    .preset {
      background-color: #26170e;
      background-image:
        radial-gradient(circle at 10px 50%, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        radial-gradient(circle at calc(100% - 10px) 50%, #78716c 2px, #1c1917 3.5px, transparent 4.5px),
        repeating-linear-gradient(2deg, rgba(15, 8, 4, 0.3) 0px, rgba(15, 8, 4, 0.3) 3px, transparent 3px, transparent 9px),
        linear-gradient(180deg, #362013 0%, #1f1109 100%);
      border: 1.5px solid #6b4426;
      border-top-color: #8c5d38;
      color: #fde68a;
      text-shadow: 0 1px 2px rgba(0, 0, 0, 0.9);
      clip-path: polygon(12px 0%, calc(100% - 12px) 0%, 100% 50%, calc(100% - 12px) 100%, 12px 100%, 0% 50%);
      padding: 12px 24px;
      box-shadow: 0 4px 10px rgba(0, 0, 0, 0.65);
    }
"""

html = html.replace("</style>", css_madeira + "\n  </style>")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Tabuas de madeira antiga aplicadas com sucesso!")
