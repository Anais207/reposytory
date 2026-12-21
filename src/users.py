from src.storage import StorageModule

class UserAlreadyExistsError(Exception): pass
class AuthenticationError(Exception): pass

class UserModule:
    def __init__(self, storage: StorageModule):
        self.storage = storage

    def create_user(self, username: str, password: str) -> dict:
        # Проверка существования
        existing = self.storage.load_record("users", {"username": username})
        if existing:
            raise UserAlreadyExistsError(f"User {username} already exists")

        user_id = len(self.storage.data["users"]) + 1
        new_user = {"id": user_id, "username": username, "password": password}
        self.storage.save_record("users", new_user)
        return {"user_id": user_id, "username": username}

    def authenticate(self, username: str, password: str) -> str:
        users = self.storage.load_record("users", {"username": username})
        if not users or users[0]["password"] != password:
            raise AuthenticationError("Invalid credentials")
        return f"token_for_{username}"

# Тест для модуля
def test_user_module():
    storage = StorageModule()
    user_mod = UserModule(storage)

    # Тест создания
    user = user_mod.create_user("alice", "1234")
    assert user["username"] == "alice"

    # Тест ошибки дубликата
    try:
        user_mod.create_user("alice", "5678")
    except UserAlreadyExistsError:
        pass
    else:
        raise AssertionError("Should have raised UserAlreadyExistsError")

    # Тест авторизации
    token = user_mod.authenticate("alice", "1234")
    assert "token" in token
    print("UserModule tests passed!")

if __name__ == "__main__":
    test_user_module()
