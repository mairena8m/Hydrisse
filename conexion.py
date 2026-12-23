import os
from dotenv import load_dotenv
from pymongo import MongoClient

# Carga las variables definidas en el archivo .env (solo entorno local).
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    raise RuntimeError(
        "No se ha definido MONGO_URI. Crea un archivo .env a partir de .env.example."
    )

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client["Pagina_Web"]

def obtener_conexion():
    return db
