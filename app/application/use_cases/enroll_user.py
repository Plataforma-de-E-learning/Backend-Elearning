# app/application/use_cases/enroll_user.py
# Este archivo pertenece a la capa de Aplicación.
# Define un caso de uso específico: inscribir un usuario a un curso.
# Los casos de uso orquestan la lógica del dominio, pero no la contienen.
# Dependen de abstracciones (repositorios) para la persistencia, que se inyectan
# desde la capa de infraestructura.

from ...domain.entities.user import User
from ...domain.entities.course import Course
from ...domain.repositories.user_progress_repository import IUserProgressRepository
from ..services.unit_of_work import IUnitOfWork

class EnrollUserUseCase:
    def __init__(self, uow: IUnitOfWork):
        self.uow = uow

    async def execute(self, user_id: int, course_id: int):
        async with self.uow:
            # Lógica para verificar si el usuario y el curso existen
            user = await self.uow.users.get_by_id(user_id)
            if not user:
                raise ValueError("Usuario no encontrado")

            course = await self.uow.courses.get_by_id(course_id)
            if not course:
                raise ValueError("Curso no encontrado")

            # Lógica para crear el progreso del usuario
            progress = await self.uow.user_progress.get_by_user_and_course(user_id, course_id)
            if progress:
                raise ValueError("El usuario ya está inscrito en este curso")

            await self.uow.user_progress.create(user_id, course_id)
            await self.uow.commit()
