with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

formato_custom = """
    textarea, input[type="text"], input:not([type]) {
      width: 100%;
      background: linear-gradient(135deg, rgba(36, 26, 19, 0.94) 0%, rgba(20, 15, 24, 0.96) 100%);
      border: 1.5px solid #d97706;
      border-radius: 18px 4px 18px 4px;
      clip-path: polygon(12px 0%, calc(100% - 12px) 0%, 100% 12px, 100% calc(100% - 12px), calc(100% - 12px) 100%, 12px 100%, 0% calc(100% - 12px), 0% 12px);
      box-shadow: inset 0 0 12px rgba(217, 119, 6, 0.25), 0 4px 10px rgba(0, 0, 0, 0.6);
      color: #fef3c7;
      padding: 13px 18px;
      font-family: 'Crimson Text', Georgia, serif;
      font-size: 1.08rem;
      margin-bottom: 10px;
      transition: all 0.25s ease;
    }
    textarea:focus, input:focus {
      outline: none;
      border-color: #fbbf24;
      background: linear-gradient(135deg, rgba(48, 34, 24, 0.98) 0%, rgba(30, 20, 42, 0.98) 100%);
      box-shadow: inset 0 0 15px rgba(251, 191, 36, 0.4), 0 0 14px rgba(251, 191, 36, 0.35);
    }
    .preset {
      background: linear-gradient(90deg, rgba(38, 26, 18, 0.92) 0%, rgba(26, 18, 36, 0.92) 100%);
      border: 1px solid #d97706;
      border-left: 5px solid #fbbf24;
      border-right: 5px solid #fbbf24;
      border-radius: 20px 6px 20px 6px;
      clip-path: polygon(10px 0%, calc(100% - 10px) 0%, 100% 50%, calc(100% - 10px) 100%, 10px 100%, 0% 50%);
      padding: 12px 20px;
      color: #fde68a;
    }
    button.primary {
      background: linear-gradient(180deg, #b45309 0%, #581c87 100%);
      border: 2px solid #fbbf24;
      border-radius: 24px;
      clip-path: polygon(16px 0%, calc(100% - 16px) 0%, 100% 50%, calc(100% - 16px) 100%, 16px 100%, 0% 50%);
      padding: 14px 24px;
      color: #fef3c7;
      font-weight: 700;
      letter-spacing: 1.2px;
      box-shadow: 0 4px 15px rgba(0, 0, 0, 0.7);
    }
    .mode-btn, .tool-btn {
      border-radius: 14px 4px 14px 4px;
      border: 1px solid rgba(217, 119, 6, 0.6);
    }
"""

html = html.replace("</style>", formato_custom + "\n  </style>")

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Formato chanfrado medieval aplicado nos campos e botoes!")
