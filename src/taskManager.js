const fs = require("fs");
const path = require("path");

const DATA_FILE = path.join(__dirname, "..", "tasks.json");

function loadTasks() {
  if (!fs.existsSync(DATA_FILE)) {
    return [];
  }
  try {
    const data = fs.readFileSync(DATA_FILE, "utf-8");
    return JSON.parse(data);
  } catch {
    return [];
  }
}

function saveTasks(tasks) {
  fs.writeFileSync(DATA_FILE, JSON.stringify(tasks, null, 2), "utf-8");
}

function addTask(title) {
  if (!title || typeof title !== "string" || title.trim() === "") {
    throw new Error("El título de la tarea es obligatorio.");
  }
  const tasks = loadTasks();
  const task = {
    id: tasks.length > 0 ? Math.max(...tasks.map((t) => t.id)) + 1 : 1,
    title: title.trim(),
    completed: false,
    createdAt: new Date().toISOString(),
  };
  tasks.push(task);
  saveTasks(tasks);
  return task;
}

function listTasks(filter) {
  const tasks = loadTasks();
  if (filter === "completed") {
    return tasks.filter((t) => t.completed);
  }
  if (filter === "pending") {
    return tasks.filter((t) => !t.completed);
  }
  return tasks;
}

function completeTask(id) {
  const tasks = loadTasks();
  const task = tasks.find((t) => t.id === id);
  if (!task) {
    throw new Error(`No se encontró la tarea con id ${id}.`);
  }
  task.completed = true;
  saveTasks(tasks);
  return task;
}

function deleteTask(id) {
  const tasks = loadTasks();
  const index = tasks.findIndex((t) => t.id === id);
  if (index === -1) {
    throw new Error(`No se encontró la tarea con id ${id}.`);
  }
  const removed = tasks.splice(index, 1)[0];
  saveTasks(tasks);
  return removed;
}

module.exports = { addTask, listTasks, completeTask, deleteTask, loadTasks, saveTasks, DATA_FILE };
