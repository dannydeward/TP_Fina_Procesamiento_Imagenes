import os
from core.editor import ImageEditor, MenuEditor, EditorMultiple
import sys
from core.filters import *

def mostrar_menu():
    print("\n--- MENU DE OPCIONES ---")
    print("1 - Escala de grises")
    print("2 - Rotar")
    print("3 - Blur")
    print("4 - Brillo")
    print("5 - Contraste")
    print("6 - Espejo")
    print("7 - Quitar fondo")
    print("8 - Fondo borroso")
    print("9 - Autoedición (IA)")
    print("10 - Reset")
    print("0 - Salir")


def guardar_resultado(editor, nombre_filtro):
    nombre = f"output/{nombre_filtro}.png"
    editor.save(nombre)
    print(f"Imagen guardada en: {nombre}")


def pedir_ruta_imagen():

    while True:

        ruta = input("\nIngrese la ruta completa de la imagen: ")

        ruta = ruta.strip().strip("\"'")
        ruta = os.path.normpath(ruta)

        if os.path.isfile(ruta):
            return ruta


def main():

    ruta = pedir_ruta_imagen()

    if not os.path.exists("output"):
        os.makedirs("output")

    editor = ImageEditor(ruta)

    # Menu


    while True:

        print("\nImagen cargada correctamente.")

        print("\n¿Modo de edición?")
        print("1 - Manual")
        print("2 - Autoedición (IA)")
        print("3 - Filtros simultáneos")
        print("0 - Salir")

        modo = input("Selecciona una opción: ")

        # Modo Manual
        

        if modo == "1":

            while True:

                mostrar_menu()

                opcion = input("Elige una opción: ")

                if opcion == "1":

                    editor.apply_grayscale()
                    guardar_resultado(editor, "Escala de Grises")
                    editor.reset()

                elif opcion == "2":

                    angulo = float(input("Ingrese ángulo ejemp:90: "))
                    editor.apply_rotate(angulo)
                    guardar_resultado(editor, "Rotar")
                    editor.reset()

                elif opcion == "3":

                    radio = float(input("Ingrese radio blur ayor a 0, ejemplo: 15: "))
                    editor.apply_blur(radio)
                    guardar_resultado(editor, "Blur")
                    editor.reset()

                elif opcion == "4":

                    factor = float(input("Ingrese factor brillo (entre 0 y1 oscurecen, mayor a 1 dan brillo): "))
                    editor.apply_brightness(factor)
                    guardar_resultado(editor, "Brillo")
                    editor.reset()

                elif opcion == "5":

                    factor = float(input("Ingrese factor contraste(entre 0 y1 gris sin contraste, mayor a 1 dan contraste : "))
                    editor.apply_contrast(factor)
                    guardar_resultado(editor, "Contraste")
                    editor.reset()

                elif opcion == "6":

                    editor.apply_mirror()
                    guardar_resultado(editor, "Espejo")
                    editor.reset()

                elif opcion == "7":

                    editor.apply_remove_background()
                    guardar_resultado(editor, "Quitar Fondo")
                    editor.reset()

                elif opcion == "8":

                    editor.apply_blurred_background()
                    guardar_resultado(editor, "Fondo Borroso")
                    editor.reset()

                elif opcion == "9":

                    editor.apply_autoedicion()
                    guardar_resultado(editor, "Autoedicion")
                    editor.reset()

                elif opcion == "10":

                    editor.reset()
                    print("Volviendo al menú principal...")
                    break

                elif opcion == "0":

                    return

                else:

                    print("Opción inválida.")

        
        # Modo Auto edicion (IA)
        

        elif modo == "2":

            editor.apply_autoedicion()
            guardar_resultado(editor, "IA")
            editor.reset()

        
        # Filtros simultaneos 
        

        elif modo == "3":

            menu = MenuEditor(editor)
            menu.aplicar_filtros_interactivo()

            guardar_resultado(editor, "EdicionPersonalizada")
            editor.reset()

        elif modo == "0":

            break

        else:

            print("Opción inválida.")


if __name__ == "__main__":
    main()






