#aqui estan todas las funciones que vamos a usar definidas, si queremos usar otras debemos definirlas aqui 
# y luego importala a editore incorporarla a la clase editor 

from PIL import Image, ImageEnhance, ImageFilter


# ---------------- ROTAR ----------------

class Rotar:

    def __init__(self, angulo):
        self.angulo = angulo

    def aplicar(self, img):
        return img.rotate(self.angulo, expand=True)


# ---------------- ESPEJO ----------------

class FlipHorizontal:

    def aplicar(self, img):
        return img.transpose(Image.FLIP_LEFT_RIGHT)


# ---------------- BLANCO Y NEGRO ----------------

class BlancoNegro:

    def aplicar(self, img):
        return img.convert("L").convert("RGB")


# ---------------- BRILLO ----------------

class Brillo:

    def __init__(self, factor):
        self.factor = factor

    def aplicar(self, img):
        return ImageEnhance.Brightness(img).enhance(self.factor)


# ---------------- CONTRASTE ----------------

class Contraste:

    def __init__(self, factor):
        self.factor = factor

    def aplicar(self, img):
        return ImageEnhance.Contrast(img).enhance(self.factor)


# ---------------- BLUR ----------------

class Blur:

    def __init__(self, radio=5):
        self.radio = radio

    def aplicar(self, img):
        return img.filter(ImageFilter.GaussianBlur(self.radio))


# ---------------- FONDO BORROSO ----------------

class FondoBorroso:

    def aplicar(self, img):
        from rembg import remove

        fondo_blur = img.filter(ImageFilter.GaussianBlur(10)).convert("RGBA")

        persona = remove(img)

        fondo_blur.paste(persona, (0, 0), persona)

        return fondo_blur


# ---------------- QUITAR FONDO ----------------

class QuitarFondo:

    def aplicar(self, img):
        from rembg import remove

        return remove(img).convert("RGBA")


# ---------------- AUTOEDICIÓN ----------------

class AutoEdicion:

    def aplicar(self, img):

        img = ImageEnhance.Brightness(img).enhance(1.1)

        img = ImageEnhance.Contrast(img).enhance(1.2)

        img = ImageEnhance.Color(img).enhance(1.3)

        img = img.filter(ImageFilter.SHARPEN)

        return img










"""from PIL import Image, ImageEnhance, ImageFilter, ImageStat


#rotar
def rotar(img, angulo):
    return img.rotate(angulo, expand=True)

#espejo 
def flip_horizontal(img):
    return img.transpose(Image.FLIP_LEFT_RIGHT)


# escala de grises  
def blanco_negro(img):
    return img.convert("L").convert("RGB")

#brillo 
def brillo(img, factor):
    return ImageEnhance.Brightness(img).enhance(factor)

#contraste 
def contraste(img, factor):
    return ImageEnhance.Contrast(img).enhance(factor)

#difuminado  
def blur(img, radio=5):
    return img.filter(ImageFilter.GaussianBlur(radio))


# Fondo difuminado persona nitida 

def fondo_borroso(img):
    
    from rembg import remove

    fondo_blur = img.filter(ImageFilter.GaussianBlur(10)).convert("RGBA")

    persona = remove(img)
    fondo_blur.paste(persona, (0, 0), persona)
    return fondo_blur


  # ── Imagen sin fondo (PNG) ──────────────────────────────────────────────────────
def quitar_fondo(img):
    from rembg import remove
    resultado = remove(img).convert("RGBA")
    return resultado

#autoedicion
def autoedicion(image):  

    img = image

    # Brillo leve
    img = ImageEnhance.Brightness(img).enhance(1.1)

    # Contraste leve
    img = ImageEnhance.Contrast(img).enhance(1.2)

    # Saturación (Color)
    img = ImageEnhance.Color(img).enhance(1.3)

    # Definición / nitidez
    img = img.filter(ImageFilter.SHARPEN)

    return img"""


