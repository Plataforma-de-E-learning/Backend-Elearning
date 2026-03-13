# app/infrastructure/persistence/database.py
# Este archivo pertenece a la capa de Infraestructura.
# Configura la conexión a la base de datos usando SQLAlchemy.
# Define el motor de la base de datos y la sesión que se utilizará
# en toda la aplicación para interactuar con la base de datos.

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
import os

DATABASE_URL = "sqlite+aiosqlite:///./elearning.db"  # Usando SQLite para simplicidad
DEBUG = os.getenv("DEBUG", "False") == "True"

engine = create_async_engine(DATABASE_URL, echo=DEBUG)
AsyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
    bind=engine,
    class_=AsyncSession,
)

Base = declarative_base()

async def get_db() -> AsyncSession:
    """Función de dependencia para obtener una sesión de base de datos."""
    async with AsyncSessionLocal() as session:
        yield session
