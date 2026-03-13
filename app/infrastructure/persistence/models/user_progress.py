# app/infrastructure/persistence/models/user_progress.py
# Este archivo pertenece a la capa de Infraestructura.
# Define el modelo de la tabla 'user_progress'.

from sqlalchemy import Column, Integer, ForeignKey, JSON
from ..database import Base

class UserProgressModel(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    completed_lessons = Column(JSON) # Almacenamos los IDs de las lecciones completadas como un JSON
