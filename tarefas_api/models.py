from pydantic import BaseModel
from typing import Literal

Prioridade = Literal['baixa','media','alta']

class Tarefa(BaseModel):
    nome: str
    prioridade: Prioridade
    concluida: bool

class TarefaAtualizada(BaseModel):
    nome: str | None = None
    prioridade: Prioridade | None = None
    concluida: bool | None = None

class Usuario(BaseModel):
    nome: str
    idade: int

class UsuarioAtualizar(BaseModel):
    nome: str | None = None
    idade: int | None = None