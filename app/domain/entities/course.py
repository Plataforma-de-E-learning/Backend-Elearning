# app/domain/entities/course.py
# Este archivo pertenece a la capa de Dominio.
# Define la entidad 'Course', que es un agregado raíz en nuestro dominio.
# Contiene la lógica de negocio y las reglas de invariancia para los cursos.

from typing import List
from .base import BaseEntity
from .lesson import Lesson

class Course(BaseEntity[int]):
    title: str
    description: str
    lessons: List[Lesson]

    def __init__(self, id: int, title: str, description: str):
        self.id = id
        self.title = title
        self.description = description
        self.lessons = []

    def add_lesson(self, lesson: Lesson):
        """Agrega una lección al curso."""
        self.lessons.append(lesson)
