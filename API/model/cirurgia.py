from datetime import date

from sqlalchemy import Boolean, Column, Date, DateTime, ForeignKey, Integer, String

from model.base import Base


class Cirurgia(Base):
    __tablename__ = "cirurgia"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # em qual mapa ela está: sala + dia
    sala_numero = Column(Integer, ForeignKey("sala.numero"), nullable=False)
    data = Column(Date, nullable=False)  # dia do mapa cirúrgico
    ordem = Column(Integer, nullable=True)  # posição no mapa do dia, opcional

    # informações do paciente
    nome_paciente = Column(String, nullable=False)
    idade_paciente = Column(Integer, nullable=False)
    
    # informações do ciclo de cuidado
    procedimento = Column(String, nullable=False)
    anestesia = Column(Boolean, nullable=False)
    reserva_hemoderivados = Column(Boolean, nullable=False)
    reserva_uti = Column(Boolean, nullable=False)  # pós-operatório em UPO
    material_especifico = Column(String, nullable=True)  # vazio = nenhum
    requer_radiologia = Column(Boolean, nullable=False)
   
    observacoes = Column(String, nullable=True)  # observações adicionais, se houver

    # estado
    horario_inicio = Column(DateTime, nullable=True)
    horario_fim = Column(DateTime, nullable=True)

    def __init__(self, 
                 sala_numero: int, 
                 data: date,
                 ordem: int,

                 nome_paciente: str,
                 idade_paciente: int,

                 procedimento: str,
                 anestesia: bool = True,

                 reserva_hemoderivados: bool = False,
                 reserva_uti: bool = False,
                 material_especifico: str = None,
                 requer_radiologia: bool = False,

                 observacoes: str = None):

        """
            Cria uma instância da classe Cirurgia
        """
        self.sala_numero = sala_numero
        self.data = data
        self.ordem = ordem
        self.nome_paciente = nome_paciente
        self.idade_paciente = idade_paciente
        self.procedimento = procedimento
        self.anestesia = anestesia
        self.reserva_hemoderivados = reserva_hemoderivados
        self.reserva_uti = reserva_uti
        self.material_especifico = material_especifico
        self.requer_radiologia = requer_radiologia
        self.observacoes = observacoes
