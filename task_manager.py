"""
Aplicación sencilla para el manejo de tareas en Python.

Permite agregar, listar, completar y eliminar tareas.
Las tareas se almacenan en un archivo JSON local.
"""

import json
import os
import sys

DEFAULT_FILE = "tasks.json"


def load_tasks(filepath=DEFAULT_FILE):
    """Carga las tareas desde el archivo JSON."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks, filepath=DEFAULT_FILE):
    """Guarda las tareas en el archivo JSON."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(description, filepath=DEFAULT_FILE):
    """Agrega una nueva tarea."""
    tasks = load_tasks(filepath)
    next_id = max((t["id"] for t in tasks), default=0) + 1
    task = {
        "id": next_id,
        "description": description,
        "completed": False,
    }
    tasks.append(task)
    save_tasks(tasks, filepath)
    return task


def list_tasks(filepath=DEFAULT_FILE):
    """Lista todas las tareas."""
    return load_tasks(filepath)


def complete_task(task_id, filepath=DEFAULT_FILE):
    """Marca una tarea como completada."""
    tasks = load_tasks(filepath)
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks, filepath)
            return task
    return None


def delete_task(task_id, filepath=DEFAULT_FILE):
    """Elimina una tarea por su ID."""
    tasks = load_tasks(filepath)
    updated = [t for t in tasks if t["id"] != task_id]
    if len(updated) == len(tasks):
        return False
    save_tasks(updated, filepath)
    return True


def print_tasks(tasks):
    """Imprime las tareas en formato legible."""
    if not tasks:
        print("No hay tareas registradas.")
        return
    for task in tasks:
        status = "✔" if task["completed"] else "✗"
        print(f"  [{status}] {task['id']}. {task['description']}")


def main():
    """Punto de entrada principal con interfaz de línea de comandos."""
    if len(sys.argv) < 2:
        print("Uso: python task_manager.py <comando> [argumentos]")
        print()
        print("Comandos disponibles:")
        print("  add <descripción>    - Agregar una nueva tarea")
        print("  list                 - Listar todas las tareas")
        print("  complete <id>        - Marcar una tarea como completada")
        print("  delete <id>          - Eliminar una tarea")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Debes proporcionar una descripción para la tarea.")
            sys.exit(1)
        description = " ".join(sys.argv[2:])
        task = add_task(description)
        print(f"Tarea agregada: {task['id']}. {task['description']}")

    elif command == "list":
        tasks = list_tasks()
        print_tasks(tasks)

    elif command == "complete":
        if len(sys.argv) < 3:
            print("Error: Debes proporcionar el ID de la tarea.")
            sys.exit(1)
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: El ID debe ser un número entero.")
            sys.exit(1)
        task = complete_task(task_id)
        if task:
            print(f"Tarea completada: {task['id']}. {task['description']}")
        else:
            print(f"Error: No se encontró la tarea con ID {task_id}.")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Debes proporcionar el ID de la tarea.")
            sys.exit(1)
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: El ID debe ser un número entero.")
            sys.exit(1)
        if delete_task(task_id):
            print(f"Tarea {task_id} eliminada.")
        else:
            print(f"Error: No se encontró la tarea con ID {task_id}.")

    else:
        print(f"Comando desconocido: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
