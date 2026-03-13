# app/domain/repositories/user_repository.py
# Este archivo pertenece a la capa de Dominio.
# Define la interfaz del repositorio para la entidad User.
# Es una abstracción que desacopla el dominio de los detalles de persistencia.

from abc import ABC, abstractmethod
from typing import Optional
from ..entities.user import User

class IUserRepository(ABC):
    @abstractmethod
    async def get_by_id(self, user_id: int) -> Optional[User]:
        pass

    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[User]:
        pass

    @abstractmethod
    async def create(self, user: User) -> User:
        pass
