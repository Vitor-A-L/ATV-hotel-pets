import json
from pathlib import Path


ARQUIVO_DADOS = Path(__file__).resolve().with_name("db.json")


def listar_registros(colecao: str) -> list[dict]:
    with ARQUIVO_DADOS.open(encoding="utf-8-sig") as arquivo:
        return json.load(arquivo)[colecao]


def buscar_registro(colecao: str, id_registro: str) -> dict | None:
    for registro in listar_registros(colecao):
        if str(registro["id"]) == id_registro:
            return registro
    return None
