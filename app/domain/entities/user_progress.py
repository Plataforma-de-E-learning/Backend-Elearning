# app/domain/entities/user_progress.py
# Este archivo pertenece a la capa de Dominio.
# Define la entidad 'UserProgress', que rastrea el progreso de un usuario en un curso.
# Contiene la lógica clave para el completado de lecciones.

from typing import Set
from .base import BaseEntity
from .lesson import Lesson
from ..exceptions.lesson_exceptions import LessonAlreadyCompletedError, LessonNotFoundError

class UserProgress(BaseEntity[int]):
    user_id: int
    course_id: int
    completed_lessons: Set[int]

    def __init__(self, id: int, user_id: int, course_id: int):
        self.id = id
        self.user_id = user_id
        self.course_id = course_id
        self.completed_lessons = set()

    def mark_lesson_as_completed(self, lesson: Lesson, course_lessons: Set[int]):
        """
        Marca una lección como completada.
        Aquí reside la lógica de dominio para el completado de una lección.
        """
        if lesson.id not in course_lessons:
            raise LessonNotFoundError("La lección no pertenece al curso actual.")

        if self.is_lesson_completed(lesson):
            raise LessonAlreadyCompletedError("La lección ya ha sido completada.")

        self.completed_lessons.add(lesson.id)

    def is_lesson_completed(self, lesson: Lesson) -> bool:
        """Verifica si una lección ya fue completada."""
        return lesson.id in self.completed_lessons

    def get_progress_percentage(self, total_lessons: int) -> float:
        """Calcula el porcentaje de progreso en el curso."""
        if total_lessons == 0:
            return 0.0
        return (len(self.completed_lessons) / total_lessons) * 100
