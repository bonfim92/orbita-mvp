from sqlalchemy import Column, Integer
from sqlalchemy.orm import relationship

from model.base import Base

class Sala(Base):
    __tablename__ = "sala"

    numero = Column(Integer, primary_key=True)

    # a "lista de dicionários" do mapa: as cirurgias da sala, na ordem do mapa
    cirurgias = relationship("Cirurgia")

    def __init__(self, numero: int):

        """
            Cria uma instância da classe Sala.
        """

        self.numero = numero
