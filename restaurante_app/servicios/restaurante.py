class Restaurante:
    def __init__(self, nombre_restaurante):
        self.nombre_restaurante = nombre_restaurante
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto '{producto.nombre}' agregado al menú de {self.nombre_restaurante}.")

    def mostrar_menu(self):
        print(f"\n===== MENÚ DE {self.nombre_restaurante.upper()} =====")
        if not self.productos:
            print("No hay productos registrados todavía.")
            return
        for producto in self.productos:
            producto.mostrar_informacion()
            print("-" * 30)