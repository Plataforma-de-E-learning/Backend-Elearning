# app/domain/entities/lesson.py
# Este archivo pertenece a la capa de Dominio.
# Define la entidad 'Lesson', que forma parte del agregado 'Course'.
# Representa una lección individual dentro de un curso.

from .base import BaseEntity
from ..value_objects.video_url import VideoURL

class Lesson(BaseEntity[int]):
    title: str
    video_url: VideoURL

    def __init__(self, id: int, title: str, video_url: str):
        self.id = id
        self.title = title
        self.video_url = VideoURL(video_url)
