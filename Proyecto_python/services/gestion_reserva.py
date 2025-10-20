from models.reservas import Reservas
class GestionReservas:
    def __init__(self):
        self.reservas = []

    def crear_reserva(self, cliente, sala, pelicula, asiento, fecha_hora_proyeccion):
        """
        Crea una reserva para un cliente en una sala, asiento y película específicos.
        """
        # Crear objeto Reserva
        reserva = Reservas(cliente, sala, pelicula, asiento, fecha_hora_proyeccion)

        # Intentar confirmar la reserva (ocupar asiento)
        if reserva.confirmar_reserva():
            # Agregar reserva al sistema y al cliente
            self.reservas.append(reserva)
            cliente.agregar_reserva(reserva)
            return reserva
        else:
            return None

    def listar_reservas(self):
        """
        Muestra todas las reservas registradas en el sistema.
        """
        if not self.reservas:
            print("No hay reservas en el sistema.")
            return

        for r in self.reservas:
            r.mostrar_reserva()
