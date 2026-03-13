# app/infrastructure/api/schemas/lesson.py
# Esquemas Pydantic para lecciones.

from pydantic import BaseModel

class LessonBase(BaseModel):
    title: str
    video_url: str

class LessonCreate(LessonBase):
    pass

class LessonSchema(LessonBase):
    id: int

    class Config:
        from_attributes = True
