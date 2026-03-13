# app/domain/value_objects/video_url.py
# Este archivo pertenece a la capa de Dominio.
# Define el Value Object 'VideoURL'. Los Value Objects son objetos sin identidad propia,
# definidos por sus atributos. Se utilizan para validar y encapsular reglas de negocio
# sobre datos simples, como en este caso, una URL de video.

import re
from pydantic import BaseModel, validator

class VideoURL(BaseModel):
    value: str

    @validator('value')
    def validate_url(cls, v):
        # Expresión regular simple para validar una URL de video (ej. YouTube)
        # En un caso real, esta validación sería más robusta.
        url_pattern = re.compile(
            r'^(https?://)?(www\.)?(youtube\.com|youtu\.?be)/.+$'
        )
        if not url_pattern.match(v):
            raise ValueError('URL de video no válida')
        return v

    def __str__(self):
        return self.value
