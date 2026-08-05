# Mini Photoshop - Procesamiento de Imágenes (Python)

equipo: Sabrina soria y Danny Ramirez 

## Descripción

Mini Photoshop es una aplicación de consola desarrollada en Python para
realizar operaciones básicas de edición de imágenes utilizando
Programación Orientada a Objetos (POO).

El proyecto permite cargar una imagen, aplicar distintos filtros y
guardar el resultado. Además incorpora un modo de edición múltiple que
permite combinar varios filtros sobre una misma imagen.

## Características

-   Escala de grises
-   Rotación
-   Blur (desenfoque)
-   Ajuste de brillo
-   Ajuste de contraste
-   Espejo horizontal
-   Eliminación de fondo
-   Fondo borroso con sujeto nítido
-   Autoedición
-   Filtros simultáneos
-   Vista previa de cambios
-   Deshacer último filtro
-   Reset de imagen

## Estructura del proyecto

    TP_Fina_Procesamiento_Imagenes/
    │
    ├── core/
    │   ├── __init__.py
    │   ├── editor.py
    │   ├── filters.py
    │   ├── io_utils.py
    │   └── exceptions.py
    │
    ├── imagen original/
    ├── output/
    ├── test/
    ├── main.py
    └── README.md

## Arquitectura

### ImageEditor

Administra la imagen cargada, aplica filtros, guarda resultados y
permite restaurar la imagen original.

### Filtros

Cada filtro está implementado como una clase independiente con un método
`aplicar()`.

### MenuEditor

Controla el modo de filtros simultáneos, permitiendo aplicar varios
filtros consecutivos, visualizar resultados, deshacer cambios y
finalizar la edición.

## Modos de edición

### 1. Manual

Permite aplicar un único filtro sobre la imagen original. Después de
guardar el resultado, la imagen vuelve a su estado inicial.

### 2. Autoedición

Aplica automáticamente una combinación predefinida de filtros para
mejorar la imagen.

### 3. Filtros simultáneos

Permite crear una edición personalizada aplicando varios filtros
consecutivos. Incluye: - Vista previa. - Historial de cambios. -
Deshacer último filtro. - Cancelar edición. - Guardar resultado final.

## Tecnologías

-   Python 3
-   Pillow (PIL)
-   rembg

## Instalación

``` bash
pip install pillow rembg
```

## Ejecución

``` bash
python main.py
```

## Salida

Las imágenes editadas se almacenan automáticamente en la carpeta
`output/`.

## Autor

Danny Ramírez

Proyecto académico desarrollado para la asignatura de Procesamiento de
Imágenes, aplicando conceptos de Programación Orientada a Objetos.
