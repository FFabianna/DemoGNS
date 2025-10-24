# Imagen base oficial de Python
FROM python:3.11-slim

# Establecer el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar todos los archivos del proyecto dentro del contenedor
COPY . /app

# Instalar las dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Exponer el puerto de FastAPI
EXPOSE 8000

# Comando para ejecutar seed y luego iniciar la aplicación
CMD ["sh", "-c", "python /app/seed.py && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
