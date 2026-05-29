const fs = require("fs");
const { addTask, listTasks, completeTask, deleteTask, DATA_FILE } = require("../src/taskManager");

function cleanup() {
  if (fs.existsSync(DATA_FILE)) {
    fs.unlinkSync(DATA_FILE);
  }
}

let passed = 0;
let failed = 0;

function assert(condition, message) {
  if (condition) {
    console.log(`  ✔ ${message}`);
    passed++;
  } else {
    console.error(`  ✘ ${message}`);
    failed++;
  }
}

function assertEqual(actual, expected, message) {
  assert(actual === expected, `${message} (expected: ${expected}, got: ${actual})`);
}

// --- Tests ---

console.log("\nTest: addTask");
cleanup();
{
  const task = addTask("Mi primera tarea");
  assertEqual(task.id, 1, "Primera tarea tiene id 1");
  assertEqual(task.title, "Mi primera tarea", "Título correcto");
  assertEqual(task.completed, false, "No está completada");

  const task2 = addTask("Segunda tarea");
  assertEqual(task2.id, 2, "Segunda tarea tiene id 2");
}

console.log("\nTest: addTask con título vacío lanza error");
cleanup();
{
  let threw = false;
  try {
    addTask("");
  } catch (e) {
    threw = true;
  }
  assert(threw, "Lanza error con título vacío");
}

console.log("\nTest: listTasks");
cleanup();
{
  addTask("Tarea A");
  addTask("Tarea B");
  const all = listTasks();
  assertEqual(all.length, 2, "Hay 2 tareas");

  completeTask(1);
  const completed = listTasks("completed");
  assertEqual(completed.length, 1, "1 tarea completada");
  const pending = listTasks("pending");
  assertEqual(pending.length, 1, "1 tarea pendiente");
}

console.log("\nTest: completeTask");
cleanup();
{
  addTask("Tarea para completar");
  const task = completeTask(1);
  assertEqual(task.completed, true, "Tarea marcada como completada");
}

console.log("\nTest: completeTask con id inexistente lanza error");
cleanup();
{
  let threw = false;
  try {
    completeTask(999);
  } catch (e) {
    threw = true;
  }
  assert(threw, "Lanza error con id inexistente");
}

console.log("\nTest: deleteTask");
cleanup();
{
  addTask("Tarea a eliminar");
  addTask("Tarea que permanece");
  const removed = deleteTask(1);
  assertEqual(removed.title, "Tarea a eliminar", "Se eliminó la tarea correcta");
  const remaining = listTasks();
  assertEqual(remaining.length, 1, "Queda 1 tarea");
}

console.log("\nTest: deleteTask con id inexistente lanza error");
cleanup();
{
  let threw = false;
  try {
    deleteTask(999);
  } catch (e) {
    threw = true;
  }
  assert(threw, "Lanza error con id inexistente");
}

// Cleanup after all tests
cleanup();

console.log(`\nResultados: ${passed} pasaron, ${failed} fallaron\n`);
if (failed > 0) {
  process.exit(1);
}
