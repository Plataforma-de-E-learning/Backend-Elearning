# app/infrastructure/persistence/repositories/sql_user_repository.py
# Este archivo pertenece a la capa de Infraestructura.
# Implementa la interfaz IUserRepository utilizando SQLAlchemy para
# interactuar con la base de datos.

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ....domain.entities.user import User
from ....domain.repositories.user_repository import IUserRepository
from ..models.user import UserModel
from ....application.mappers.user_mapper import user_model_to_entity, user_entity_to_model

class SQLUserRepository(IUserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, user_id: int) -> Optional[User]:
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()
        return user_model_to_entity(model) if model else None

    async def get_by_username(self, username: str) -> Optional[User]:
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()
        return user_model_to_entity(model) if model else None

    async def create(self, user: User) -> User:
        db_user = UserModel(
            username=user.username,
            email=user.email,
            hashed_password=user.hashed_password
        )
        self.session.add(db_user)
        await self.session.flush()
        # No es necesario el refresh, y devolvemos la entidad de dominio directamente
        # para mantener la consistencia de la capa.
        user.id = db_user.id
        return user
