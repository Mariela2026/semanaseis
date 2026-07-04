from modelos.producto import Producto


class Platillo(Producto):
    def __init__(self, nombre, precio, tipo_platillo, tiempo_preparacion, disponible=True):
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo
        self.tiempo_preparacion = tiempo_preparacion

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"
        print("----- PLATILLO -----")
        print(f"Nombre: {self.nombre}")
        print(f"Tipo: {self.tipo_platillo}")
        print(f"Tiempo de preparación: {self.tiempo_preparacion} min")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Estado: {estado}")