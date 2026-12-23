import subprocess
import sys
import os
import time
import webbrowser
from tkinter import messagebox

# Obtener la ruta del directorio donde está este script
#current_dir = os.path.dirname(os.path.abspath(__file__))

# Cambiar al directorio del script
#os.chdir(current_dir)

def run_server():
    """Ejecuta el servidor Uvicorn en una nueva terminal."""
    if sys.platform == "win32":
        subprocess.run(["start", "cmd", "/k", "uvicorn main:app --reload"], shell=True)
        
        # Esperar unos segundos para que el servidor inicie antes de abrir el navegador
        time.sleep(5)

        # Abrir la página en el navegador
        webbrowser.open("http://127.0.0.1:8000")
        
if __name__ == "__main__":
    
    run_server()
