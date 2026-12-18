import cmd
import json
import os
import shlex
from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Literal, Optional


@dataclass
class Task:
    id: int
    description: str
    status: Literal["todo", "in-progress", "done"] = "todo"
    createdAt: datetime = field(default_factory=datetime.now)
    updatedAt: Optional[datetime] = None


class TaskCLI(cmd.Cmd):
    prompt = "task-cli: "
    file = "tasks.json"

    def __init__(self) -> None:
        super().__init__()
        self.storage = self.load()

    def do_help(self, arg) -> None:
        print("================================================================")
        print("add  update  list  delete  mark_in_progress  mark_done  mark_todo  quit")

    def precmd(self, line: str) -> str:
        command, sep, rest = line.strip().partition(" ")
        return command.replace("-", "_") + sep + rest

    def load(self) -> list[Task]:
        if not os.path.exists(self.file):
            return []
        with open(self.file) as f:
            tasks = []
            for t in json.load(f):
                t["createdAt"] = datetime.fromisoformat(t["createdAt"])
                if t["updatedAt"]:
                    t["updatedAt"] = datetime.fromisoformat(t["updatedAt"])
                tasks.append(Task(**t))
            return tasks

    def save(self) -> None:
        with open(self.file, "w") as f:
            json.dump([asdict(t) for t in self.storage], f, indent=2, default=str)

    def do_delete(self, arg):
        if not arg.strip().isdigit():
            print("invalid id")
            return

        task_id = int(arg)

        remaining = [t for t in self.storage if t.id != task_id]

        if len(remaining) == len(self.storage):
            print("Task not found")
            return

        self.storage = remaining
        self.save()
        print("Task deleted")

    def do_add(self, content: str) -> None:
        content = content.strip()
        try:
            content = " ".join(shlex.split(content))
        except ValueError:
            print("unbalanced quotes")
            return

        if len(content) < 2:
            print("task is too short")
            return

        task_id = max((t.id for t in self.storage), default=0) + 1
        task = Task(id=task_id, description=content, createdAt=datetime.now())

        self.storage.append(task)
        self.save()
        print(f"Task added (ID: {task.id})")

    def do_list(self, arg: str) -> None:
        status = arg.strip()
        tasks = self.storage

        if len(tasks) == 0:
            print("No tasks found")
            return

        if status:
            tasks = [t for t in tasks if t.status == status]

        print(f"{'ID':<4}{'Description':<30}{'Status':<12}")
        print("-" * 46)
        for t in tasks:
            print(f"{t.id:<4}{t.description:<30}{t.status:<13}{str(t.createdAt):<20}")

    def do_update(self, args: str) -> None:
        try:
            parts = shlex.split(args)
        except ValueError:
            print("unbalanced quotes")
            return

        if len(parts) != 2 or not parts[0].isdigit():
            print('Usage: update <id> "description"')
            return

        task_id, description = parts

        task = next((t for t in self.storage if t.id == int(task_id)), None)

        if task is None:
            print("task not found")
            return

        task.description = description
        task.updatedAt = datetime.now()
        self.save()
        print("Task updated")

    def _set_status(
        self, arg: str, status: Literal["todo", "in-progress", "done"]
    ) -> None:
        if not arg.strip().isdigit():
            print("invalid id")
            return

        task_id = int(arg)
        task = next((t for t in self.storage if t.id == task_id), None)

        if task is None:
            print("task not found")
            return

        task.status = status
        task.updatedAt = datetime.now()
        self.save()
        print(f'Task {task_id} marked as "{status}"')

    def do_mark_done(self, arg: str) -> None:
        self._set_status(arg, "done")

    def do_mark_in_progress(self, arg: str) -> None:

        self._set_status(arg, "in-progress")

    def do_mark_todo(self, arg: str) -> None:
        self._set_status(arg, "todo")

    def do_quit(self, arg) -> bool:
        return True


if __name__ == "__main__":
    TaskCLI().cmdloop()
