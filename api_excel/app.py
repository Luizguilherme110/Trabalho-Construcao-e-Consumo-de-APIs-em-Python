from flask import Flask, jsonify
import pandas as pd
import os

app = Flask(__name__)

EXCEL_PATH = os.path.join(os.path.dirname(__file__), "dados.xlsx")

# Função para ler o Excel e converter para JSON
def ler_excel():
    df = pd.read_excel(EXCEL_PATH)
    return df.to_dict(orient="records")

# Endpoint principal
@app.route("/dados", methods=["GET"])
def get_dados():
    dados = ler_excel()
    return jsonify(dados)

# Endpoint por ID (extra, didático)
@app.route("/dados/<int:id>", methods=["GET"])
def get_dado_por_id(id):
    dados = ler_excel()
    for item in dados:
        if item["id"] == id:
            return jsonify(item)
    return jsonify({"erro": "Registro não encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)
