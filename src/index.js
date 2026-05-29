#!/usr/bin/env node

const { addTask, listTasks, completeTask, deleteTask } = require("./taskManager");

const [, , command, ...args] = process.argv;

function printHelp() {
  console.log(`
  Gestor de Tareas - Uso:

    node src/index.js add "Título de la tarea"   Agrega una nueva tarea
    node src/index.js list [all|pending|completed] Lista las tareas
    node src/index.js complete <id>               Marca una tarea como completada
    node src/index.js delete <id>                 Elimina una tarea
    node src/index.js help                        Muestra esta ayuda
  `);
}

function formatTask(task) {
  const status = task.completed ? "✔" : "○";
  return `  [${status}] ${task.id}. ${task.title}`;
}

switch (command) {
  case "add": {
    const title = args.join(" ");
    try {
      const task = addTask(title);
      console.log(`Tarea agregada: ${formatTask(task)}`);
    } catch (err) {
      console.error(`Error: ${err.message}`);
      process.exit(1);
    }
    break;
  }

  case "list": {
    const filter = args[0] || "all";
    const tasks = listTasks(filter);
    if (tasks.length === 0) {
      console.log("  No hay tareas.");
    } else {
      console.log("\n  Tareas:\n");
      tasks.forEach((t) => console.log(formatTask(t)));
      console.log();
    }
    break;
  }

  case "complete": {
    const id = parseInt(args[0], 10);
    if (isNaN(id)) {
      console.error("Error: Debes proporcionar un id numérico.");
      process.exit(1);
    }
    try {
      const task = completeTask(id);
      console.log(`Tarea completada: ${formatTask(task)}`);
    } catch (err) {
      console.error(`Error: ${err.message}`);
      process.exit(1);
    }
    break;
  }

  case "delete": {
    const id = parseInt(args[0], 10);
    if (isNaN(id)) {
      console.error("Error: Debes proporcionar un id numérico.");
      process.exit(1);
    }
    try {
      const task = deleteTask(id);
      console.log(`Tarea eliminada: ${formatTask(task)}`);
    } catch (err) {
      console.error(`Error: ${err.message}`);
      process.exit(1);
    }
    break;
  }

  case "help":
  default:
    printHelp();
    break;
}
