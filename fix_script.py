with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Garante que o botao do header chama apenas sairAtual()
import re
html = re.sub(r'<header>.*?</header>', '''<header>
    <h1 id="headerTitle">⚔️ FableRPG</h1>
    <button class="tool-btn" onclick="sairAtual()">📚 Minhas Histórias</button>
  </header>''', html, flags=re.DOTALL)

# Substitui todo o bloco <script>...</script> por um limpo e sem conflitos
novo_script = '''<script>
    let modo = 'FAZER';
    let nomePersonagem = 'Você';

    function escolherPreset(texto) {
      document.getElementById('mundoInput').value = texto;
    }

    function setModo(novoModo) {
      modo = novoModo;
      document.getElementById('btnFazer').classList.toggle('active', modo === 'FAZER');
      document.getElementById('btnDizer').classList.toggle('active', modo === 'DIZER');
      document.getElementById('acaoInput').placeholder = modo === 'FAZER' ? `O que ${nomePersonagem} faz?` : `O que ${nomePersonagem} diz?`;
    }

    function mostrarCarregando(ativo) {
      const chat = document.getElementById('chat');
      const antigo = document.getElementById('loader');
      if (antigo) antigo.remove();
      if (ativo) {
        const div = document.createElement('div');
        div.id = 'loader';
        div.className = 'loading';
        div.innerText = 'O narrador está escrevendo e desenhando a cena...';
        chat.appendChild(div);
        chat.scrollTop = chat.scrollHeight;
      }
    }

    function renderizarTurno(turno) {
      const chat = document.getElementById('chat');
      const card = document.createElement('div');
      card.className = 'card';

      let html = '';
      if (turno.jogador) {
        const autor = turno.nome || nomePersonagem;
        html += `<div class="player-msg">${autor} ${turno.jogador}`;
        if (turno.dado) html += `<span class="dice-badge">🎲 d20: ${turno.dado}</span>`;
        html += `</div>`;
      }
      html += `<div class="narrativa">${turno.narrativa}</div>`;
      if (turno.imagem) {
        html += `<img class="scene-img" src="${turno.imagem}" alt="Cena anime" loading="lazy" />`;
      }
      card.innerHTML = html;
      chat.appendChild(card);
      chat.scrollTop = chat.scrollHeight;

      const sugDiv = document.getElementById('sugestoes');
      sugDiv.innerHTML = '';
      (turno.sugestoes || []).forEach(s => {
        const btn = document.createElement('button');
        btn.className = 'sug-btn';
        btn.innerText = s;
        btn.onclick = () => {
          document.getElementById('acaoInput').value = s;
          enviarAcao();
        };
        sugDiv.appendChild(btn);
      });
    }

    async function sairAtual() {
      await fetch('/sair_historia', { method: 'POST' });
      window.location.href = '/';
    }

    async function abrirHist(id) {
      await fetch('/selecionar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
      });
      window.location.href = '/';
    }

    async function apagarHist(id) {
      if (!confirm('Apagar esta história permanentemente?')) return;
      await fetch('/apagar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
      });
      window.location.href = '/';
    }

    async function carregarEstado() {
      const r = await fetch('/estado');
      const d = await r.json();
      if (d.atual && d.atual.turnos && d.atual.turnos.length > 0) {
        nomePersonagem = d.atual.nome || 'Você';
        document.getElementById('headerTitle').innerText = '⚔️ ' + nomePersonagem;
        document.getElementById('setup').style.display = 'none';
        document.getElementById('chat').style.display = 'flex';
        document.getElementById('controls').style.display = 'flex';
        document.getElementById('chat').innerHTML = '';
        d.atual.turnos.forEach(renderizarTurno);
      } else {
        document.getElementById('setup').style.display = 'block';
        document.getElementById('chat').style.display = 'none';
        document.getElementById('controls').style.display = 'none';
        if (d.lista && d.lista.length > 0) {
          document.getElementById('salvosBox').style.display = 'block';
          const box = document.getElementById('listaSalvos');
          box.innerHTML = '';
          d.lista.forEach(x => {
            const div = document.createElement('div');
            div.style.cssText = 'background:#171a23;border:1px solid #2e3446;padding:10px;border-radius:8px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center;gap:8px';
            div.innerHTML = `<div onclick="abrirHist('${x.id}')" style="cursor:pointer;flex:1"><b style="color:#38bdf8">⚔️ ${x.nome}</b> <small style="color:#94a3b8">(${x.qtd} turnos)</small><div style="font-size:0.85rem;color:#cbd5e1;margin-top:2px">${x.mundo.slice(0,55)}...</div></div><button onclick="apagarHist('${x.id}')" style="background:#dc2626;color:#fff;border:none;padding:8px 10px;border-radius:6px;cursor:pointer;font-weight:bold">🗑️</button>`;
            box.appendChild(div);
          });
        }
      }
    }

    async function iniciarJogo() {
      const mundo = document.getElementById('mundoInput').value.trim();
      const nome = document.getElementById('nomeInput').value.trim() || 'Aventureiro';
      const personalidade = document.getElementById('personalidadeInput').value.trim();
      if (!mundo) return alert('Descreva um mundo ou escolha uma aventura!');

      nomePersonagem = nome;
      document.getElementById('headerTitle').innerText = '⚔️ ' + nome;
      document.getElementById('setup').style.display = 'none';
      document.getElementById('chat').style.display = 'flex';
      document.getElementById('controls').style.display = 'flex';
      document.getElementById('chat').innerHTML = '';
      mostrarCarregando(true);

      const res = await fetch('/iniciar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mundo, nome, personalidade })
      });
      const data = await res.json();
      mostrarCarregando(false);
      if (data.erro) return alert('Erro: ' + data.erro);
      renderizarTurno(data);
    }

    async function enviarAcao() {
      const input = document.getElementById('acaoInput');
      const texto = input.value.trim();
      if (!texto) return;
      input.value = '';
      const usar_dado = document.getElementById('usarDado').checked;
      mostrarCarregando(true);

      const res = await fetch('/jogar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ tipo: modo, texto, usar_dado })
      });
      const data = await res.json();
      mostrarCarregando(false);
      if (data.erro) return alert('Erro: ' + data.erro);
      renderizarTurno(data);
    }

    async function acaoEspecial(rota) {
      mostrarCarregando(true);
      if (rota === '/continuar') {
        const res = await fetch('/jogar', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ continuar: true })
        });
        const data = await res.json();
        mostrarCarregando(false);
        if (data.erro) return alert('Erro: ' + data.erro);
        renderizarTurno(data);
      } else if (rota === '/tentar_novamente') {
        const chat = document.getElementById('chat');
        if (chat.lastChild) chat.removeChild(chat.lastChild);
        const res = await fetch('/tentar_novamente', { method: 'POST' });
        const data = await res.json();
        mostrarCarregando(false);
        if (data.erro) return alert('Erro: ' + data.erro);
        renderizarTurno(data);
      } else if (rota === '/desfazer') {
        const res = await fetch('/desfazer', { method: 'POST' });
        const data = await res.json();
        mostrarCarregando(false);
        const chat = document.getElementById('chat');
        chat.innerHTML = '';
        data.turnos.forEach(renderizarTurno);
      }
    }

    carregarEstado();
  </script>'''

html = re.sub(r'<script>.*</script>', novo_script, html, flags=re.DOTALL)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Script limpo e corrigido!")
