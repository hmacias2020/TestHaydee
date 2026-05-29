# TestHaydee - Gestor de Tareas

Aplicación sencilla en JavaScript para el manejo de tareas desde la línea de comandos.

## Requisitos previos

- [Node.js](https://nodejs.org/) v14 o superior

## Instalación

```bash
git clone https://github.com/hmacias2020/TestHaydee.git
cd TestHaydee
npm install
```

## Uso

```bash
# Agregar una tarea
node src/index.js add "Comprar leche"

# Listar todas las tareas
node src/index.js list

# Listar solo tareas pendientes
node src/index.js list pending

# Listar solo tareas completadas
node src/index.js list completed

# Marcar una tarea como completada (por id)
node src/index.js complete 1

# Eliminar una tarea (por id)
node src/index.js delete 1

# Mostrar ayuda
node src/index.js help
```

## Ejecutar pruebas

```bash
npm test
```

## Estructura del proyecto

```
TestHaydee/
├── README.md
├── package.json
├── .gitignore
├── src/
│   ├── index.js          # Punto de entrada CLI
│   └── taskManager.js    # Módulo de gestión de tareas
└── tests/
    └── taskManager.test.js  # Pruebas unitarias
```

## Contribuir

1. Haz un fork del proyecto.
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`).
3. Realiza tus cambios y haz commit (`git commit -m 'Agrega nueva funcionalidad'`).
4. Sube tu rama (`git push origin feature/nueva-funcionalidad`).
5. Abre un Pull Request.

## Licencia

Este proyecto se distribuye bajo la licencia MIT.

## Autor

- **Haydee**
