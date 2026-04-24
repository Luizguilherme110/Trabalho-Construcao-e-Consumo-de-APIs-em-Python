from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd

app = FastAPI(title="API Excel → JSON")

class Pessoa(BaseModel):
    id: int
    nome: str
    idade: int

# Função para ler Excel
def ler_excel():
    df = pd.read_excel("dados.xlsx")
    return df.to_dict(orient="records")

# GET - todos os dados
@app.get("/dados", response_model=list[Pessoa])
def get_dados():
    return ler_excel()

# GET - por ID
@app.get("/dados/{id}", response_model=Pessoa)
def get_dado_por_id(id: int):
    dados = ler_excel()
    for item in dados:
        if item["id"] == id:
            return item
    raise HTTPException(status_code=404, detail="Registro não encontrado")
