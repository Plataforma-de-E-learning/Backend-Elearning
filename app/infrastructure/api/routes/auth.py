# app/infrastructure/api/routes/auth.py
# Este archivo pertenece a la capa de Infraestructura.
# Define las rutas de la API para la autenticación de usuarios.

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta

from ..dependencies import get_db
from ...auth import jwt
from ...persistence.repositories.sql_user_repository import SQLUserRepository
from ..schemas.token import Token
from ..schemas.user import UserCreate
from ....domain.entities.user import User
from ..dependencies import get_current_user

router = APIRouter()

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    user_repo = SQLUserRepository(db)
    db_user = await user_repo.get_by_username(user_in.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    hashed_password = jwt.get_password_hash(user_in.password)
    user = User(id=None, username=user_in.username, email=user_in.email, hashed_password=hashed_password)
    
    created_user = await user_repo.create(user)
    await db.commit()
    
    return {"message": "User created successfully"}


@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    user_repo = SQLUserRepository(db)
    user = await user_repo.get_by_username(form_data.username)
    if not user or not jwt.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=jwt.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = jwt.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me")
async def read_me(current_user: User = Depends(get_current_user)):
    """Devuelve el usuario autenticado actual."""
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
    }
