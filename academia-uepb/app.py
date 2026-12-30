from datetime import datetime
from functools import wraps
import json
import os

from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
PLANOS_FILE = os.path.join(DATA_DIR, "planos.json")
USUARIOS_FILE = os.path.join(DATA_DIR, "usuarios.json")
NOME_PROJETO = "Grupo Academia UEPB"


@app.before_request
def log_global():
    hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    try:
        print(f"[{NOME_PROJETO}] [{hora}] {request.method} {request.path}")
    except (OSError, ValueError):
        pass


def carregar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def salvar_json(caminho, dados):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


def verificar_arquivo(caminho):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not os.path.isfile(caminho):
                return jsonify({"erro": "Arquivo de dados não encontrado"}), 500
            return func(*args, **kwargs)
        return wrapper
    return decorator


def validar_id(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        id_recebido = kwargs.get("id")
        if not id_recebido or not id_recebido.isdigit():
            return jsonify({"erro": "ID inválido"}), 400
        kwargs["id"] = int(id_recebido)
        return func(*args, **kwargs)
    return wrapper


def validar_plano(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True) or {}
        nome = dados.get("nome")
        preco = dados.get("preco")

        if not isinstance(nome, str) or not nome.strip():
            return jsonify({"erro": "Nome é obrigatório"}), 400
        if isinstance(preco, bool) or not isinstance(preco, (int, float)) or preco <= 0:
            return jsonify({"erro": "Preço deve ser maior que zero"}), 400
        return func(*args, **kwargs)
    return wrapper


def validar_idade_minima(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True) or {}
        idade = dados.get("idadeMinima")
        modalidade = dados.get("modalidade")

        if isinstance(idade, bool) or not isinstance(idade, int):
            return jsonify({"erro": "idadeMinima deve ser um número inteiro"}), 400
        if idade < 14 or idade > 100:
            return jsonify({"erro": "A idade mínima deve estar entre 14 e 100 anos"}), 400
        if not isinstance(modalidade, str) or not modalidade.strip():
            return jsonify({"erro": "Modalidade é obrigatória"}), 400
        return func(*args, **kwargs)
    return wrapper


def validar_usuario(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True) or {}
        nome = dados.get("nome")
        email = dados.get("email")
        senha = dados.get("senha")

        if not isinstance(nome, str) or not nome.strip():
            return jsonify({"erro": "Nome é obrigatório"}), 400
        if not isinstance(email, str) or "@" not in email:
            return jsonify({"erro": "E-mail inválido"}), 400
        if not isinstance(senha, str) or not senha.strip():
            return jsonify({"erro": "Senha é obrigatória"}), 400
        return func(*args, **kwargs)
    return wrapper


def validar_login(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        dados = request.get_json(silent=True) or {}
        if not dados.get("email") or not dados.get("senha"):
            return jsonify({"erro": "E-mail e senha são obrigatórios"}), 400
        return func(*args, **kwargs)
    return wrapper


@app.get("/planos")
@verificar_arquivo(PLANOS_FILE)
def listar_planos():
    return jsonify(carregar_json(PLANOS_FILE)), 200


@app.get("/planos/<id>")
@validar_id
@verificar_arquivo(PLANOS_FILE)
def buscar_plano(id):
    planos = carregar_json(PLANOS_FILE)
    plano = next((item for item in planos if item["id"] == id), None)
    if plano is None:
        return jsonify({"erro": "Plano não encontrado"}), 404
    return jsonify(plano), 200


@app.post("/planos")
@validar_plano
@validar_idade_minima
@verificar_arquivo(PLANOS_FILE)
def cadastrar_plano():
    planos = carregar_json(PLANOS_FILE)
    dados = request.get_json(silent=True) or {}
    novo_id = max((item["id"] for item in planos), default=0) + 1
    novo_plano = {
        "id": novo_id,
        "nome": dados["nome"].strip(),
        "preco": dados["preco"],
        "idadeMinima": dados["idadeMinima"],
        "modalidade": dados["modalidade"].strip(),
    }
    planos.append(novo_plano)
    salvar_json(PLANOS_FILE, planos)
    return jsonify(novo_plano), 201


@app.put("/planos/<id>")
@validar_id
@validar_plano
@validar_idade_minima
@verificar_arquivo(PLANOS_FILE)
def atualizar_plano(id):
    planos = carregar_json(PLANOS_FILE)
    indice = next((i for i, item in enumerate(planos) if item["id"] == id), None)
    if indice is None:
        return jsonify({"erro": "Plano não encontrado"}), 404

    dados = request.get_json(silent=True) or {}
    planos[indice] = {
        "id": id,
        "nome": dados["nome"].strip(),
        "preco": dados["preco"],
        "idadeMinima": dados["idadeMinima"],
        "modalidade": dados["modalidade"].strip(),
    }
    salvar_json(PLANOS_FILE, planos)
    return jsonify(planos[indice]), 200


@app.delete("/planos/<id>")
@validar_id
@verificar_arquivo(PLANOS_FILE)
def excluir_plano(id):
    planos = carregar_json(PLANOS_FILE)
    indice = next((i for i, item in enumerate(planos) if item["id"] == id), None)
    if indice is None:
        return jsonify({"erro": "Plano não encontrado"}), 404
    planos.pop(indice)
    salvar_json(PLANOS_FILE, planos)
    return "", 204


@app.post("/usuarios")
@validar_usuario
@verificar_arquivo(USUARIOS_FILE)
def cadastrar_usuario():
    usuarios = carregar_json(USUARIOS_FILE)
    dados = request.get_json(silent=True) or {}
    email = dados["email"].strip().lower()

    if any(usuario["email"].lower() == email for usuario in usuarios):
        return jsonify({"erro": "E-mail já cadastrado"}), 409

    novo_id = max((usuario["id"] for usuario in usuarios), default=0) + 1
    novo_usuario = {
        "id": novo_id,
        "nome": dados["nome"].strip(),
        "email": email,
        "senha": dados["senha"],
    }
    usuarios.append(novo_usuario)
    salvar_json(USUARIOS_FILE, usuarios)
    return jsonify({
        "id": novo_id,
        "nome": novo_usuario["nome"],
        "email": novo_usuario["email"],
    }), 201


@app.post("/login")
@validar_login
@verificar_arquivo(USUARIOS_FILE)
def login():
    dados = request.get_json(silent=True) or {}
    usuarios = carregar_json(USUARIOS_FILE)
    email = dados["email"].strip().lower()
    usuario = next(
        (item for item in usuarios
         if item["email"].lower() == email and item["senha"] == dados["senha"]),
        None,
    )
    if usuario is None:
        return jsonify({"erro": "E-mail ou senha inválidos"}), 401

    return jsonify({
        "mensagem": f"Bem-vindo(a), {usuario['nome']}!",
        "usuario": {"id": usuario["id"], "nome": usuario["nome"], "email": usuario["email"]},
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
