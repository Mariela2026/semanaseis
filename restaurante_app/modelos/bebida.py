from modelos.producto import Producto


class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml, tipo_bebida, disponible=True):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml
        self.tipo_bebida = tipo_bebida

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"
        print("----- BEBIDA -----")
        print(f"Nombre: {self.nombre}")
        print(f"Tipo: {self.tipo_bebida}")
        print(f"Volumen: {self.volumen_ml} ml")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Estado: {estado}")