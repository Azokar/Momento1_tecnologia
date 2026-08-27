"""
Sistema de Inventario de Equipos de Computo
Aplicacion de consola con menu interactivo
"""

inventario = []


def mostrar_menu():
    print("\n===== INVENTARIO DE EQUIPOS DE COMPUTO =====")
    print("1. Agregar equipo")
    print("2. Ver inventario")
    print("3. Buscar equipo")
    print("4. Eliminar equipo")
    print("5. Salir")


def agregar_equipo():
    nombre = input("Nombre del equipo: ")
    tipo = input("Tipo (Laptop/Monitor/Teclado/Mouse/Otro): ")
    cantidad = int(input("Cantidad: "))
    estado = input("Estado (Nuevo/Usado/Danado): ")

    equipo = {
        "nombre": nombre,
        "tipo": tipo,
        "cantidad": cantidad,
        "estado": estado
    }
    inventario.append(equipo)
    print(f"Equipo '{nombre}' agregado correctamente.")


def ver_inventario():
    if not inventario:
        print("El inventario esta vacio.")
        return

    print("\n--- LISTADO DE EQUIPOS ---")
    for i, equipo in enumerate(inventario, start=1):
        print(f"{i}. {equipo['nombre']} | Tipo: {equipo['tipo']} | "
              f"Cantidad: {equipo['cantidad']} | Estado: {equipo['estado']}")


def buscar_equipo():
    nombre_buscado = input("Nombre del equipo a buscar: ")
    encontrados = [e for e in inventario if e["nombre"].lower() == nombre_buscado.lower()]

    if encontrados:
        for equipo in encontrados:
            print(f"Encontrado -> {equipo}")
    else:
        print("No se encontro ningun equipo con ese nombre.")


def eliminar_equipo():
    nombre_eliminar = input("Nombre del equipo a eliminar: ")
    for equipo in inventario:
        if equipo["nombre"].lower() == nombre_eliminar.lower():
            inventario.remove(equipo)
            print(f"Equipo '{nombre_eliminar}' eliminado.")
            return
    print("No se encontro el equipo indicado.")


def main():
    opcion = ""
    while opcion != "5":
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_equipo()
        elif opcion == "2":
            ver_inventario()
        elif opcion == "3":
            buscar_equipo()
        elif opcion == "4":
            eliminar_equipo()
        elif opcion == "5":
            print("Saliendo del sistema. Hasta luego!")
        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    main()
