\
import json
import os
from typing import List, Dict, Any

HERE = os.path.dirname(__file__)
DB_PATH = os.path.join(HERE, "tasks.json")

DEFAULT_DATA = {"tasks": []}

def _read() -> Dict[str, Any]:
    if not os.path.exists(DB_PATH):
        _write(DEFAULT_DATA)
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def _write(data: Dict[str, Any]) -> None:
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def list_tasks() -> List[Dict[str, Any]]:
    return _read()["tasks"]

def add_task(title: str, description: str = "", due_date: str = "", priority: str = "Medium", status: str = "Todo") -> Dict[str, Any]:
    data = _read()
    new_task = {
        "id": max([t["id"] for t in data["tasks"]] + [0]) + 1,
        "title": title,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "status": status,
        "subtasks": []
    }
    data["tasks"].append(new_task)
    _write(data)
    return new_task

def update_task(task_id: int, **kwargs) -> Dict[str, Any]:
    data = _read()
    for t in data["tasks"]:
        if t["id"] == task_id:
            t.update({k: v for k, v in kwargs.items() if v is not None})
            _write(data)
            return t
    raise ValueError("Task not found")

def delete_task(task_id: int) -> None:
    data = _read()
    data["tasks"] = [t for t in data["tasks"] if t["id"] != task_id]
    _write(data)

def add_subtasks(task_id: int, subtasks: List[str]) -> Dict[str, Any]:
    data = _read()
    for t in data["tasks"]:
        if t["id"] == task_id:
            t["subtasks"].extend([{"title": s, "done": False} for s in subtasks if s.strip()])
            _write(data)
            return t
    raise ValueError("Task not found")
