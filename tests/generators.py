import random
import string


# Постоянная часть логина: имя_фамилия_номер когорты
BASE_LOGIN = "misha_khromyak_58111"
DOMAIN = "gmail.com"


def generate_login():
    """Генерирует email вида misha_khromyak_58111XYZ@gmail.com,
    где XYZ — случайные 3 цифры."""
    digits = f"{random.randint(0, 999):03d}"  # всегда ровно 3 цифры: 007, 042, 999
    return f"{BASE_LOGIN}{digits}@{DOMAIN}"


def generate_password():
    """Генерирует валидный пароль: 6+ символов, буквы и цифры."""
    length = random.randint(8, 12)
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))