# app/infrastructure/persistence/models/course.py
# Este archivo pertenece a la capa de Infraestructura.
# Define el modelo de la tabla 'courses' y la relación con 'lessons'.

from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from ..database import Base

class CourseModel(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    thumbnail_url = Column(String, nullable=True)
    content = Column(Text, nullable=True)
    
    lessons = relationship("LessonModel", back_populates="course")
