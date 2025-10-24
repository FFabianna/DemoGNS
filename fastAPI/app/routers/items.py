"""
Módulo: items.py
Descripción:
-------------
Define las rutas relacionadas con la gestión de ítems para la API REST.
Incluye endpoints para crear, listar y consultar ítems por ID.

Tecnologías utilizadas:
- FastAPI: Framework para construir APIs rápidas y eficientes.
- Pydantic: Para validación y tipado de datos mediante modelos.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

# --------------------------------------------------------
# Configuración del enrutador (Router)
# --------------------------------------------------------
# APIRouter permite agrupar rutas relacionadas en un mismo módulo,
# facilitando la modularización del código.
router = APIRouter()

# --------------------------------------------------------
# Modelo de datos (Pydantic)
# --------------------------------------------------------
# Define la estructura esperada de los objetos "Item".
# FastAPI usará este modelo para validar automáticamente los datos
# recibidos en las solicitudes HTTP.
class Item(BaseModel):
    id: int
    nombre: str
    precio: float
    descripcion: str | None = None  # Campo opcional

# --------------------------------------------------------
# Base de datos temporal (en memoria)
# --------------------------------------------------------
# En un entorno real, esta lista se reemplazaría por una base de datos
# como MongoDB, PostgreSQL, etc.
items_db = []

# --------------------------------------------------------
# Endpoint: Crear un nuevo item (POST)
# --------------------------------------------------------
@router.post("/items")
def crear_item(item: Item):
    """
    Crea un nuevo ítem y lo almacena en la base de datos temporal.

    Parámetros:
    -----------
    item : Item
        Objeto JSON con los campos id, nombre, precio y descripción.

    Retorna:
    --------
    dict : Mensaje de confirmación y el ítem creado.
    """
    items_db.append(item)
    return {"mensaje": "Item creado exitosamente", "item": item}

# --------------------------------------------------------
# Endpoint: Obtener todos los items (GET)
# --------------------------------------------------------
@router.get("/items")
def obtener_items():
    """
    Retorna la lista completa de ítems almacenados.

    Retorna:
    --------
    list : Lista de objetos Item existentes.
    """
    return items_db

# --------------------------------------------------------
# Endpoint: Obtener un item por su ID (GET)
# --------------------------------------------------------
@router.get("/items/{item_id}")
def obtener_item_por_id(item_id: int):
    """
    Busca un ítem específico según su ID.

    Parámetros:
    -----------
    item_id : int
        Identificador único del ítem a buscar.

    Retorna:
    --------
    Item : El ítem correspondiente al ID solicitado.

    Excepciones:
    ------------
    HTTPException(404) : Si el ítem no existe en la base de datos.
    """
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item no encontrado")
