import json
from pathlib import Path

ARQUIVO = Path("data/recibos.json")

def salvar_recibo(nome, placa, tipo, valor, data):
    ARQUIVO.parent.mkdir(exist_ok=True)

    if ARQUIVO.exists():
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
    else:
        dados = []

    dados.append({
        "nome": nome,
        "placa": placa,
        "tipo": tipo,
        "valor": float(valor),
        "data": data
    })

    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
