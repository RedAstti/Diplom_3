# Быстрый старт Diplom_3

## Что изменилось (на основе Sprint_5)

✅ Добавлены фикстуры `create_user` и `authorized_user`
✅ Добавлены генераторы email/password в `helpers/generators.py`
✅ Добавлена страница регистрации `pages/registration_page.py`
✅ Обновлена страница логина с правильными локаторами
✅ Тесты теперь используют фикстуру `authorized_user` вместо ручной авторизации

## Запуск тестов

```bash
cd \Users\there\Diplom\Diplom_3

# Запустить все тесты
pytest -v

# Запустить только работающие тесты (без @skip)
pytest -v -m "not skip"

# Запустить с Allure
pytest --alluredir=allure-results
allure serve allure-results
```

## Что работает сейчас

✅ 4 теста работают без авторизации:
- test_navigate_to_constructor
- test_navigate_to_feed  
- test_ingredient_modal_opens
- test_ingredient_modal_closes

⏭️ 4 теста пропущены (требуют drag-and-drop):
- test_ingredient_counter_increases
- test_today_orders_counter_increases
- test_total_orders_counter_increases
- test_order_appears_in_progress

## Фикстуры

### `driver`
Создаёт браузер Chrome для каждого теста

### `create_user`
Регистрирует пользователя и возвращает (email, password)

```python
def test_example(driver, create_user):
    email, password = create_user
    # Пользователь создан, нужно авторизоваться
```

### `authorized_user`
Регистрирует И авторизует пользователя, возвращает (email, password)

```python
def test_example(driver, authorized_user):
    email, password = authorized_user
    # Пользователь уже авторизован!
```

## Генераторы

```python
from helpers.generators import generate_email, generate_password, generate_name

email = generate_email()  # test.user.1234@yandex.ru
password = generate_password(8)  # aB3dEf7H
name = generate_name()  # "Тестовый"
```

## Следующие шаги

1. ✅ Базовая навигация работает
2. ✅ Авторизация реализована через фикстуры
3. ⏭️ Нужно реализовать drag-and-drop для создания заказов
4. ⏭️ Нужно добавить методы получения номера заказа

## Проверка

Запусти один тест для проверки:
```bash
pytest tests/test_main_functionality.py::TestNavigation::test_navigate_to_feed -v
```

Должен пройти успешно! ✅
