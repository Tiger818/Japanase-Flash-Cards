# Flash Cards - Aplicación de Aprendizaje de Japonés

> **Nota sobre la documentación**: Esta documentación fue generada por GitHub Copilot (IA) para propósitos de documentación técnica.

## Sobre el Proyecto

Este proyecto fue desarrollado completamente a mano, sin el uso de inteligencia artificial para la generación de código. La única asistencia de IA utilizada fue para consultar la documentación de Tkinter durante el desarrollo y otros aspectos minimos.

El proyecto fue creado como parte del curso "100 Days of Code: The Complete Python Pro Bootcamp", específicamente para el Día 31, que se centra en la creación de una aplicación de flashcards. Se tomó la iniciativa de personalizar y expandir el proyecto original para crear una herramienta de aprendizaje del idioma japonés.

### Desarrollo Manual
- Todo el código fue escrito manualmente
- La lógica y estructura fueron diseñadas desde cero
- La implementación de la interfaz gráfica fue realizada línea por línea
- Solo se consultó la documentación de Tkinter (con ayuda de IA) para referencia

Una aplicación de tarjetas de memoria (flashcards) para aprender palabras en japonés, desarrollada con Python y Tkinter.

## Características

- Interfaz gráfica intuitiva con tarjetas interactivas
- Muestra palabras en kanji, hiragana y romaji
- Sistema de seguimiento de palabras aprendidas
- Modo de juego aleatorio o secuencial
- Diseño responsive con fuentes dinámicas
- Soporte para múltiples idiomas (actualmente japonés-inglés)

## Estructura del Proyecto

```
├── main.py           # Punto de entrada de la aplicación
├── config.py         # Configuraciones globales (colores, fuentes, etc.)
├── logic.py          # Lógica del juego y manejo de datos
├── ui.py             # Interfaz de usuario con Tkinter
├── controller.py     # Controlador del juego (patrón MVC)
├── image_utilities.py # Utilidades para manejo de imágenes
├── japanese.csv      # Base de datos de palabras
└── assets/          
    └── images/       # Recursos gráficos
        ├── correct.png
        ├── remove.png
        └── undo.png
```

## Componentes Principales

### GameController (controller.py)
- Maneja la lógica del juego y la interacción entre la UI y los datos
- Gestiona eventos de botones y estados de la tarjeta
- Mantiene el conteo de palabras aprendidas

### Ui (ui.py)
- Implementa la interfaz gráfica con Tkinter
- Crea y gestiona los componentes visuales
- Maneja la visualización de tarjetas y botones

### Deck y Word (logic.py)
- `Deck`: Gestiona la colección de tarjetas y su orden
- `Word`: Representa una palabra con sus propiedades (kanji, hiragana, etc.)
- Maneja la carga y procesamiento de datos desde el CSV

### ViewState (controller.py)
- Controla el estado visual de las tarjetas
- Maneja la transición entre caras de la tarjeta
- Ajusta dinámicamente el tamaño de fuente según el contenido

## Configuración (config.py)

```python
# Colores
COLOR1 = "#E2A16F"  # Color principal
COLOR2 = "#FFF0DD"  # Color de fondo
COLOR3 = "#D1D3D4"  # Color auxiliar
COLOR4 = "#86B0BD"  # Color secundario

# Configuración del juego
WORDS_BY_ROUND = 25  # Palabras por ronda
GAME_MODE = "Random"  # Modo de juego ("Random" o "Upper")

# Fuentes
# Se configuran dinámicamente al iniciar la aplicación
```

## Uso

1. Ejecutar la aplicación:
```bash
python main.py
```

2. Interactuar con las tarjetas:
   - Botón verde (✓): Marcar palabra como aprendida
   - Botón rojo (×): Saltar palabra
   - Botón de giro (↺): Voltear tarjeta

3. Seguimiento:
   - Contador superior: Progreso actual (N/25)
   - Contador inferior: Palabras aprendidas

## Base de Datos

El archivo `japanese.csv` contiene:
- Frecuencia de uso
- Kanji
- Traducción al inglés
- Hiragana
- Romaji

## Requisitos

- Python 3.x
- Tkinter
- Pandas
- PIL (Python Imaging Library)

## Diseño

El proyecto sigue el patrón MVC (Modelo-Vista-Controlador):
- **Modelo**: `logic.py` (manejo de datos)
- **Vista**: `ui.py` (interfaz gráfica)
- **Controlador**: `controller.py` (lógica de control)

## Notas de Implementación

- Uso de clases para encapsular funcionalidad
- Manejo dinámico de fuentes según contenido
- Sistema de eventos para interacción
- Carga eficiente de imágenes con PIL
- Gestión de estados para control de flujo