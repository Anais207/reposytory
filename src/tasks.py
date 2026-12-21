from src.storage import StorageModule

class ValidationError(Exception): pass

class TaskModule:
    def __init__(self, storage: StorageModule):
        self.storage = storage

    def add_task(self, user_id: int, title: str, description: str) -> dict:
        if not title or len(title) < 3:
          raise ValidationError("Title must be at least 3 chars")
              task_id = len(self.storage.data["tasks"]) + 1
    new_task = {
        "task_id": task_id,
        "user_id": user_id,
        "title": title,
        "description": description
    }
    self.storage.save_record("tasks", new_task)
    return new_task

def get_user_tasks(self, user_id: int) -> list[dict]:
    return self.storage.load_record("tasks", {"user_id": user_id})
