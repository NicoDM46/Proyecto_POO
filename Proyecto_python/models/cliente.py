from datetime import datetime


class Cliente:
    def __init__(self, nombre: str, email: str, telefono: int):
        from models.reservas import Reservas
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.reservas = []

    def agregar_reserva(self, Reservas):
        self.reservas.append(Reservas)

    def mostrar_reservas(self):
        if not self.reservas:
            print(f"{self.nombre} no tiene reservas.")
            return
        for r in self.reservas:
            r.mostrar_reserva()  # llama al método de Reservas para mostrar info completa

    def cancelar_reserva(self, Reservas):
        if Reservas in self.reservas:
            self.reservas.remove(Reservas)
            # liberar asiento si la Reservas estaba confirmada
            if Reservas.confirmada:
                Reservas.sala.liberar_asiento(Reservas.asiento)
            print(f"Reserva de {Reservas.pelicula.titulo} cancelada.")

    def reservas_activas(self):
        ahora = datetime.now()
        return [r for r in self.reservas if r.fecha_hora_proyeccion > ahora]
