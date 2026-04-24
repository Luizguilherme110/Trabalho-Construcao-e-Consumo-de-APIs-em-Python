import requests

url = "http://127.0.0.1:8000/dados"

resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    for pessoa in dados:
        print(f"{pessoa['id']} - {pessoa['nome']} ({pessoa['idade']})")
else:
    print("Erro:", resposta.status_code)
