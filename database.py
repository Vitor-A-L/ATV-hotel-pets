import json
from pathlib import Path
from secrets import token_urlsafe
from tempfile import NamedTemporaryFile
from threading import Lock


ARQUIVO_DADOS = Path(__file__).resolve().with_name("db.json")
LOCK_DADOS = Lock()


class TutorNaoEncontrado(Exception):
    """O tutor indicado no cadastro do pet não existe."""


def _ler_dados() -> dict:
    with ARQUIVO_DADOS.open(encoding="utf-8-sig") as arquivo:
        return json.load(arquivo)


def _gravar_dados(dados: dict) -> None:
    arquivo = NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=ARQUIVO_DADOS.parent, delete=False
    )
    temporario = Path(arquivo.name)
    try:
        with arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)
            arquivo.write("\n")
        temporario.replace(ARQUIVO_DADOS)
    finally:
        temporario.unlink(missing_ok=True)


def _encontrar_registro(registros: list[dict], id_registro: str) -> dict | None:
    for registro in registros:
        if str(registro["id"]) == id_registro:
            return registro
    return None


def listar_registros(colecao: str) -> list[dict]:
    with LOCK_DADOS:
        return _ler_dados()[colecao]


def buscar_registro(colecao: str, id_registro: str) -> dict | None:
    return _encontrar_registro(listar_registros(colecao), id_registro)


def salvar_registro(colecao: str, campos: dict) -> dict:
    with LOCK_DADOS:
        dados = _ler_dados()
        registros = dados[colecao]
        novo_registro = dict(campos)

        if colecao == "pets":
            tutor = _encontrar_registro(dados["tutores"], str(campos["tutorId"]))
            if tutor is None:
                raise TutorNaoEncontrado()
            novo_registro["tutorId"] = tutor["id"]

        id_registro = token_urlsafe(8)
        while _encontrar_registro(registros, id_registro) is not None:
            id_registro = token_urlsafe(8)

        novo_registro["id"] = id_registro
        registros.append(novo_registro)
        _gravar_dados(dados)
        return novo_registro


def excluir_tutor(id_tutor: str) -> bool:
    with LOCK_DADOS:
        dados = _ler_dados()
        tutor = _encontrar_registro(dados["tutores"], id_tutor)
        if tutor is None:
            return False

        dados["tutores"].remove(tutor)
        for pet in dados["pets"]:
            tutor_id = pet.get("tutorId")
            if tutor_id is not None and str(tutor_id) == id_tutor:
                pet["tutorId"] = None
        _gravar_dados(dados)
        return True
