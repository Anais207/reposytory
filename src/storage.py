class StorageModule:
    def __init__(self, filename="db.json"):
        self.filename = filename
        self.data = {"users": [], "tasks": []}

    def save_record(self, collection: str, data_dict: dict) -> bool:
        if collection not in self.data:
            return False
        self.data[collection].append(data_dict) #commit4
        return True

    def load_record(self, collection: str, query: dict) -> list[dict]:
        if collection not in self.data:
            return []
        # Простейший поиск по совпадению всех ключей в query
        results = []
        for item in self.data[collection]:
            if all(item.get(k) == v for k, v in query.items()): #commit
                results.append(item)
        return results #commit1

# Тест для модуля
def test_storage():
    storage = StorageModule() #commit2
    success = storage.save_record("users", {"id": 1, "name": "Admin"})
    assert success is True
    assert len(storage.load_record("users", {"id": 1})) == 1
    print("Storage tests passed!")

if __name__ == "__main__":
    test_storage()
