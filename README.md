# TestHaydee – Control de Tareas

Aplicación web sencilla en Python (Flask) para llevar el control de tareas desde el navegador.

## Funcionalidades

- Agregar tareas
- Marcar / desmarcar tareas como completadas
- Eliminar tareas
- API JSON para consultar tareas (`GET /tasks`)

## Requisitos previos

- Python 3.10 o superior

## Instalación

```bash
git clone <url-del-repositorio>
cd TestHaydee
pip install -r requirements.txt
```

## Uso

```bash
python app.py
```

Abre tu navegador en `http://127.0.0.1:5000` para usar la aplicación.

## Pruebas

```bash
pip install pytest
python -m pytest test_app.py -v
```

## Estructura del proyecto

```
TestHaydee/
├── app.py                # Aplicación Flask
├── templates/
│   └── index.html        # Interfaz web
├── test_app.py           # Pruebas
├── requirements.txt      # Dependencias
└── README.md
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
