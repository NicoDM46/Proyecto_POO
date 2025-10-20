class Sala:
    def __init__(self, numero: int, capacidad: int, id=None):
        self.numero = numero
        self.capacidad = capacidad
        self.id = id
        self.asientos = [False] * capacidad


    def ocupar_asiento(self, numero_asiento):
        if 1 <= numero_asiento <= self.capacidad and not self.asientos[numero_asiento - 1]:
            self.asientos[numero_asiento - 1] = True
            return True
        return False

    def liberar_asiento(self, numero_asiento):
        if 1 <= numero_asiento <= self.capacidad:
            self.asientos[numero_asiento - 1] = False

    def asientos_disponibles(self):
        return [i+1 for i, ocupado in enumerate(self.asientos) if not ocupado]

    def __str__(self):
        return (f"Sala {self.numero} - Tipo: {getattr(self,'tipo','N/A')} - "
                f"Capacidad: {self.capacidad}, Ocupados: {sum(self.asientos)}, "
                f"Disponibles: {len(self.asientos_disponibles())}")

class SalaComun(Sala):
    def __init__(self, numero: int, capacidad: int, id=None):
        super().__init__(numero, capacidad, id)
        self.tipo = "Común"
        self.precio_base = 1000

class SalaVIP(Sala):
    def __init__(self, numero: int, capacidad: int, id=None):
        super().__init__(numero, capacidad, id)
        self.tipo = "VIP"
        self.precio_base = 2000
        self.servicios_extra = ["Butacas reclinables", "Sonido Premium"]

class SalaSuperVIP(Sala):
    def __init__(self, numero: int, capacidad: int, id=None):
        super().__init__(numero, capacidad, id)
        self.tipo = "Super VIP"
        self.precio_base = 3500
        self.servicios_extra = ["Butacas cama", "Servicio a la butaca", "Pantalla gigante"]

sala1 = SalaSuperVIP(1, 20)
print(sala1)
sala2 = SalaComun(1, 20)
print(sala2)
S3 = SalaVIP(1, 20)
print(S3)
sala1.ocupar_asiento(8)
print(sala1)
