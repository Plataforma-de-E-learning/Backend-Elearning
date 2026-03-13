#!/usr/bin/env python3
"""
Script para rellenar la base de datos con cursos y lecciones de ejemplo.
Ejecutar: python seed.py
"""

import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.infrastructure.persistence.database import Base, DATABASE_URL
from app.infrastructure.persistence.models.course import CourseModel
from app.infrastructure.persistence.models.lesson import LessonModel
from app.infrastructure.persistence.models.user import UserModel
from app.infrastructure.auth.jwt import get_password_hash

async def seed_database():
    """Crea y rellena la base de datos con datos de ejemplo."""
    
    engine = create_async_engine(DATABASE_URL, echo=False)
    AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    # Crear todas las tablas
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)  # Limpiar tablas existentes
        await conn.run_sync(Base.metadata.create_all)
    
    # Sesión para agregar datos
    async with AsyncSessionLocal() as session:
        # Crear usuario de prueba
        test_user = UserModel(
            username="admin",
            email="admin@elearning.com",
            hashed_password=get_password_hash("admin123")
        )
        session.add(test_user)
        await session.flush()
        
        # Crear cursos de ejemplo
        courses_data = [
            {
                "title": "Python para Principiantes",
                "description": "Aprende Python desde cero. Cubriremos variables, funciones, loops y más. Perfecto para quienes nunca han programado.",
                "thumbnail_url": "https://images.pexels.com/photos/1181675/pexels-photo-1181675.jpeg",
                "lessons": [
                    {"title": "Introducción a Python", "video_url": "https://www.youtube.com/embed/kqtZrmDKwOc"},
                    {"title": "Variables y Tipos de Datos", "video_url": "https://www.youtube.com/embed/BnNgJbj7bS4"},
                    {"title": "Estructuras de Control", "video_url": "https://www.youtube.com/embed/1fYj3XwJ5Lc"},
                ]
            },
            {
                "title": "JavaScript Avanzado",
                "description": "Domina los conceptos avanzados de JavaScript: closures, promises, async/await y más. Ideal para desarrolladores intermedios.",
                "thumbnail_url": "https://images.pexels.com/photos/1181671/pexels-photo-1181671.jpeg",
                "lessons": [
                    {"title": "Closures y Scope", "video_url": "https://www.youtube.com/embed/vKJpN5FAeF4"},
                    {"title": "Promises y Async/Await", "video_url": "https://www.youtube.com/embed/WHvBc31QFga"},
                    {"title": "Programación Funcional", "video_url": "https://www.youtube.com/embed/BMUiFMZF7Z0"},
                ]
            },
            {
                "title": "React desde Cero",
                "description": "Conviértete en un experto en React. Aprende sobre componentes, hooks, state management y construcción de aplicaciones modernas.",
                "thumbnail_url": "https://images.pexels.com/photos/1181670/pexels-photo-1181670.jpeg",
                "lessons": [
                    {"title": "Componentes Funcionales", "video_url": "https://www.youtube.com/embed/6riDlRY0DH8"},
                    {"title": "Hooks en React", "video_url": "https://www.youtube.com/embed/VHz3hjXjMGc"},
                    {"title": "State Management", "video_url": "https://www.youtube.com/embed/VHz3hjXjMGc"},
                ]
            },
            {
                "title": "Bases de Datos SQL",
                "description": "Aprende SQL desde lo básico. Covers SELECT, INSERT, UPDATE, DELETE, JOINs y optimización de consultas.",
                "thumbnail_url": "https://images.pexels.com/photos/546819/pexels-photo-546819.jpeg",
                "lessons": [
                    {"title": "Introducción a SQL", "video_url": "https://www.youtube.com/embed/9Pzj7Aj25lw"},
                    {"title": "Consultas Avanzadas", "video_url": "https://www.youtube.com/embed/h0nxCDiD-fY"},
                    {"title": "Indexación y Rendimiento", "video_url": "https://www.youtube.com/embed/9Pzj7Aj25lw"},
                ]
            },
            {
                "title": "Docker y Containerización",
                "description": "Domina Docker. Aprende a crear, ejecutar y administrar contenedores para tus aplicaciones.",
                "thumbnail_url": "https://images.pexels.com/photos/1181263/pexels-photo-1181263.jpeg",
                "lessons": [
                    {"title": "¿Qué es Docker?", "video_url": "https://www.youtube.com/embed/fqMOX6JJhGo"},
                    {"title": "Creando tu primer contenedor", "video_url": "https://www.youtube.com/embed/aLipr7Z_MDc"},
                    {"title": "Docker Compose", "video_url": "https://www.youtube.com/embed/DM65_JyGxCo"},
                ]
            },
        ]
        
        for course_data in courses_data:
            course = CourseModel(
                title=course_data["title"],
                description=course_data["description"],
                thumbnail_url=course_data.get("thumbnail_url"),
                content=course_data.get("content"),
            )
            session.add(course)
            await session.flush()
            
            # Crear lecciones para cada curso
            for lesson_data in course_data["lessons"]:
                lesson = LessonModel(
                    title=lesson_data["title"],
                    video_url=lesson_data["video_url"],
                    course_id=course.id
                )
                session.add(lesson)
        
        # Guardar todos los cambios
        await session.commit()
        print("✅ Base de datos rellenada con éxito!")
        print(f"✅ Se crearon {len(courses_data)} cursos")
        print("✅ Usuario de prueba: admin / admin123")

if __name__ == "__main__":
    asyncio.run(seed_database())
