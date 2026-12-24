from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base

class Role(Base):
    __tablename__ = "roli"
    id_roli = Column(Integer, primary_key=True)
    rol = Column(String(255), nullable=False)
    users = relationship("User", back_populates="role")

class Status(Base):
    __tablename__ = "statusi"
    id_statusi = Column(Integer, primary_key=True)
    status = Column(String(50), nullable=False)
    zayavki = relationship("Zayavka", back_populates="status")

class User(Base):
    __tablename__ = "polzovateli"
    id_polzovateli = Column(Integer, primary_key=True)
    login = Column(String(50), unique=True, nullable=False)
    parol = Column(String(255), nullable=False)
    fio = Column(String(150), nullable=False)
    telefon = Column(String(20))
    pochta = Column(String(100), unique=True)
    roli_id = Column(Integer, ForeignKey("roli.id_roli"), nullable=False)
    role = relationship("Role", back_populates="users")
    zayavki = relationship("Zayavka", back_populates="user")

class Zayavka(Base):
    __tablename__ = "zayavki"
    id_zayavki = Column(Integer, primary_key=True)
    kurs = Column(String(150), nullable=False)
    data_nachala = Column(Date, nullable=False)
    sposob_oplaty = Column(String(50), nullable=False)
    status_id = Column(Integer, ForeignKey("statusi.id_statusi"), nullable=False)
    polzovateli_id = Column(Integer, ForeignKey("polzovateli.id_polzovateli"), nullable=False)
    otziv_id = Column(Integer, nullable=True)
    status = relationship("Status", back_populates="zayavki")
    user = relationship("User", back_populates="zayavki")

class Otziv(Base):
    __tablename__ = "otziv"
    id_otziv = Column(Integer, primary_key=True)
    koment = Column(Text, nullable=False)
    zvezda = Column(Integer, nullable=False)
