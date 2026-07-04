from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():
    mi_restaurante = Restaurante("La Buena Mesa")

    platillo1 = Platillo("Lomo Saltado", 12.50, "Plato fuerte", 20)
    platillo2 = Platillo("Ensalada César", 7.00, "Entrada", 10)

    bebida1 = Bebida("Jugo de Naranja", 3.50, 350, "Natural")
    bebida2 = Bebida("Gaseosa Cola", 2.50, 500, "Gaseosa")

    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    mi_restaurante.mostrar_menu()

    print("\n===== PRUEBA DE ENCAPSULACIÓN =====")
    print(f"Precio actual de {platillo1.nombre}: ${platillo1.obtener_precio():.2f}")
    platillo1.cambiar_precio(14.00)
    print(f"Nuevo precio de {platillo1.nombre}: ${platillo1.obtener_precio():.2f}")
    platillo1.cambiar_precio(0)


if __name__ == "__main__":
    main()