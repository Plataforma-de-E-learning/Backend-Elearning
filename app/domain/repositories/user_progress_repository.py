# app/domain/repositories/user_progress_repository.py
# Este archivo pertenece a la capa de Dominio.
# Define la interfaz del repositorio para la entidad UserProgress.

from abc import ABC, abstractmethod
from typing import Optional
from ..entities.user_progress import UserProgress

class IUserProgressRepository(ABC):
    @abstractmethod
    async def get_by_user_and_course(self, user_id: int, course_id: int) -> Optional[UserProgress]:
        pass

    @abstractmethod
    async def create(self, user_id: int, course_id: int) -> UserProgress:
        pass

    @abstractmethod
    async def update(self, progress: UserProgress):
        pass
