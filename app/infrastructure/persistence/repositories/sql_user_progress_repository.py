# app/infrastructure/persistence/repositories/sql_user_progress_repository.py
# Implementación del repositorio de progreso con SQLAlchemy

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ....domain.entities.user_progress import UserProgress
from ....domain.repositories.user_progress_repository import IUserProgressRepository
from ..models.user_progress import UserProgressModel
# Mappers necesarios

class SQLUserProgressRepository(IUserProgressRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_user_and_course(self, user_id: int, course_id: int) -> Optional[UserProgress]:
        stmt = select(UserProgressModel).where(
            UserProgressModel.user_id == user_id,
            UserProgressModel.course_id == course_id
        )
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()
        if model:
            # Mapper necesario
            progress = UserProgress(id=model.id, user_id=model.user_id, course_id=model.course_id)
            progress.completed_lessons = set(model.completed_lessons)
            return progress
        return None

    async def create(self, user_id: int, course_id: int) -> UserProgress:
        model = UserProgressModel(user_id=user_id, course_id=course_id, completed_lessons=[])
        self.session.add(model)
        await self.session.flush()
        # Mapper necesario
        return UserProgress(id=model.id, user_id=model.user_id, course_id=model.course_id)

    async def update(self, progress: UserProgress):
        stmt = select(UserProgressModel).where(UserProgressModel.id == progress.id)
        result = await self.session.execute(stmt)
        model = result.scalar_one()
        model.completed_lessons = list(progress.completed_lessons)
        await self.session.flush()
