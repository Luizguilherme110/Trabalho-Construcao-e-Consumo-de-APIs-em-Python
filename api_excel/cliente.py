import requests

# URL da API
url = "http://127.0.0.1:5000/dados"

# Fazendo requisição GET
resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    print("Dados recebidos:")
    for pessoa in dados:
        print(f"ID: {pessoa['id']}")
        print(f"Nome: {pessoa['nome']}")
        print(f"Idade: {pessoa['idade']}")
        print("-" * 20)
else:
    print("Erro ao acessar API:", resposta.status_code)
