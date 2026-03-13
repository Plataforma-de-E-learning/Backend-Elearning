# app/application/services/unit_of_work.py
# Este archivo pertenece a la capa de Aplicación.
# Define la interfaz para la Unidad de Trabajo (Unit of Work).
# Este patrón agrupa una serie de operaciones en una única transacción,
# asegurando la consistencia de los datos.

from abc import ABC, abstractmethod
from ...domain.repositories.user_repository import IUserRepository
from ...domain.repositories.course_repository import ICourseRepository
from ...domain.repositories.user_progress_repository import IUserProgressRepository

class IUnitOfWork(ABC):
    users: IUserRepository
    courses: ICourseRepository
    user_progress: IUserProgressRepository

    @abstractmethod
    async def __aenter__(self):
        pass

    @abstractmethod
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

    @abstractmethod
    async def commit(self):
        pass

    @abstractmethod
    async def rollback(self):
        pass
