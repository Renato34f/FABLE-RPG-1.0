with open("templates/index.html", "r", encoding="utf-8") as f:
    h = f.read()

# Garante que o botao do topo volte para a lista
h = h.replace("Novo Mundo", "📚 Minhas Histórias")
h = h.replace("voltarInicio()", "sairAtual()")
h = h.replace("novoMundo()", "sairAtual()")
h = h.replace("location.reload()", "sairAtual()")

# Adiciona caixa de salvos e campos de nome/personalidade se ainda nao existirem
if "salvosBox" not in h:
    extra = '''<div id="salvosBox" style="display:none;margin-bottom:14px"><h3 style="color:#a78bfa">📖 Histórias Salvas</h3><div id="listaSalvos"></div><hr style="border-color:#262b38"></div>'''
    h = h.replace('<div id="setup">', '<div id="setup">' + extra)

if "nomeInput" not in h:
    campos = '''<input id="nomeInput" placeholder="Nome do personagem" style="margin-bottom:8px"><input id="personalidadeInput" placeholder="Personalidade do personagem" style="margin-bottom:8px">'''
    h = h.replace('<textarea id="mundoInput"', campos + '<textarea id="mundoInput"')

h = h.replace("JSON.stringify({ mundo })", "JSON.stringify({ mundo, nome: document.getElementById('nomeInput').value, personalidade: document.getElementById('personalidadeInput').value })")

# Injeta funcoes de listar, abrir e apagar historias no final do script
js_extra = '''
async function sairAtual() { await fetch('/sair_historia', {method:'POST'}); window.location.href='/'; }
async function abrirHist(id) { await fetch('/selecionar', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({id})}); window.location.href='/'; }
async function apagarHist(id) { if(confirm('Apagar esta história?')) { await fetch('/apagar', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({id})}); window.location.href='/'; } }

window.onload = async () => {
  const r = await fetch('/estado');
  const d = await r.json();
  if (d.atual && d.atual.turnos && d.atual.turnos.length > 0) {
    if (typeof nomePersonagem !== 'undefined') nomePersonagem = d.atual.nome;
    document.getElementById('setup').style.display = 'none';
    document.getElementById('chat').style.display = 'flex';
    document.getElementById('controls').style.display = 'flex';
    document.getElementById('chat').innerHTML = '';
    d.atual.turnos.forEach(renderizarTurno);
  } else if (d.lista && d.lista.length > 0) {
    document.getElementById('salvosBox').style.display = 'block';
    const box = document.getElementById('listaSalvos');
    box.innerHTML = '';
    d.lista.forEach(x => {
      const div = document.createElement('div');
      div.style.cssText = 'background:#171a23;border:1px solid #2e3446;padding:10px;border-radius:8px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center';
      div.innerHTML = `<div onclick="abrirHist('${x.id}')" style="cursor:pointer;flex:1"><b style="color:#38bdf8">⚔️ ${x.nome}</b> (${x.qtd} turnos)<br><small>${x.mundo.slice(0,50)}...</small></div><button onclick="apagarHist('${x.id}')" style="background:#dc2626;color:#fff;border:none;padding:8px 10px;border-radius:6px;cursor:pointer">🗑️</button>`;
      box.appendChild(div);
    });
  }
};
'''

if "function sairAtual()" not in h:
    h = h.replace("</script>", js_extra + "\n</script>")

open("templates/index.html", "w", encoding="utf-8").write(h)
print("index.html atualizado!")
