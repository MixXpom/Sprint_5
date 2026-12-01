from selenium.webdriver.common.by import By

class RegisterForm:
    """Локаторы страницы Регистрации."""
    NAME = (By.XPATH, "//div[label[text()='Имя']]/input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div//input")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']")
    TEXT_ERROR = (By.XPATH, "//p[normalize-space()='Некорректный пароль']")
    LOGIN_LINK = (By.CLASS_NAME, "Auth_link__1fOlj")

class LoginPage:
    """Локаторы страницы авторизации."""
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div//input")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")


class HeaderPage:
    """Локаторы шапки сайта."""
    PERSONAL_ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    LOGO = (By.CLASS_NAME, "AppHeader_header__logo")


class ProfilePage:
    """Локаторы страницы личного кабинета."""
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button') and text()='Выход']")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div//input")
    PROFILE_LINK = (By.CSS_SELECTOR, "a[href='/account/profile']")

class PasswordRecoveryPage:
    """Локаторы страницы восстановления пароля."""
    LOGIN_LINK = (By.CLASS_NAME, "Auth_link__1fOlj")

class ConstructorPage:
    """Локаторы страницы конструктора (главная)."""
    LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    TAB_SOUСE = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[normalize-space()='Соусы']]")
    TAB_BULKI = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[normalize-space()='Булки']]")
    TAB_NACINKI = (By.XPATH, "//span[contains(@class,'text_type_main-default') and contains(text(),'Начинки')]")
    BURGER_BUILDER_TITLE = (By.XPATH, "//h1[text() = 'Соберите бургер']")