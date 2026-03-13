# app/domain/entities/user.py
# Este archivo pertenece a la capa de Dominio.
# Define la entidad 'User', que representa a un usuario en el sistema.
# Es un agregado raíz.

from .base import BaseEntity

class User(BaseEntity[int]):
    username: str
    email: str
    hashed_password: str

    def __init__(self, id: int, username: str, email: str, hashed_password: str):
        self.id = id
        self.username = username
        self.email = email
        self.hashed_password = hashed_password
