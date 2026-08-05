#en este archivo van la aplicaicon de todas las funciones que vamos ausar  definidas una a una 

from core.io_utils import load_image, save_image
from core.filters import (Brillo,Contraste, AutoEdicion, Rotar,FlipHorizontal, BlancoNegro,Blur,
    FondoBorroso,QuitarFondo)
from core.exceptions import NoImageLoadedError, InvalidParameterError


class ImageEditor:# aqui inci ala clase editor , donde recibe la imagen original y aplica la formula segun lo planteado 
    def __init__(self, path=None):
        self.original_image = None
        self.image = None

        if path is not None:
            self.load(path)

    def load(self, path):
        self.original_image = load_image(path)
        self.image = self.original_image.copy()
        return self

    def reset(self):
        if self.original_image is None:
            raise NoImageLoadedError()

        self.image = self.original_image.copy()
        return self

    def apply_grayscale(self):
        if self.image is None:
            raise NoImageLoadedError()

        filtro = BlancoNegro()
        self.image = filtro.aplicar(self.image)
        return self

    def apply_rotate(self, angle):
        if self.image is None:
            raise NoImageLoadedError()

        if not isinstance(angle, (int, float)):
            raise InvalidParameterError("El ángulo debe ser un número.")

        filtro = Rotar(angle)
        self.image = filtro.aplicar(self.image)

    def apply_blur(self, radius=5):
        if self.image is None:
            raise NoImageLoadedError()

        if radius < 0:
            raise InvalidParameterError("El radio del blur no puede ser negativo.")

        filtro = Blur(radius)
        self.image = filtro.aplicar(self.image)

    def apply_brightness(self, factor):
        if self.image is None:
            raise NoImageLoadedError()

        if factor <= 0:
            raise InvalidParameterError("El brillo debe ser mayor que 0.")

        filtro = Brillo(factor)
        self.image = filtro.aplicar(self.image)

    def apply_contrast(self, factor):
        if self.image is None:
            raise NoImageLoadedError()

        if factor <= 0:
            raise InvalidParameterError("El contraste debe ser mayor que 0.")

        filtro = Contraste(factor)
        self.image = filtro.aplicar(self.image)

    def apply_mirror(self):
        if self.image is None:
            raise NoImageLoadedError()

        filtro = FlipHorizontal()
        self.image = filtro.aplicar(self.image)

    def apply_remove_background(self):
        if self.image is None:
            raise NoImageLoadedError()

        filtro = QuitarFondo()
        self.image = filtro.aplicar(self.image)

    def apply_blurred_background(self):
        if self.image is None:
            raise NoImageLoadedError()

        filtro = FondoBorroso()
        self.image = filtro.aplicar(self.image)

    def save(self, output_path, format=None):
        if self.image is None:
            raise NoImageLoadedError()

        save_image(self.image, output_path, format)
        return self

    def apply_autoedicion(self):
        if self.image is None:
            raise NoImageLoadedError()

        filtro = AutoEdicion()
        self.image = filtro.aplicar(self.image)

def apply_filters(self, filtros):

    if self.image is None:
        raise NoImageLoadedError()

    for filtro in filtros:
        self.image = filtro.aplicar(self.image)

    return self

class EditorMultiple:

    def __init__(self, editor):
        self.editor = editor

    def aplicar(self, filtros):

        img = self.editor.image
        print("DEBUG filtros:", filtros)
        for f in filtros:
            img = f.aplicar(img)

        self.editor.image = img


class MenuEditor:

    def __init__(self, editor):
        self.editor = editor


    def crear_filtro(self, opcion):

        if opcion == "1":
            return BlancoNegro()

        elif opcion == "2":
            f = float(input("Factor brillo: "))
            return Brillo(f)

        elif opcion == "3":
            f = float(input("Factor contraste: "))
            return Contraste(f)

        elif opcion == "4":
            r = float(input("Radio blur: "))
            return Blur(r)

        elif opcion == "5":
            a = float(input("Ángulo: "))
            return Rotar(a)

        elif opcion == "6":
            return FlipHorizontal()

        elif opcion == "7":
            return QuitarFondo()

        elif opcion == "8":
            return FondoBorroso()

        else:
            return None


    """def aplicar_filtros_interactivo(self):

        filtros = []
        historial = []

        while True:

            print("\nFiltros disponibles:")
            print("1 - Escala de grises")
            print("2 - Brillo")
            print("3 - Contraste")
            print("4 - Blur")
            print("5 - Rotar")
            print("6 - Espejo")
            print("7 - Quitar fondo")
            print("8 - Fondo borroso")

            opcion = input("Seleccione filtro: ")

            filtro = self.crear_filtro(opcion)

            if filtro is None:
                print("Opción inválida")
                continue

            filtros.append(filtro)

            if len(filtros) >= 2:

                print("\n1 - Agregar otro filtro")
                print("2 - Finalizar")

                if input("Opción: ") == "2":
                    break

        # aplicar filtros correctamente sobre el editor real
        for f in filtros:
            self.editor.image = f.aplicar(self.editor.image)

        return self"""
    
    def aplicar_filtros_interactivo(self):
        historial = []
        cantidad_filtros = 0

        while True:

            print("\nFiltros disponibles:")
            print("1 - Escala de grises")
            print("2 - Brillo")
            print("3 - Contraste")
            print("4 - Blur")
            print("5 - Rotar")
            print("6 - Espejo")
            print("7 - Quitar fondo")
            print("8 - Fondo borroso")

            opcion = input("Seleccione filtro: ")

            filtro = self.crear_filtro(opcion)

            if filtro is None:
                print("Opción inválida.")
                continue

            # Guardar la imagen antes de modificarla
            historial.append(self.editor.image.copy())

            # Aplicar filtro
            self.editor.image = filtro.aplicar(self.editor.image)
            cantidad_filtros += 1

            # Vista previa
            self.editor.image.show()

        # ---------------- MENÚ DE DECISIÓN ----------------

            while True:

                print("\n¿Qué desea hacer?")

                print("1 - Agregar otro filtro")
                print("2 - Deshacer último filtro")

            # Solo aparece cuando ya aplicó al menos dos filtros
                if cantidad_filtros >= 2:
                    print("3 - Guardar y finalizar")

                print("4 - Cancelar edición")

                accion = input("Seleccione una opción: ")

            # Agregar otro filtro
                if accion == "1":
                    break

            # Deshacer
                elif accion == "2":

                    if historial:

                        self.editor.image = historial.pop()
                        cantidad_filtros -= 1

                        print("Último filtro deshecho.")
                        self.editor.image.show()

                    else:

                        print("No hay filtros para deshacer.")

            # Finalizar
                elif accion == "3" and cantidad_filtros >= 2:

                    return

            # Cancelar
                elif accion == "4":

                    self.editor.reset()
                    print("Edición cancelada.")
                    return

                else:

                    print("Opción inválida.")