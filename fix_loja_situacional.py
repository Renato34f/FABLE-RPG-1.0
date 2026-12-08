with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

regra_antiga = '''5. Sempre que o jogador estiver conversando com um mercador, vendedor, ferreiro, taverneiro ou pedindo para ver produtos/preços, preencha a lista "loja" com 3 a 5 itens coerentes com o cenário e preços em ouro. Caso não haja comércio na cena, deixe "loja": [].'''

regra_situacional = '''5. Sobre comércio ("loja"): SÓ preencha a lista "loja" (com 2 a 5 itens e preços em ouro) se o NPC realmente tiver mercadorias disponíveis no momento E estiver disposto a vender para o jogador (considerando situação do mundo, horário, reputação oculta e aparência). Se o vendedor estiver sem estoque, loja fechada, em perigo ou se recusar a negociar, deixe "loja": [] e faça o NPC explicar o motivo na fala.'''

code = code.replace(regra_antiga, regra_situacional)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Regra situacional da loja atualizada!")
