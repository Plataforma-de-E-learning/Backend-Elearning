# app/infrastructure/persistence/repositories/sql_course_repository.py
# Implementación del repositorio de cursos con SQLAlchemy

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ....domain.entities.course import Course
from ....domain.repositories.course_repository import ICourseRepository
from ..models.course import CourseModel
# Mappers necesarios
# from ....application.mappers.course_mapper import course_model_to_entity

class SQLCourseRepository(ICourseRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, course_id: int) -> Optional[Course]:
        # Esta implementación es simplificada. Un mapeo real sería más complejo.
        stmt = select(CourseModel).where(CourseModel.id == course_id)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()
        if model:
            # Aquí se necesitaría un mapper para convertir CourseModel a Course
            return Course(id=model.id, title=model.title, description=model.description)
        return None
