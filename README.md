# Hydrisse – Aplicación web de cuidado capilar

Hydrisse es una aplicación web orientada al cuidado capilar que permite consultar productos, conocer diferentes tratamientos y obtener recomendaciones personalizadas según las características y necesidades del cabello.

El proyecto se ha desarrollado utilizando herramientas de Inteligencia Artificial como apoyo al proceso de programación, implementación de funcionalidades y resolución de errores.

## Funcionalidades

- **Catálogo de productos:** consulta de productos capilares disponibles.
- **Tratamientos personalizados:** información sobre diferentes tratamientos según el tipo de cabello.
- **Cuestionario capilar:** formulario para identificar las necesidades del usuario.
- **Recomendación de productos:** sugerencias basadas en las respuestas del cuestionario.
- **Cesta de compra:** incorporación y gestión de productos seleccionados.
- **Simulación de compra:** flujo de compra de demostración.

## Tecnologías utilizadas

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- FastAPI
- API REST

### Base de datos
- MongoDB Atlas

### Herramientas de desarrollo
- Git y GitHub
- Visual Studio Code
- Claude / Claude Code
- ChatGPT / Codex

## Estructura del proyecto

```text
Hydrisse/
├── static/              # Imágenes y recursos estáticos
├── index.html           # Interfaz principal
├── main.py              # Backend y endpoints
├── app.py               # Ejecución de la aplicación
├── conexion.py          # Conexión con MongoDB
├── requirements.txt     # Dependencias de Python
├── .env.example         # Plantilla de configuración
├── .gitignore           # Archivos excluidos de Git
└── README.md            # Documentación
```

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/mairena8m/Hydrisse.git
cd Hydrisse
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

Activarlo en Windows:

```powershell
.\.venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Crear un archivo `.env` en la raíz del proyecto, tomando como referencia `.env.example`.

Añadir la cadena de conexión de MongoDB Atlas:

```env
MONGO_URI=tu_cadena_de_conexion
```

Es necesario disponer de una base de datos MongoDB Atlas configurada con las colecciones y datos utilizados por la aplicación.

### 5. Ejecutar la aplicación

```bash
uvicorn main:app --reload
```

Abrir en el navegador:

```text
http://127.0.0.1:8000
```

La documentación interactiva de la API está disponible en:

```text
http://127.0.0.1:8000/docs
```

## Desarrollo asistido por Inteligencia Artificial

Durante el desarrollo se utilizaron herramientas de IA como apoyo para:

- Implementar funcionalidades del frontend y backend.
- Desarrollar e integrar endpoints de la API REST.
- Conectar la aplicación con MongoDB Atlas.
- Identificar y corregir errores.
- Revisar y mejorar el código generado.

El desarrollo se realizó de forma iterativa, comprobando el funcionamiento de las funcionalidades y la integración entre los distintos componentes.

## Estado del proyecto

Proyecto académico desarrollado con asistencia de Inteligencia Artificial y ejecutado en entorno local.

## Autor

**José Manuel Camacho Mairena**

GitHub: https://github.com/mairena8m
