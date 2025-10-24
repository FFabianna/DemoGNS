from fastapi import FastAPI
from .routers import users
from dotenv import load_dotenv
import os

# 1️⃣ Cargar variables desde .env antes de usarlas
load_dotenv()

# 2️⃣ Crear la aplicación FastAPI con el nombre desde el entorno
app = FastAPI(title=os.getenv("APP_NAME", "FastAPI CRUD Example"))

# 3️⃣ Incluir las rutas
app.include_router(users.router)

# 4️⃣ Definir la ruta raíz
@app.get("/")
def root():
    return {
        "message": "Welcome to the FastAPI CRUD Example!",
        "app": os.getenv("APP_NAME"),
        "env": os.getenv("APP_ENV"),
        "debug": os.getenv("DEBUG")
    }

