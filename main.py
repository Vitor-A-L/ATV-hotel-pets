import logging
from json import JSONDecodeError

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from database import buscar_registro, listar_registros


app = FastAPI(title="API do Hotel de Pets")


class Tutor(BaseModel):
    id: str | int
    nome: str
    telefone: str


class Pet(BaseModel):
    id: str | int
    nome: str
    especie: str
    tutorId: str | int | None = None


@app.exception_handler(OSError)
@app.exception_handler(JSONDecodeError)
def erro_de_banco(_request: Request, exc: Exception):
    logging.getLogger("uvicorn.error").error("Erro ao ler db.json: %s", exc)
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
