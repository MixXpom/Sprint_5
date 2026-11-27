from selenium.webdriver.common.by import By

class registration_form:
    """Локаторы страницы Регистрации."""
    NAME = (By.XPATH, "//div[label[text()='Имя']]/input")
    EMAIL = (By.XPATH, "//label[text()='Email']/parent::div//input")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    REGISTR_BUTTON = (By.XPATH, "html/body/div/div/main/div/form/button")


class LoginPage:
    """Локаторы страницы авторизации."""
    EMAIL = (By.XPATH, "//label[text()='Email']/parent::div//input")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "html/body/div/div/main/div/div/p/a[text()='Войти']")


class HeaderPage:
    """Локаторы шапки сайта."""
    PERSONAL_ACCOUNT = (By.XPATH, "html/body/div/div/header/nav/a/p[text()='Личный Кабинет']")


class ProfilePage:
    """Локаторы страницы личного кабинета."""
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button') and text()='Выход']")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div//input")


class ConstructorPage:
    """Локаторы страницы конструктора (главная)."""
    TAB_SOUSES = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab') and .//span[normalize-space()='Соусы']]")
    TAB_BULKI = (By.XPATH,"//div[contains(@class, 'tab_tab') and .//span[normalize-space()='Булки']]")