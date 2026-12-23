from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import os
import conexion as con
from bson import ObjectId

# uvicorn main:app --reload  

app = FastAPI()

# Montar carpeta estática
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return FileResponse(os.path.join(os.getcwd(), "index.html"))

db = con.obtener_conexion()

# Configurar CORS para permitir el acceso desde todos los orígenes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir todos los orígenes
    allow_credentials=True,
    allow_methods=["*"],  # Permitir todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permitir todos los encabezados
)

# Zonas de consultas de los productos

@app.get("/productos")
async def get_productos():
    try:
        # Con PyMongo usamos list() en lugar de await
        productos = list(db.Productos.find({}, {
            "_id": 0,
            "nombre": 1,
            "precio": 1,
            "des": 1,
            "url": 1
        }))
        
        # Mostrar en la consola del servidor
        print("📦 Productos cargados desde MongoDB:")
        for p in productos:
            print(p)

        return {"status": "success", "data": productos}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/combinacion1")
async def get_combinacion1():
    try:
        # IDs de los productos que quieres devolver
        ids_deseados = [
            ObjectId("68dfb434cb4f4f898dc71a2e"),  # Champú Arcilla Suave y Limón
            ObjectId("68dfb538cb4f4f898dc71a2f")   # Crema para Peinar Té Verde y Menta
        ]

        # Consulta solo esos productos
        productos = list(db.Productos.find(
            {"_id": {"$in": ids_deseados}},
            {
                "_id": 0,
                "nombre": 1,
                "precio": 1,
                "des": 1,
                "url": 1
            }
        ))

        print("📦 Productos combinacion1 cargados desde MongoDB:")
        for p in productos:
            print(p)

        return {"status": "success", "data": productos}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/combinacion2")
async def get_combinacion2():
    try:
        # IDs de los productos que quieres devolver
        ids_deseados = [
            ObjectId("68dfb697cb4f4f898dc71a30"),  # Champú Aceite de Argan
            ObjectId("68dfb70ecb4f4f898dc71a31"),  # Champú Aceite de Aloe vera
            ObjectId("68dfb770cb4f4f898dc71a32")   # Crema manteca de karite
        ]

        # Consulta solo esos productos
        productos = list(db.Productos.find(
            {"_id": {"$in": ids_deseados}},
            {
                "_id": 0,
                "nombre": 1,
                "precio": 1,
                "des": 1,
                "url": 1
            }
        ))

        print("📦 Productos combinacion2 cargados desde MongoDB:")
        for p in productos:
            print(p)

        return {"status": "success", "data": productos}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/combinacion3")
async def get_combinacion3():
    try:
        # IDs de los productos que quieres devolver
        ids_deseados = [
            ObjectId("68dfb7d7cb4f4f898dc71a33"),  # Champú Aceite de biotina o cafeina
            ObjectId("68dfb83dcb4f4f898dc71a34")  # Champú Aceite de queratinas o proteinas de trigo
        ]

        # Consulta solo esos productos
        productos = list(db.Productos.find(
            {"_id": {"$in": ids_deseados}},
            {
                "_id": 0,
                "nombre": 1,
                "precio": 1,
                "des": 1,
                "url": 1
            }
        ))

        print("📦 Productos combinacion3 cargados desde MongoDB:")
        for p in productos:
            print(p)

        return {"status": "success", "data": productos}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/combinacion4")
async def get_combinacion4():
    try:
        # IDs de los productos que quieres devolver
        ids_deseados = [
            ObjectId("68dfb8becb4f4f898dc71a35"),  # Champú Aceite de antioxidantes
            ObjectId("68dfb938cb4f4f898dc71a36")  # Champú Aceite de ceramidas
        ]

        # Consulta solo esos productos
        productos = list(db.Productos.find(
            {"_id": {"$in": ids_deseados}},
            {
                "_id": 0,
                "nombre": 1,
                "precio": 1,
                "des": 1,
                "url": 1
            }
        ))

        print("📦 Productos combinacion4 cargados desde MongoDB:")
        for p in productos:
            print(p)

        return {"status": "success", "data": productos}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))