# app/domain/entities/base.py
# Este archivo pertenece a la capa de Dominio.
# Define una clase base para todas las entidades, estableciendo un identificador común.
# En DDD, las entidades son objetos con identidad propia que perdura en el tiempo.

from typing import Generic, TypeVar

T = TypeVar('T')

class BaseEntity(Generic[T]):
    id: T
