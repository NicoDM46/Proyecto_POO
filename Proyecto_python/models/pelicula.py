from datetime import datetime
from models.imagenes import Imagenes
class Pelicula:
    def __init__(self, titulo, duracion_min, genero, clasificacion, imagenes_por_fecha, id=None):
        self.titulo = titulo
        self.duracion_min = duracion_min
        self.genero = genero
        self.clasificacion = clasificacion
        self.imagenes_por_fecha = imagenes_por_fecha or {}
        self.funciones = []
        self.id = id

    def obtener_imagen(self, fecha: datetime, ancho=200, alto=300):
        """
        Devuelve la imagen correspondiente a la fecha de estreno seleccionada.
        """
        ruta = self.imagenes_por_fecha.get(fecha)
        if ruta:
            return Imagenes(ruta, ancho, alto).cargar()
        return None
    def agregar_funcion(self, sala, fecha_hora):
        """
        Agrega una función de la película en una sala a una hora específica.
        Cada función podría representar un conjunto de asientos disponibles en esa sala y horario.
        """
        reserva = {
            "sala": sala,
            "fecha_hora": fecha_hora,
            "asientos_ocupados": []
        }
        self.funciones.append(reserva)

    def mostrar_funciones(self):
        print(f"Funciones de '{self.titulo}':")
        for f in self.funciones:
            print(f"- Sala {f['sala'].numero} ({f['sala'].tipo}) a las {f['fecha_hora'].strftime('%d/%m/%Y %H:%M')}, Asientos ocupados: {len(f['asientos_ocupados'])}")

    def __str__(self):
        return f"{self.titulo} ({self.genero}, {self.duracion_min} min) - Clasificación: {self.clasificacion}"
