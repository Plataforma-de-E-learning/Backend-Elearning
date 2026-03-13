# app/domain/repositories/course_repository.py
# Este archivo pertenece a la capa de Dominio.
# Define la interfaz del repositorio para la entidad Course.

from abc import ABC, abstractmethod
from typing import Optional
from ..entities.course import Course

class ICourseRepository(ABC):
    @abstractmethod
    async def get_by_id(self, course_id: int) -> Optional[Course]:
        pass
