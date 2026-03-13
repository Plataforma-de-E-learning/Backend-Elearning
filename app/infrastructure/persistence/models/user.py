# app/infrastructure/persistence/models/user.py
# Este archivo pertenece a la capa de Infraestructura.
# Define el modelo de la tabla 'users' usando SQLAlchemy.
# Este modelo se mapea a la base de datos y es utilizado por los repositorios
# para persistir y recuperar datos de la entidad de dominio 'User'.

from sqlalchemy import Column, Integer, String
from ..database import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
