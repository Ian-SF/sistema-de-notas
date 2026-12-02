from flask import Flask, render_template, request
import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

def conectar_banco():
    conexao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return conexao


app = Flask(
    __name__,
    template_folder="../frontend",
    static_folder="../frontend",
    static_url_path="/static"
)

@app.route("/api/teste-banco")
def teste_banco():
    conexao = conectar_banco()
    conexao.close()

    return {"mensagem": "Conexão com MySQL funcionando!"}

@app.route("/api/alunos", methods=["POST"])
def cadastrar_aluno():
    dados = request.get_json()

    nome = dados["nome"]
    nota1 = dados["nota1"]
    nota2 = dados["nota2"]

    media = (nota1 + nota2) / 2

    if media >= 7:
        situacao = "Aprovado!"
    else:
        situacao = "Reprovado!"

    conexao = conectar_banco()
    cursor = conexao.cursor()

    sql = """
        INSERT INTO alunos (nome, nota1, nota2, media, situacao)
        VALUES (%s, %s, %s, %s, %s)
    """

    valores = (nome, nota1, nota2, media, situacao)

    cursor.execute(sql, valores)
    conexao.commit()
    id_aluno = cursor.lastrowid

    cursor.close()
    conexao.close()

    return {
    "mensagem": "Aluno cadastrado com sucesso!",
    "id": id_aluno
    }

@app.route("/api/alunos", methods=["GET"])
def listar_alunos():
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return alunos

@app.route("/api/alunos/<int:id>", methods=["DELETE"])
def excluir_aluno(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    sql = "DELETE FROM alunos WHERE id = %s"

    cursor.execute(sql, (id,))
    conexao.commit()

    cursor.close()
    conexao.close()

    return {"mensagem": "Aluno excluído com sucesso!"}

@app.route("/api/alunos/<int:id>", methods=["PUT"])
def editar_aluno(id):
    print("ID recebido para edição:", id)

    dados = request.get_json()

    nome = dados["nome"]
    nota1 = dados["nota1"]
    nota2 = dados["nota2"]

    media = (nota1 + nota2) / 2

    if media >= 7:
        situacao = "Aprovado!"
    else:
        situacao = "Reprovado!"

    conexao = conectar_banco()
    cursor = conexao.cursor()

    sql = """
        UPDATE alunos
        SET nome = %s, nota1 = %s, nota2 = %s,
            media = %s, situacao = %s
        WHERE id = %s
    """

    valores = (nome, nota1, nota2, media, situacao, id)

    cursor.execute(sql, valores)
    conexao.commit()

    cursor.close()
    conexao.close()

    return {"mensagem": "Aluno atualizado com sucesso!"}

@app.route("/api/teste")
def teste():
    return {"mensagem": "API do Sistema de Notas Anime funcionando!"}

@app.route("/")
def inicio():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)