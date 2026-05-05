from flask import Flask, request, jsonify

app = Flask(__name__)

# ================= CALCULADORA =================
@app.route("/calculadora", methods=["POST"])
def calculadora():
    data = request.get_json()
    operacao = data.get("operacao")
    a = data.get("a")
    b = data.get("b")

    if operacao == "divisao":
        if b == 0:
            return jsonify({"erro": "Não é possível dividir por zero"}), 400
        return jsonify({"resultado": a / b})

    if operacao == "multiplicacao":
        return jsonify({"resultado": a * b})

    return jsonify({"erro": "Operação inválida"}), 400


# ================= USUÁRIOS =================
@app.route("/usuarios", methods=["POST"])
def usuarios():
    data = request.get_json()
    nome = data.get("nome")
    email = data.get("email")

    if not nome:
        return jsonify({"erro": "Nome é obrigatório"}), 400

    if not email or "@" not in email:
        return jsonify({"erro": "Email inválido"}), 400

    return jsonify({"mensagem": "Usuário criado"}), 201


# DELETE não permitido
@app.route("/usuarios", methods=["DELETE"])
def delete_usuario():
    return jsonify({"erro": "Método não permitido"}), 405


# ================= PRODUTOS =================
produtos = [
    {"nome": "Camiseta", "categoria": "vestuario"},
    {"nome": "Calça", "categoria": "vestuario"},
    {"nome": "Notebook", "categoria": "eletronico"}
]

@app.route("/produtos", methods=["GET"])
def get_produtos():
    categoria = request.args.get("categoria")

    if categoria:
        filtrados = [p for p in produtos if p["categoria"] == categoria]
        return jsonify(filtrados)

    return jsonify(produtos)


# ================= STATUS =================
@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "ok"})


# ================= SERVER =================
if __name__ == "__main__":
    app.run(debug=True)
