import os
from dotenv import load_dotenv

# Carga las variables que están guardadas en el archivo .env
load_dotenv()
class Config:
    MONGO_URI = os.getenv("MONGO_URI")          # dirección de conexión a MongoDB
    DB_NAME = os.getenv("DB_NAME", "manufactura-db")  # nombre de la base de datos
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-key")   # clave interna de Flask
    DEBUG = os.getenv("FLASK_DEBUG", "True") == "True"  