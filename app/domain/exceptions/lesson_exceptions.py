# app/domain/exceptions/lesson_exceptions.py
# Este archivo pertenece a la capa de Dominio.
# Define excepciones personalizadas que reflejan errores de negocio específicos.
# En DDD, es crucial que las excepciones del dominio sean explícitas y claras.

class LessonNotFoundError(Exception):
    """Excepción para cuando una lección no se encuentra en un curso."""
    pass

class LessonAlreadyCompletedError(Exception):
    """Excepción para cuando se intenta completar una lección que ya está completada."""
    pass
