from datetime import datetime

class Reservas:
    def __init__(self, cliente, sala, pelicula, asiento, fecha_hora_proyeccion):
        # Importaciones locales (para evitar dependencias circulares)
        from models.cliente import Cliente
        from models.pelicula import Pelicula

        self.cliente = cliente
        self.sala = sala
        self.pelicula = pelicula
        self.asiento = asiento
        self.fecha_hora_proyeccion = fecha_hora_proyeccion
        self.fecha_hora_reserva = datetime.now()
        self.confirmada = False
        self.fecha_hora_confirmacion = None  # <- agregado

        # Agregar automáticamente la reserva al cliente
        self.cliente.agregar_reserva(self)

    def confirmar_reserva(self):
        exito = self.sala.ocupar_asiento(self.asiento)
        if exito:
            self.confirmada = True
            self.fecha_hora_confirmacion = datetime.now()  # <- guardamos cuándo se confirmó
            return True
        return False


    def mostrar_reserva(self):
        print(f"Reserva de {self.cliente.nombre} para '{self.pelicula.titulo}' en {self.sala.tipo}")
        print(f"Asiento: {self.asiento}")
        print(f"Precio: {self.sala.precio_base} ARS")

        if hasattr(self.sala, "servicios_extra"):
            print("Servicios:", ", ".join(self.sala.servicios_extra))

        print(f"Proyección: {self.fecha_hora.strftime('%d/%m/%Y %H:%M')}")
        print(f"Reservado el: {self.fecha_hora_reserva.strftime('%d/%m/%Y %H:%M')}")

        if self.confirmada and self.fecha_hora_confirmacion:
            print(f"Confirmada el: {self.fecha_hora_confirmacion.strftime('%d/%m/%Y %H:%M')}")

