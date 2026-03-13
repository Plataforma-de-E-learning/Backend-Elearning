# main.py
# Punto de entrada principal de la aplicación FastAPI.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.infrastructure.persistence.database import Base, engine
from app.infrastructure.api.routes import auth, courses

# Configurar lifespan event handler (reemplaza on_event)
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Crear tablas en la base de datos
    async with engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all) # Opcional: para limpiar la BD en cada inicio
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown: Aquí puedes agregar lógica de limpieza si es necesario

app = FastAPI(title="Plataforma de E-learning", lifespan=lifespan)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers de la API
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(courses.router, prefix="/courses", tags=["Courses"])

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la Plataforma de E-learning"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
