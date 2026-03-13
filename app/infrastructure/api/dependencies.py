# app/infrastructure/api/dependencies.py
# Este archivo pertenece a la capa de Infraestructura.
# Define dependencias de FastAPI que se pueden inyectar en las rutas.

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from ...domain.entities.user import User
from ..persistence.database import get_db
from ..auth import jwt
from ..persistence.repositories.sql_user_repository import SQLUserRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    username = jwt.decode_access_token(token)
    if username is None:
        raise credentials_exception
    
    user_repo = SQLUserRepository(db)
    user = await user_repo.get_by_username(username)
    if user is None:
        raise credentials_exception
    return user
