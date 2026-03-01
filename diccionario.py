import json
import os


# ==================================================
# CLASE PRODUCTO
# ==================================================
class Producto:
    """
    Representa un producto de la tienda.
    Contiene encapsulamiento mediante atributos privados.
    """

    def __init__(self, id_producto, nombre, cantidad, precio):
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # ====== GETTERS ======
    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def get_cantidad(self):
        return self.__cantidad

    def get_precio(self):
        return self.__precio

    # ====== SETTERS ======
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_cantidad(self, cantidad):
        self.__cantidad = cantidad

    def set_precio(self, precio):
        self.__precio = precio

    # Serialización (convertir objeto a diccionario)
    def to_dict(self):
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "cantidad": self.__cantidad,
            "precio": self.__precio
        }

    # Deserialización (crear objeto desde diccionario)
    @staticmethod
    def from_dict(datos):
        return Producto(
            datos["id"],
            datos["nombre"],
            datos["cantidad"],
            datos["precio"]
        )

    def __str__(self):
        return f"ID: {self.__id} | Nombre: {self.__nombre} | Cantidad: {self.__cantidad} | Precio: ${self.__precio:.2f}"


# ==================================================
# CLASE INVENTARIO
# ==================================================
class Inventario:
    """
    Gestiona los productos utilizando un diccionario.
    Clave: ID del producto
    Valor: Objeto Producto
    """

    def __init__(self):
        self.__productos = {}  # Diccionario para búsqueda rápida por ID

    # Añadir producto
    def agregar_producto(self, producto):
        if producto.get_id() in self.__productos:
            print("❌ Ya existe un producto con ese ID.")
        else:
            self.__productos[producto.get_id()] = producto
            print("✅ Producto agregado correctamente.")

    # Eliminar producto por ID
    def eliminar_producto(self, id_producto):
        if id_producto in self.__productos:
            del self.__productos[id_producto]
            print("🗑 Producto eliminado.")
        else:
            print("❌ Producto no encontrado.")

    # Actualizar producto
    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.__productos:
            if cantidad is not None:
                self.__productos[id_producto].set_cantidad(cantidad)
            if precio is not None:
                self.__productos[id_producto].set_precio(precio)
            print("🔄 Producto actualizado correctamente.")
        else:
            print("❌ Producto no encontrado.")

    # Buscar por nombre
    def buscar_por_nombre(self, nombre):
        encontrados = [
            producto for producto in self.__productos.values()
            if nombre.lower() in producto.get_nombre().lower()
        ]

        if encontrados:
            print("\n🔎 Productos encontrados:")
            for producto in encontrados:
                print(producto)
        else:
            print("❌ No se encontraron productos.")

    # Mostrar todos los productos
    def mostrar_todos(self):
        if not self.__productos:
            print("📦 El inventario está vacío.")
        else:
            print("\n📦 INVENTARIO COMPLETO:")
            for producto in self.__productos.values():
                print(producto)

    # Guardar inventario en archivo JSON
    def guardar_en_archivo(self, archivo="inventario.json"):
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(
                [producto.to_dict() for producto in self.__productos.values()],
                f,
                indent=4
            )
        print("💾 Inventario guardado en archivo.")

    # Cargar inventario desde archivo JSON
    def cargar_desde_archivo(self, archivo="inventario.json"):
        if os.path.exists(archivo):
            with open(archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
                for item in datos:
                    producto = Producto.from_dict(item)
                    self.__productos[producto.get_id()] = producto
            print("📂 Inventario cargado correctamente.")
        else:
            print("ℹ No existe archivo previo. Se iniciará inventario vacío.")


# ==================================================
# MENÚ INTERACTIVO
# ==================================================
def menu():
    inventario = Inventario()
    inventario.cargar_desde_archivo()

    while True:
        print("\n========== SISTEMA DE INVENTARIO ==========")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Guardar inventario")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))

            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.agregar_producto(producto)

        elif opcion == "2":
            id_producto = input("ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            id_producto = input("ID del producto a actualizar: ")
            cantidad = input("Nueva cantidad (Enter para omitir): ")
            precio = input("Nuevo precio (Enter para omitir): ")

            inventario.actualizar_producto(
                id_producto,
                int(cantidad) if cantidad else None,
                float(precio) if precio else None
            )

        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            inventario.guardar_en_archivo()

        elif opcion == "7":
            inventario.guardar_en_archivo()
            print("👋 Saliendo del sistema...")
            break

        else:
            print("⚠ Opción inválida.")


if __name__ == "__main__":
    menu()