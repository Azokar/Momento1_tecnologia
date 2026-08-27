# Inventario de Equipos de Cómputo

Aplicación de consola en Python para gestionar un inventario sencillo de equipos de cómputo (laptops, monitores, teclados, mouse, etc.). Proyecto realizado para el **Momento 1** de la asignatura de Nuevas Tecnologías.

## Descripción

El programa permite registrar, listar, buscar y eliminar equipos de cómputo desde un menú interactivo en consola. Los datos se almacenan en memoria mientras el programa está en ejecución, usando una lista de diccionarios.

## Requisitos

- Python 3.x (no requiere librerías externas)

## Cómo ejecutar

```bash
python inventario.py
```

## Funcionalidades

| Opción | Función | Descripción |
|--------|---------|-------------|
| 1 | `agregar_equipo()` | Registra un nuevo equipo (nombre, tipo, cantidad, estado) |
| 2 | `ver_inventario()` | Muestra todos los equipos registrados |
| 3 | `buscar_equipo()` | Busca un equipo por su nombre |
| 4 | `eliminar_equipo()` | Elimina un equipo del inventario por su nombre |
| 5 | Salir | Finaliza el programa |

## Estructura del código

- **Menú interactivo**: implementado con un ciclo `while` en la función `main()`.
- **Estructura de datos**: una lista (`inventario`) de diccionarios, donde cada diccionario representa un equipo.
- **Funciones**: la lógica está separada en funciones independientes (`agregar_equipo`, `ver_inventario`, `buscar_equipo`, `eliminar_equipo`, `mostrar_menu`, `main`).

## Control de versiones (Git)

El repositorio sigue un flujo de ramas simple:

- `main`: rama estable con la versión final del proyecto.
- `develop`: rama de integración de las funcionalidades.
- `feature/agregar-equipo`: desarrollo de las funciones de registro y visualización del inventario.
- `feature/buscar-eliminar`: desarrollo de las funciones de búsqueda y eliminación de equipos.

## Autor

Carlos Azocar
