const formCadastro = document.getElementById('form-cadastro');
const mensagem = document.getElementById('mensagem'); // [AULA 7 - NOVO] parágrafo que exibe o feedback

formCadastro?.addEventListener('submit', async (evento) => { // [AULA 8 - ALTERADO - "?." evita erro na página de login]
    evento.preventDefault();

    const novoPlano = {
        nome: document.getElementById('nome').value,
        preco: parseFloat(document.getElementById('preco').value),
        idadeMinima: parseInt(document.getElementById('idadeMinima').value),
        modalidade: document.getElementById('modalidade').value
    };

    const resposta = await fetch('http://localhost:5000/planos', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(novoPlano)
    });

    const dados = await resposta.json(); // [AULA 7 - NOVO] lê o JSON da resposta (erro ou sucesso)

    if (!resposta.ok) { // [AULA 7 - ALTERADO] substitui o antigo if (resposta.ok) { alert(...) }
        mensagem.style.color = 'red'; // [AULA 7 - NOVO] erro em vermelho
        mensagem.textContent = dados.erro;
        return;
    }

    mensagem.style.color = 'green'; // [AULA 7 - NOVO] sucesso em verde
    mensagem.textContent = `Plano "${dados.nome}" cadastrado com sucesso!`;
    formCadastro.reset();
});

// ---------- LOGIN (Aula 8) ---------- // [AULA 8 - NOVO - tudo daqui para baixo]
const formLogin = document.getElementById('form-login');

formLogin?.addEventListener('submit', async (evento) => {
    evento.preventDefault();

    const credenciais = {
        email: document.getElementById('email').value,
        senha: document.getElementById('senha').value
    };

    const resposta = await fetch('http://localhost:5000/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(credenciais)
    });

    const dados = await resposta.json();
    if (!resposta.ok) {
        mensagem.style.color = 'red';
        mensagem.textContent = dados.erro;
        return;
    }

    mensagem.style.color = 'green';
    mensagem.textContent = dados.mensagem;
});

async function excluirPlano(id) {
    const resposta = await fetch(`http://localhost:5000/planos/${id}`, {
        method: 'DELETE',
    });
    alert(resposta.status === 204 ? 'Plano excluído!' : 'Plano não encontrado.');
}
