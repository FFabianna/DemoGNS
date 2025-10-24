from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Importar routers
from .routers import users     # router usuarios
from .routers import items      # router para los ítems

# Cargar variables desde .env antes de usarlas
load_dotenv()

# Crear la aplicación FastAPI con el nombre desde el entorno (.env)
app = FastAPI(title=os.getenv("APP_NAME", "FastAPI CRUD Example"))

# --------------------------------------------------------
# Inclusión de routers (agrupación de endpoints)
# --------------------------------------------------------
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(items.router, prefix="/items", tags=["Items"])

# --------------------------------------------------------
# Endpoint raíz (GET /)
# --------------------------------------------------------
@app.get("/")
def root():
    """
    Endpoint principal de la API.
    Devuelve información básica sobre la aplicación y el entorno.
    """
    return {
        "message": "Welcome to the FastAPI CRUD Example!",
        "app": os.getenv("APP_NAME"),
        "env": os.getenv("APP_ENV"),
        "debug": os.getenv("DEBUG")
    }

    

