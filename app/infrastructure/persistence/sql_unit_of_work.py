# app/infrastructure/persistence/sql_unit_of_work.py
# Este archivo pertenece a la capa de Infraestructura.
# Implementa la Unidad de Trabajo (Unit of Work) para SQLAlchemy.
# Gestiona la sesión de la base de datos y proporciona acceso a los repositorios.

from sqlalchemy.ext.asyncio import AsyncSession
from ...application.services.unit_of_work import IUnitOfWork
from .database import AsyncSessionLocal
from .repositories.sql_user_repository import SQLUserRepository
from .repositories.sql_course_repository import SQLCourseRepository
from .repositories.sql_user_progress_repository import SQLUserProgressRepository

class SqlUnitOfWork(IUnitOfWork):
    def __init__(self):
        self.session_factory = AsyncSessionLocal

    async def __aenter__(self):
        self.session: AsyncSession = self.session_factory()
        self.users = SQLUserRepository(self.session)
        self.courses = SQLCourseRepository(self.session)
        self.user_progress = SQLUserProgressRepository(self.session)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            await self.rollback()
        await self.session.close()

    async def commit(self):
        await self.session.commit()

    async def rollback(self):
        await self.session.rollback()
