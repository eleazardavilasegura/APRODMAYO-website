# Importamos las bibliotecas necesarias
from flask import Flask, render_template, url_for  # Flask para crear la aplicación web
import os  # os para manejar rutas de archivos y directorios

# Obtenemos la ruta absoluta del directorio donde está este archivo
# Esto nos ayuda a referenciar archivos correctamente sin importar desde dónde se ejecute
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Creamos la aplicación Flask y configuramos la carpeta de archivos estáticos
app = Flask(__name__, static_folder='static')


def list_images(subfolder):
    """
    Esta función busca y lista todas las imágenes en una subcarpeta específica.
    
    Parámetros:
    - subfolder: Nombre de la subcarpeta dentro de static/img donde buscar
    
    Retorna:
    - Lista de rutas relativas a las imágenes encontradas
    """
    # Construimos la ruta completa a la carpeta
    folder = os.path.join(BASE_DIR, 'static', 'img', subfolder)
    
    # Si la carpeta no existe, retornamos lista vacía
    if not os.path.exists(folder):
        return []
    
    # Filtramos solo archivos (no carpetas) que sean imágenes
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f)) and 
             f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
    
    # Ordenamos los archivos alfabéticamente
    files.sort()
    
    # Construimos las rutas relativas para las imágenes
    return [f'img/{subfolder}/{f}' for f in files]


# Definimos la ruta principal ('/')
@app.route('/')
def home():
    """
    Función que maneja la página principal.
    Recopila las imágenes necesarias y renderiza la plantilla.
    """
    # Obtenemos las listas de imágenes para el slider y la galería
    portadas = list_images('FOTOS DE PORTADA')
    talleres = list_images('FOTOS TALLERES')
    
    # Verificamos si existe el logo
    logo = None
    logo_path = os.path.join(BASE_DIR, 'static', 'img', 'LOGO APRODMAYO.png')
    if os.path.exists(logo_path):
        logo = 'img/LOGO APRODMAYO.png'

    # Renderizamos la plantilla con todas las imágenes
    return render_template('index.html', portadas=portadas, talleres=talleres, logo=logo)


# Solo ejecutamos el servidor si este archivo es el principal
if __name__ == '__main__':
    app.run(debug=True)  # Modo debug para desarrollo