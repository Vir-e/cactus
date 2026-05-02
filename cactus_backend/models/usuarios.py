from sqlalchemy import Column, Integer, String, DateTime, Boolean
from engine_db import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    nombre = Column(String)
    apellidos = Column(String)
    username = Column(String)
    email = Column(String)
    password = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    admin = Column(Boolean)
