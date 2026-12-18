from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import os

# Importa os modelos
from model.base import Base
from model.sala import Sala
from model.cirurgia import Cirurgia

db_path = "database"   # relativo: rode o uvicorn de dentro da pasta API/

if not os.path.exists(db_path):
    os.makedirs(db_path)

db_url = f"sqlite:///{db_path}/orbita_v4.db"

engine = create_engine(db_url)
Session = sessionmaker(bind=engine)

Base.metadata.create_all(engine)

SALAS = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18]

with Session() as session:
    if session.query(Sala).count() == 0:
        for numero in SALAS:
            session.add(Sala(numero))
        session.commit()