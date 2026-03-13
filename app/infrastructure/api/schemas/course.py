# app/infrastructure/api/schemas/course.py
# Esquemas Pydantic para cursos.

from pydantic import BaseModel, Field
from typing import List, Optional
from .lesson import LessonSchema

class CourseBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Título del curso")
    description: str = Field(..., min_length=1, description="Descripción del curso")
    thumbnail_url: Optional[str] = Field(
        None,
        description="URL de la imagen de portada del curso",
    )
    content: Optional[str] = Field(
        None,
        description="Contenido extendido del curso (texto largo)",
    )

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, min_length=1)
    thumbnail_url: Optional[str] = Field(None)
    content: Optional[str] = Field(None)

class CourseSchema(CourseBase):
    id: int
    lessons: List[LessonSchema] = []

    class Config:
        from_attributes = True
