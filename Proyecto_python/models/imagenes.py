from PIL import Image, ImageTk

class Imagenes:
    def __init__(self, ruta: str, ancho=200, alto=200):
        self.ruta = ruta
        self.ancho = ancho
        self.alto = alto
        self._imagen_tk = None  # se guarda aquí para que no se borre de memoria

    def cargar(self):
        """
        Carga la imagen desde la ruta y la convierte en un objeto usable en Tkinter.
        """
        try:
            img = Image.open(self.ruta)  # abre la imagen desde archivo
            img = img.resize((self.ancho, self.alto))  # redimensiona
            self._imagen_tk = ImageTk.PhotoImage(img)
            return self._imagen_tk
        except FileNotFoundError:
            print(f"⚠️ No se encontró la imagen en {self.ruta}")
            return None