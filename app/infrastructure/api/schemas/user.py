# app/infrastructure/api/schemas/user.py
# Este archivo pertenece a la capa de Infraestructura.
# Define los esquemas Pydantic para la entrada y salida de datos de la API
# relacionados con los usuarios.

from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserSchema(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True
