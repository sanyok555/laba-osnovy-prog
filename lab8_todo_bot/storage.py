"""Простеньке сховище завдань у пам'яті (для кожного користувача окремо)."""
from dataclasses import dataclass


@dataclass
class Task:
    id: int
    text: str
    done: bool = False


class TaskStorage:
    def __init__(self) -> None:
        self._tasks: dict[int, list[Task]] = {}
        self._counter: int = 0

    def add(self, user_id: int, text: str) -> Task:
        self._counter += 1
        task = Task(id=self._counter, text=text)
        self._tasks.setdefault(user_id, []).append(task)
        return task

    def get_all(self, user_id: int) -> list[Task]:
        return self._tasks.get(user_id, [])

    def get(self, user_id: int, task_id: int) -> Task | None:
        for task in self.get_all(user_id):
            if task.id == task_id:
                return task
        return None

    def mark_done(self, user_id: int, task_id: int) -> Task | None:
        task = self.get(user_id, task_id)
        if task:
            task.done = True
        return task

    def delete(self, user_id: int, task_id: int) -> bool:
        tasks = self.get_all(user_id)
        for task in tasks:
            if task.id == task_id:
                tasks.remove(task)
                return True
        return False

    def clear(self, user_id: int) -> None:
        self._tasks[user_id] = []


storage = TaskStorage()
