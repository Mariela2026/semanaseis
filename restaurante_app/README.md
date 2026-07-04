# 🍽️ Sistema de Gestión de Restaurante (restaurante_app)

*Nombre del estudiante:* Mariela Stefania García Villacis

## 📌 Descripción del sistema

Proyecto desarrollado para la Semana 6 de la asignatura Programación
Orientada a Objetos. El sistema simula la gestión de productos de un
restaurante, permitiendo registrar *platillos* y *bebidas*, y
mostrar su información mediante una clase de servicio llamada
Restaurante.

Este proyecto adapta al contexto de un restaurante los mismos
principios de POO trabajados en el ejemplo docente de biblioteca
(herencia, encapsulación y polimorfismo), pero con una estructura de
clases propia y diferente.

## 🗂️ Estructura del proyecto

## 🔗 Relación de herencia aplicada
-**Producto*: clase padre con los atributos comunes nombre,
  precio (encapsulado) y disponible.
- **Platillo*: hereda de Producto y agrega tipo_platillo y
  tiempo_preparacion.
- **Bebida*: hereda de Producto y agrega volumen_ml y
  tipo_bebida.

Ambas clases hijas utilizan super() para reutilizar el constructor
de Producto, evitando duplicar código.
restaurante_app/
├── modelos/
│   ├── _init_.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
├── servicios/
│   ├── _init_.py
│   └── restaurante.py
├── main.py
└── README.md
## 🔒 Atributo encapsulado

El atributo __precio de la clase Producto es privado y solo puede
consultarse o modificarse mediante los métodos:

- obtener_precio()
- cambiar_precio(nuevo_precio)

cambiar_precio() valida que el nuevo precio no sea negativo ni igual
a cero antes de aplicarlo.
mostrar_informacion()
## 🔁 Método utilizado para demostrar polimorfismo

Tanto Platillo como Bebida sobrescriben el método:

```python
mostrar_informacion()
for producto in self.productos:
    producto.mostrar_informacion()
