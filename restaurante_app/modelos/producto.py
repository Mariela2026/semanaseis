class Producto:
    """Clase base que representa cualquier producto del restaurante."""

    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.__precio = precio
        self.disponible = disponible

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio <= 0:
            print(f"Precio inválido para '{self.nombre}': debe ser mayor a cero.")
            return False
        self.__precio = nuevo_precio
        return True

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"
        print(f"Producto: {self.nombre} | Precio: ${self.obtener_precio():.2f} | {estado}")