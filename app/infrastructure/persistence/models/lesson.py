# app/infrastructure/persistence/models/lesson.py
# Este archivo pertenece a la capa de Infraestructura.
# Define el modelo de la tabla 'lessons'.

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class LessonModel(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    video_url = Column(String)
    course_id = Column(Integer, ForeignKey("courses.id"))

    course = relationship("CourseModel", back_populates="lessons")
