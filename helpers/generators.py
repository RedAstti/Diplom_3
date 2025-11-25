import random
import string


def generate_email(name="test", surname="testov", cohort="99"):
    random_digits = ''.join(random.choices(string.digits, k=10))
    email = f"{name}_{surname}_{cohort}_{random_digits}@ya.ru"
    return email


def generate_password(length=8):
    """
    Генерирует случайный пароль
    
    Args:
        length: длина пароля (минимум 6 символов для Stellar Burgers)
    
    Returns:
        str: сгенерированный пароль
    """
    if length < 6:
        length = 6
    
    # Генерируем пароль из букв и цифр
    characters = string.ascii_letters + string.digits
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password


def generate_name():
    """
    Генерирует случайное имя для регистрации
    
    Returns:
        str: сгенерированное имя
    """
    names = ["Тестовый", "Пользователь", "Юзер", "Test", "User"]
    return random.choice(names)
