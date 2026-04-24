# Trabalho – Construção e Consumo de APIs em Python

**Disciplina:** ADS 311 – Tópicos Especiais  
**Professor:** Anderson Resende Lamas  
**Aluno:** Luiz Guilherme Gomes Coelho - 25880

**Instituição:** Centro Universitário de Viçosa – UNIVIÇOSA

---

## Sobre o Projeto

Este projeto demonstra a construção e o consumo de APIs REST em Python utilizando dois frameworks populares: **Flask** e **FastAPI**. A fonte de dados é um arquivo Excel (`dados.xlsx`), lido com a biblioteca **Pandas** e exposto via endpoints HTTP no formato JSON.

---

## Estrutura do Projeto

```
Trabalho – Construção e Consumo de APIs em Python/
│
├── venv/                        # Ambiente virtual Python
├── gerar_excel.py               # Script que cria os arquivos dados.xlsx
├── README.md
│
├── api_excel/                   # Projeto com Flask
│   ├── dados.xlsx               # Fonte de dados
│   ├── app.py                   # API Flask
│   ├── cliente.py               # Consumidor da API
│   └── requirements.txt
│
└── api_excel_fastapi/           # Projeto com FastAPI
    ├── dados.xlsx               # Fonte de dados
    ├── main.py                  # API FastAPI
    ├── cliente.py               # Consumidor da API
    └── requirements.txt
```

---

## Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes)

---

## Instalação

### 1. Clone ou abra o projeto no VS Code

### 2. Crie e ative o ambiente virtual

```bash
python3 -m venv venv
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install flask fastapi uvicorn pandas openpyxl requests
```

### 4. Gere os arquivos Excel

```bash
python3 gerar_excel.py
```

Isso cria o `dados.xlsx` dentro das pastas `api_excel/` e `api_excel_fastapi/` com os seguintes dados:

| id | nome  | idade |
|----|-------|-------|
| 1  | Ana   | 25    |
| 2  | João  | 30    |
| 3  | Maria | 22    |

---

## PARTE 1 — Flask

### O que é Flask?

Flask é um microframework web para Python, minimalista e fácil de usar. É ideal para criar APIs simples e rápidas sem muita configuração inicial.

### Executando a API Flask

```bash
cd api_excel
python3 app.py
```

A API sobe em: `http://127.0.0.1:5000`

### Endpoints disponíveis

| Método | Endpoint       | Descrição                        |
|--------|----------------|----------------------------------|
| GET    | `/dados`       | Retorna todos os registros       |
| GET    | `/dados/<id>`  | Retorna um registro pelo ID      |

**Exemplo de resposta — GET /dados:**
```json
[
  {"id": 1, "nome": "Ana", "idade": 25},
  {"id": 2, "nome": "João", "idade": 30},
  {"id": 3, "nome": "Maria", "idade": 22}
]
```

**Exemplo de resposta — GET /dados/1:**
```json
{"id": 1, "nome": "Ana", "idade": 25}
```

**Erro ao buscar ID inexistente — GET /dados/99:**
```json
{"erro": "Registro não encontrado"}
```

### Consumindo a API Flask (cliente Python)

Com a API rodando em um terminal, abra outro terminal e execute:

```bash
cd api_excel
python3 cliente.py
```

---

## PARTE 2 — FastAPI

### O que é FastAPI?

FastAPI é um framework moderno e de alta performance para construção de APIs em Python. Utiliza **type hints** nativos do Python para validação automática de dados (via Pydantic) e gera documentação interativa automaticamente.

### Executando a API FastAPI

```bash
cd api_excel_fastapi
uvicorn main:app --reload
```

A API sobe em: `http://127.0.0.1:8000`

### Endpoints disponíveis

| Método | Endpoint       | Descrição                        |
|--------|----------------|----------------------------------|
| GET    | `/dados`       | Retorna todos os registros       |
| GET    | `/dados/<id>`  | Retorna um registro pelo ID      |

### Documentação automática (grande vantagem do FastAPI)

O FastAPI gera automaticamente uma interface de testes sem precisar do Postman:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **Redoc:** `http://127.0.0.1:8000/redoc`

### Consumindo a API FastAPI (cliente Python)

Com a API rodando em um terminal, abra outro terminal e execute:

```bash
cd api_excel_fastapi
python3 cliente.py
```

---

## Fluxo Completo

```
Excel → Pandas → Lista de dicionários → Flask/FastAPI → JSON → Cliente (requests)
```

1. **Excel** → fonte de dados
2. **Pandas** → leitura e transformação do arquivo `.xlsx`
3. **Flask / FastAPI** → cria os endpoints HTTP
4. **JSON** → formato de comunicação entre API e cliente
5. **Requests** → biblioteca Python para consumir a API

---

## Comparativo: Flask vs FastAPI

| Característica       | Flask              | FastAPI                  |
|----------------------|--------------------|--------------------------|
| Facilidade inicial   | Muito simples      | Simples                  |
| Performance          | Média              | Alta                     |
| Tipagem              | Não obrigatória    | Forte (type hints)       |
| Docs automáticas     | Não                | Sim (Swagger + Redoc)    |
| Validação de dados   | Manual             | Automática (Pydantic)    |
| Servidor             | Embutido (dev)     | Uvicorn (ASGI)           |

**Quando usar Flask:** projetos simples, prototipagem rápida, equipes já familiarizadas.  
**Quando usar FastAPI:** APIs com validação de dados, alta performance, documentação necessária.

---

## Como compartilhar a API

### Rede local (mesma rede Wi-Fi)

**Flask:**
```bash
python3 app.py --host 0.0.0.0
# Acesso: http://SEU_IP:5000/dados
```

**FastAPI:**
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
# Acesso: http://SEU_IP:8000/dados
```

Para descobrir seu IP no Linux:
```bash
hostname -I
```

### Internet (ngrok)

```bash
# Flask
ngrok http 5000

# FastAPI
ngrok http 8000
```

O ngrok gera uma URL pública temporária como `https://abc123.ngrok.io/dados`.

---

## Problemas Comuns

| Erro | Causa | Solução |
|------|-------|---------|
| `python não reconhecido` | Python não está no PATH | Reinstale marcando "Add to PATH" |
| `pip não funciona` | pip não instalado corretamente | Use `python3 -m pip install ...` |
| `Porta em uso` | Outra aplicação usando a porta | Troque: `uvicorn main:app --port 8001` |
| `FileNotFoundError: dados.xlsx` | API rodando de outro diretório | Execute a partir da pasta do projeto |
| `Import could not be resolved` | VS Code não usa o venv | Selecione o interpretador correto: Ctrl+Shift+P → "Python: Select Interpreter" → escolha `./venv/bin/python` |

---

## Dependências

| Biblioteca   | Uso                                      |
|--------------|------------------------------------------|
| `flask`      | Framework web para a API Flask           |
| `fastapi`    | Framework web para a API FastAPI         |
| `uvicorn`    | Servidor ASGI para rodar o FastAPI       |
| `pandas`     | Leitura e manipulação do arquivo Excel   |
| `openpyxl`   | Motor de leitura de arquivos `.xlsx`     |
| `requests`   | Consumo da API pelo cliente Python       |
| `pydantic`   | Validação automática de dados (FastAPI)  |
