"""Tests para la aplicación de manejo de tareas."""

import json
import os
import tempfile
import unittest

from task_manager import add_task, complete_task, delete_task, list_tasks, load_tasks


class TestTaskManager(unittest.TestCase):
    """Pruebas unitarias para task_manager."""

    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(
            delete=False, suffix=".json", mode="w"
        )
        self.tmp.write("[]")
        self.tmp.close()
        self.filepath = self.tmp.name

    def tearDown(self):
        if os.path.exists(self.filepath):
            os.unlink(self.filepath)

    def test_load_empty(self):
        tasks = load_tasks(self.filepath)
        self.assertEqual(tasks, [])

    def test_load_nonexistent_file(self):
        tasks = load_tasks("/tmp/nonexistent_tasks_file.json")
        self.assertEqual(tasks, [])

    def test_add_task(self):
        task = add_task("Primera tarea", self.filepath)
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["description"], "Primera tarea")
        self.assertFalse(task["completed"])

    def test_add_multiple_tasks(self):
        add_task("Tarea 1", self.filepath)
        task2 = add_task("Tarea 2", self.filepath)
        self.assertEqual(task2["id"], 2)
        self.assertEqual(len(list_tasks(self.filepath)), 2)

    def test_list_tasks(self):
        add_task("Tarea A", self.filepath)
        add_task("Tarea B", self.filepath)
        tasks = list_tasks(self.filepath)
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]["description"], "Tarea A")
        self.assertEqual(tasks[1]["description"], "Tarea B")

    def test_complete_task(self):
        add_task("Completar esto", self.filepath)
        result = complete_task(1, self.filepath)
        self.assertIsNotNone(result)
        self.assertTrue(result["completed"])
        tasks = list_tasks(self.filepath)
        self.assertTrue(tasks[0]["completed"])

    def test_complete_nonexistent_task(self):
        result = complete_task(999, self.filepath)
        self.assertIsNone(result)

    def test_delete_task(self):
        add_task("Eliminar esto", self.filepath)
        result = delete_task(1, self.filepath)
        self.assertTrue(result)
        self.assertEqual(len(list_tasks(self.filepath)), 0)

    def test_delete_nonexistent_task(self):
        result = delete_task(999, self.filepath)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
