from model.cirurgia import Cirurgia
from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional

class CirurgiaSchema(BaseModel):
    # sala_numero não fica aqui: ele vem pelo caminho da rota (POST /salas/{sala_numero}/cirurgias)
    # ordem também não: a API coloca a cirurgia no fim da fila do dia
    data: date = date.today()

    nome_paciente: str = "J.C.M."
    idade_paciente: int = 40

    procedimento: str = "Colecistectomia videolaparoscópica"
    anestesia: bool = False

    reserva_hemoderivados: bool = False
    reserva_uti: bool = False
    material_especifico: Optional[str] = "caixa básica de videocirurgia, pinças e suturas"
    requer_radiologia: bool = False

    observacoes: Optional[str] = "Paciente alérgico a látex"

class CirurgiaViewSchema(BaseModel):
    sala_numero: int
    id: int
    data: date

    nome_paciente: str
    idade_paciente: int

    procedimento: str 
    anestesia: bool

    reserva_hemoderivados: bool
    reserva_uti: bool
    material_especifico: Optional[str]
    requer_radiologia: bool
    
    observacoes: Optional[str]

    horario_inicio: Optional[datetime] = None
    horario_fim: Optional[datetime] = None


def apresenta_cirurgia(cirurgia: Cirurgia) -> CirurgiaViewSchema:
    return CirurgiaViewSchema(
        id=cirurgia.id,
        sala_numero=cirurgia.sala_numero,
        data=cirurgia.data,
        procedimento=cirurgia.procedimento,
        nome_paciente=cirurgia.nome_paciente,
        idade_paciente=cirurgia.idade_paciente,
        reserva_hemoderivados=cirurgia.reserva_hemoderivados,
        reserva_uti=cirurgia.reserva_uti,
        material_especifico=cirurgia.material_especifico,
        requer_radiologia=cirurgia.requer_radiologia,
        anestesia=cirurgia.anestesia,
        observacoes=cirurgia.observacoes,
        horario_inicio=cirurgia.horario_inicio,
        horario_fim=cirurgia.horario_fim
    )
