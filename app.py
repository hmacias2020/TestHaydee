"""Aplicación sencilla de control de tareas con Flask."""

from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Almacenamiento en memoria
tasks: list[dict] = []
_next_id: int = 1


def _get_next_id() -> int:
    global _next_id
    current = _next_id
    _next_id += 1
    return current


@app.route("/")
def index():
    """Página principal que muestra la lista de tareas."""
    return render_template("index.html", tasks=tasks)


@app.route("/tasks", methods=["GET"])
def get_tasks():
    """Devuelve todas las tareas en formato JSON."""
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def add_task():
    """Agrega una nueva tarea."""
    title = request.form.get("title", "").strip()
    if not title:
        return redirect(url_for("index"))
    task = {"id": _get_next_id(), "title": title, "done": False}
    tasks.append(task)
    return redirect(url_for("index"))


@app.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id: int):
    """Marca o desmarca una tarea como completada."""
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("index"))


@app.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id: int):
    """Elimina una tarea por su id."""
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run()
