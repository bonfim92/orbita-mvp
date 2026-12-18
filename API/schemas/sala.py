from model.sala import Sala
from schemas.cirurgia import CirurgiaViewSchema, apresenta_cirurgia
from pydantic import BaseModel
from typing import List


class SalaViewSchema(BaseModel):
    numero: int
    cirurgias: List[CirurgiaViewSchema] = []


def apresenta_sala(sala: Sala) -> SalaViewSchema:
    return SalaViewSchema(
        numero=sala.numero,
        cirurgias=[apresenta_cirurgia(c) for c in sala.cirurgias]

    )