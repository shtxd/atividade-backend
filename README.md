# Academia UEPB

API REST desenvolvida em Flask para gerenciamento de planos de academia.

## Grupo

- Alanna Evangelista Viegas - 2025206510017
- Luiz Felipe Ribeiro da Silva - 2025206510116
- José Ryan Bento do Nascimento - 2025206510070
- Nailton Jales Gomes Junior - 2025206510034
- Erik Carlos Monteiro dos Prazeres - 2025206510090

## Executar

```powershell
cd academia-uepb
py -m pip install -r ..\requirements.txt
py app.py
```

Servidor: `http://localhost:5000`

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/planos` | Lista todos os planos |
| GET | `/planos/:id` | Busca plano por ID |
| POST | `/planos` | Cadastra plano |
| PUT | `/planos/:id` | Atualiza plano |
| DELETE | `/planos/:id` | Remove plano |
| POST | `/usuarios` | Cadastra usuário |
| POST | `/login` | Valida login |

## Middlewares

- `log_global`: mostra nome do projeto, data, horário, método e rota.
- `verificar_arquivo`: verifica a existência do JSON (500).
- `validar_id`: exige ID numérico (400).
- `validar_plano`: valida nome e preço (400).
- `validar_idade_minima`: regra exclusiva da academia; valida idade mínima entre 14 e 100 anos e modalidade (400).
- `validar_usuario`: valida nome, e-mail com `@` e senha (400).
- `validar_login`: exige e-mail e senha (400).

## Evidências de teste

A pasta `prints/` contém atualmente a captura real do Thunder Client para
`GET /planos` (`200 OK`). Ainda faltam capturas dos demais cenários exigidos:
consultas por ID, cadastro, edição, exclusão, validações, e-mail duplicado,
login válido/inválido e terminal mostrando o log global.

Não publique senhas pessoais no repositório. As credenciais presentes em
`data/usuarios.json` devem ser credenciais fictícias de teste e substituídas por
senhas temporárias antes da publicação pública.
