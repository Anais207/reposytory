# Интерфейсы модулей системы Task Tracker

## 1. UserModule
Отвечает за аутентификацию и управление профилями пользователей.

**Методы:**
- `create_user(username: str, password: str) -> dict`
  - *Описание:* Регистрирует нового пользователя.
  - *Возвращает:* Словарь с `user_id` и `username`.
  - *Ошибки:* `UserAlreadyExistsError` (если имя занято).
- `authenticate(username: str, password: str) -> str`
  - *Описание:* Проверяет логин/пароль.
  - *Возвращает:* JWT-токен или `session_id`.
  - *Ошибки:* `AuthenticationError` (неверные данные).

## 2. TaskModule
Отвечает за бизнес-логику задач.

**Методы:**
- `add_task(user_id: int, title: str, description: str) -> dict`
  - *Описание:* Создает новую задачу для пользователя.
  - *Возвращает:* Объект задачи с `task_id`.
  - *Ошибки:* `ValidationError` (пустой заголовок).
- `get_user_tasks(user_id: int) -> list[dict]`
  - *Описание:* Возвращает список всех задач пользователя.

## 3. StorageModule
Отвечает за физическое сохранение данных (имитация БД).

**Методы:**
- `save_record(collection: str, data: dict) -> bool`
  - *Описание:* Записывает данные в коллекцию (users или tasks).
  - *Возвращает:* `True` при успехе.
- `load_record(collection: str, query: dict) -> list[dict]`
  - *Описание:* Ищет записи в коллекции по фильтру.
