from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import date

from model import Session, Sala, Cirurgia
from schemas import SalaViewSchema, CirurgiaSchema, CirurgiaViewSchema, apresenta_cirurgia
from typing import List

app = FastAPI(title="Órbita API", version="4.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== Lista salas com cirurgias de hoje de cada sala =====
@app.get("/salas", response_model=List[SalaViewSchema])
def get_salas():
    """
        Lista todas as salas com as cirurgias agendadas para hoje.
    """

    hoje = date.today()

    with Session() as session:
        salas = session.query(Sala).all()

        resultado = []
        for sala in salas:
            cirurgias = session.query(Cirurgia).filter(
            Cirurgia.sala_numero == sala.numero,
            Cirurgia.data == hoje).order_by(
            Cirurgia.ordem).all()

            resultado.append(SalaViewSchema(
                numero=sala.numero,
                cirurgias=[apresenta_cirurgia(c) for c in cirurgias]
            ))
        return resultado

# ===== Adiciona cirurgia em uma sala =====
@app.post("/salas/{sala_numero}/cirurgias", response_model=CirurgiaViewSchema)
def adicionar_cirurgia(sala_numero: int, form: CirurgiaSchema):
    """
        Agenda uma cirurgia no mapa de uma sala.
    """

    with Session() as session:
        sala = session.query(Sala).filter(Sala.numero == sala_numero).first()
        if not sala:
            raise HTTPException(status_code=404, detail="Sala não encontrada")

        ultima = session.query(Cirurgia).filter(Cirurgia.sala_numero == sala_numero,Cirurgia.data == form.data).order_by(Cirurgia.ordem.desc()).first()
        if ultima:
            ordem = ultima.ordem + 1
        else:
            ordem = 1

        cirurgia = Cirurgia(
            sala_numero=sala_numero,
            data=form.data,
            ordem=ordem,

            nome_paciente=form.nome_paciente,
            idade_paciente=form.idade_paciente,

            procedimento=form.procedimento,
            anestesia=form.anestesia,

            reserva_hemoderivados=form.reserva_hemoderivados,
            reserva_uti=form.reserva_uti,
            material_especifico=form.material_especifico,
            requer_radiologia=form.requer_radiologia,
            
            observacoes=form.observacoes,
        )

        session.add(cirurgia)
        session.commit()

        return apresenta_cirurgia(cirurgia)

# ===== Mudança de ordem de cirurgias =====
@app.put("/cirurgias/{cirurgia_id}/subir", response_model=CirurgiaViewSchema)
def subir_cirurgia(cirurgia_id: int):
    """
        Sobe a cirurgia na ordem da sala.
    """
    with Session() as session:
        cirurgia = session.query(Cirurgia).filter(Cirurgia.id == cirurgia_id).first()
        if not cirurgia:
            raise HTTPException(status_code=404, detail="Cirurgia não encontrada")

        # se não existe uma cirurgia antes dela (já é a primeira), não há o que trocar
        anterior = session.query(Cirurgia).filter(
            Cirurgia.sala_numero == cirurgia.sala_numero,
            Cirurgia.data == cirurgia.data,
            Cirurgia.ordem == cirurgia.ordem - 1
        ).first()

        if not anterior:
            return apresenta_cirurgia(cirurgia)

        cirurgia.ordem, anterior.ordem = anterior.ordem, cirurgia.ordem
        session.commit()

        return apresenta_cirurgia(cirurgia)

@app.put("/cirurgias/{cirurgia_id}/descer", response_model=CirurgiaViewSchema)
def descer_cirurgia(cirurgia_id: int):
    """
        Desce a cirurgia na ordem da sala.
    """
    with Session() as session:
        cirurgia = session.query(Cirurgia).filter(Cirurgia.id == cirurgia_id).first()
        if not cirurgia:
            raise HTTPException(status_code=404, detail="Cirurgia não encontrada")

        # se não existe uma cirurgia depois dela (já é a última), não há o que trocar
        proxima = session.query(Cirurgia).filter(
            Cirurgia.sala_numero == cirurgia.sala_numero,
            Cirurgia.data == cirurgia.data,
            Cirurgia.ordem == cirurgia.ordem + 1
        ).first()

        if not proxima:
            return apresenta_cirurgia(cirurgia)

        cirurgia.ordem, proxima.ordem = proxima.ordem, cirurgia.ordem
        session.commit()

        return apresenta_cirurgia(cirurgia)

# ===== Remove uma cirurgia =====
@app.delete("/cirurgias/{cirurgia_id}")
def remover_cirurgia(cirurgia_id: int):
    """
        Remove a cirurgia e sobe uma posição as que vinham depois dela.
    """
    with Session() as session:
        cirurgia = session.query(Cirurgia).filter(Cirurgia.id == cirurgia_id).first()
        if not cirurgia:
            raise HTTPException(status_code=404, detail="Cirurgia não encontrada")

        # as que vinham depois sobem uma posição, para a fila não ficar com "buraco"
        seguintes = session.query(Cirurgia).filter(
            Cirurgia.sala_numero == cirurgia.sala_numero,
            Cirurgia.data == cirurgia.data,
            Cirurgia.ordem > cirurgia.ordem
        ).all()
        for c in seguintes:
            c.ordem = c.ordem - 1

        session.delete(cirurgia)
        session.commit()

        return {"mensagem": "Cirurgia removida", "id": cirurgia_id}