# app/application/mappers/user_mapper.py
# Este archivo pertenece a la capa de Aplicación.
# Contiene funciones para mapear entre la entidad de dominio 'User'
# y el modelo de persistencia 'UserModel'. Esto es crucial para mantener
# el dominio desacoplado de la infraestructura.

from ...domain.entities.user import User
from ...infrastructure.persistence.models.user import UserModel

def user_model_to_entity(model: UserModel) -> User:
    return User(
        id=model.id,
        username=model.username,
        email=model.email,
        hashed_password=model.hashed_password
    )

def user_entity_to_model(entity: User) -> UserModel:
    return UserModel(
        id=entity.id,
        username=entity.username,
        email=entity.email,
        hashed_password=entity.hashed_password
    )
