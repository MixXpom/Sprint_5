import random
import string

class UserGenerator:

    @classmethod
    def generate_login(cls):
        """Генерирует email вида misha_khromyak_58XYZ@gmail.com,где XYZ — случайные 3 цифры."""
        digits = f"{random.randint(0, 999):03d}"  # всегда ровно 3 цифры: 007, 042, 999
        return f"misha_khromyak_58{digits}@gmail.com"

    @classmethod
    def generate_password(cls):
        """Валидный пароль: 8–12 символов, буквы и цифры."""
        length = random.randint(8, 12)
        chars = string.ascii_letters + string.digits
        return "".join(random.choice(chars) for _ in range(length))