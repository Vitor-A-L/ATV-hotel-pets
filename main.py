import logging
from json import JSONDecodeError
from typing import Annotated

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, StrictInt, StringConstraints

from database import (
    TutorNaoEncontrado,
    buscar_registro,
    excluir_tutor,
    listar_registros,
    salvar_registro,
)


app = FastAPI(
    title="API do Hotel de Pets",
    swagger_ui_parameters={"defaultModelsExpandDepth": -1},
)
TextoObrigatorio = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class Tutor(BaseModel):
    id: str | int
    nome: str
    telefone: str


class Pet(BaseModel):
    id: str | int
    nome: str
    especie: str
    tutorId: str | int | None = None


class TutorCadastro(BaseModel):
    nome: TextoObrigatorio
    telefone: TextoObrigatorio


class PetCadastro(BaseModel):
    nome: TextoObrigatorio
    especie: TextoObrigatorio
    tutorId: TextoObrigatorio | StrictInt


@app.exception_handler(OSError)
@app.exception_handler(JSONDecodeError)
def erro_de_banco(_request: Request, exc: Exception):
    logging.getLogger("uvicorn.error").error("Erro ao acessar db.json: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Não foi possível acessar os dados do hotel."},
    )


@app.get("/tutores", response_model=list[Tutor], operation_id="listartutores", tags=["Tutores"])
def listar_tutores():
    return listar_registros("tutores")


@app.get("/pets", response_model=list[Pet], operation_id="listarpets", tags=["Pets"])
def listar_pets():
    return listar_registros("pets")


@app.get(
    "/tutores/{id}",
    response_model=Tutor,
    operation_id="consultartutor",
    tags=["Tutores"],
    responses={404: {"description": "Tutor não encontrado"}},
)
def consultar_tutor(id: str):
    tutor = buscar_registro("tutores", id)
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado.")
    return tutor


@app.get(
    "/pets/{id}",
    response_model=Pet,
    operation_id="consultarpet",
    tags=["Pets"],
    responses={404: {"description": "Pet não encontrado"}},
)
def consultar_pet(id: str):
    pet = buscar_registro("pets", id)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado.")
    return pet


@app.post(
    "/tutores",
    response_model=Tutor,
    status_code=201,
    operation_id="criartutor",
    tags=["Tutores"],
)
def criar_tutor(tutor: TutorCadastro):
    return salvar_registro("tutores", tutor.model_dump())


@app.post(
    "/pets",
    response_model=Pet,
    status_code=201,
    operation_id="criarpet",
    tags=["Pets"],
    responses={404: {"description": "Tutor não encontrado"}},
)
def criar_pet(pet: PetCadastro):
    try:
        return salvar_registro("pets", pet.model_dump())
    except TutorNaoEncontrado as exc:
        raise HTTPException(status_code=404, detail="Tutor não encontrado.") from exc


@app.delete("/tutores/{id}", status_code=204, include_in_schema=False)
def remover_tutor(id: str):
    if not excluir_tutor(id):
        raise HTTPException(status_code=404, detail="Tutor não encontrado.")
    return Response(status_code=204)
