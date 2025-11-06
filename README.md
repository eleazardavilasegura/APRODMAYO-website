# APRODMAYO - Sitio Web Oficial

## Descripción
Sitio web oficial de APRODMAYO (Asociación Protectora de los Derechos de la Mujer - MAYO), una organización dedicada a los derechos de las mujeres y el desarrollo comunitario.

## Características
- Diseño moderno y responsivo
- Paleta de colores institucional (#8b2683 y #229e1d)
- Tipografía profesional con Google Fonts
- Interfaz intuitiva y accesible
- Galería de imágenes dinámica

## Tecnologías
- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Tipografías**: Playfair Display, Montserrat, Inter, Poppins
- **Iconos**: Font Awesome

## Estructura del Proyecto
```
APRODMAYO/
├── app.py              # Aplicación Flask principal
├── requirements.txt    # Dependencias del proyecto
├── templates/
│   └── index.html     # Template principal
├── static/
│   └── img/           # Imágenes del sitio
├── img/               # Imágenes adicionales
└── env/               # Entorno virtual
```

## Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Si tienes el proyecto comprimido, descomprímelo
   # Si está en un repositorio, clónalo
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv env
   ```

3. **Activar entorno virtual**
   
   En Windows:
   ```cmd
   env\Scripts\activate
   ```
   
   En Linux/Mac:
   ```bash
   source env/bin/activate
   ```

4. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ejecutar la aplicación**
   ```bash
   python app.py
   ```

6. **Acceder al sitio**
   - Abrir navegador en: `http://127.0.0.1:5000`

## Desarrollo

### Estructura de Archivos
- `app.py`: Contiene la lógica del servidor Flask
- `templates/index.html`: Template principal con toda la estructura HTML y CSS
- `static/img/`: Directorio para imágenes estáticas
- `img/`: Directorio adicional de imágenes organizadas por categorías

### Paleta de Colores
- **Púrpura Principal**: #8b2683
- **Verde Vibrante**: #229e1d
- **Verde Claro**: #e8f5e8
- **Púrpura Claro**: #c487be
- **Texto**: #2c2c2c
- **Fondo Claro**: #f8fef8

### Fuentes
- **Títulos**: Playfair Display
- **Subtítulos**: Montserrat
- **Texto**: Inter
- **Acentos**: Poppins

## Funcionalidades

### Secciones del Sitio
1. **Inicio**: Presentación principal con imagen de fondo
2. **¿Quiénes Somos?**: Información sobre la organización
3. **Talleres**: Programas y actividades educativas
4. **Valores**: Principios institucionales
5. **Nuestro Equipo**: Presentación del equipo directivo
6. **Galería**: Imágenes de actividades y eventos
7. **Únete a Nuestra Causa**: Llamada a la acción

### Características Técnicas
- Diseño completamente responsivo
- Navegación fija con efectos de hover
- Animaciones CSS suaves
- Optimización para diferentes dispositivos
- Carga dinámica de imágenes desde el servidor

## Mantenimiento

### Agregar Nuevas Imágenes
1. Subir imágenes a las carpetas correspondientes en `static/img/`
2. La aplicación Flask detectará automáticamente las nuevas imágenes
3. No requiere reiniciar el servidor

### Modificar Estilos
- Los estilos CSS están embebidos en `templates/index.html`
- Utilizar las variables CSS definidas en `:root` para mantener consistencia

### Actualizar Contenido
- Modificar el contenido HTML en `templates/index.html`
- Mantener la estructura semántica existente

## Seguridad
- Sin JavaScript externo no confiable
- Validación de rutas de archivos
- Manejo seguro de errores
- Headers de seguridad básicos

## Rendimiento
- CSS optimizado con variables personalizadas
- Imágenes servidas directamente por Flask
- Código minificado cuando sea posible
- Carga eficiente de fuentes de Google

## Desarrollador
Desarrollado por [Eleazar Dávila Segura](https://github.com/eleazardavilasegura)

## Soporte
Para soporte técnico o consultas sobre el desarrollo del sitio, contactar al equipo de desarrollo.

## Licencia
© 2025 APRODMAYO - Todos los derechos reservados