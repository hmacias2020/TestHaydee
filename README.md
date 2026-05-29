# TestHaydee

Aplicación sencilla para el manejo de tareas en Python.

## Descripción

Este repositorio contiene una aplicación de línea de comandos para gestionar tareas. Permite agregar, listar, completar y eliminar tareas. Las tareas se almacenan en un archivo JSON local (`tasks.json`).

## Requisitos previos

- Python 3.7 o superior

## Instalación

```bash
# Clonar el repositorio
git clone <url-del-repositorio>
cd TestHaydee
```

No se requieren dependencias externas.

## Uso

```bash
# Agregar una tarea
python task_manager.py add "Comprar leche"

# Listar todas las tareas
python task_manager.py list

# Marcar una tarea como completada (por ID)
python task_manager.py complete 1

# Eliminar una tarea (por ID)
python task_manager.py delete 1
```

## Pruebas

```bash
python -m unittest test_task_manager -v
```

## Estructura del proyecto

```
TestHaydee/
├── README.md
├── task_manager.py
└── test_task_manager.py
```

## Contribuir

1. Haz un fork del proyecto.
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`).
3. Realiza tus cambios y haz commit (`git commit -m 'Agrega nueva funcionalidad'`).
4. Sube tu rama (`git push origin feature/nueva-funcionalidad`).
5. Abre un Pull Request.

## Licencia

Este proyecto se distribuye bajo la licencia que definas (por ejemplo, MIT).

## Autor

- **Haydee**
