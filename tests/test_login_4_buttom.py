from urls import BASE_URL, URL_REGISTER, URL_FORGOT_PAS
from generators import UserGenerator
from locators import ConstructorPage, PasswordRecoveryPage, LoginPage, HeaderPage, RegisterPage
from selenium.webdriver.support import expected_conditions as EC

class TestLogin:
    #Тесты входа с разных страниц.

    def test_login_from_main_page(driver, wait):
        driver.get(BASE_URL)

 # Клик по кнопке «Войти в аккаунт» на главной
        login_btn = wait.until(EC.element_to_be_clickable(ConstructorPage.LOGIN_TO_ACCOUNT_BUTTON))
        login_btn.click()

# Авторизация
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

 # Успешный вход: пользователь снова на главной, видна ссылка «Конструктор»
        wait.until(EC.visibility_of_element_located(HeaderPage.CONSTRUCTOR_LINK))
        constructor_link = driver.find_element(HeaderPage.CONSTRUCTOR_LINKt)
        assert constructor_link.is_displayed(), "Элемент «Конструктор» не отображается"
    
    def test_login_via_personal_cabinet(driver, wait):
        driver.get(BASE_URL)

        account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
        account_link.click()

# Авторизация
        email_input = wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

 # Успешный вход: пользователь снова на главной, видна ссылка «Конструктор»
        wait.until(EC.visibility_of_element_located(HeaderPage.CONSTRUCTOR_LINK))
        constructor_link = driver.find_element(HeaderPage.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed(), "Элемент «Конструктор» не отображается"

    def test_login_via_register_page(driver, wait):
        driver.get(URL_REGISTER)

    # Клик по ссылке «Войти» на странице регистрации
        login_link = wait.until(EC.element_to_be_clickable(RegisterPage.LOGIN_LINK))
        login_link.click()

    # Авторизация
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click())
    
     # Успешный вход: пользователь снова на главной, видна ссылка «Конструктор»
        wait.until(EC.visibility_of_element_located(HeaderPage.CONSTRUCTOR_LINK))
        constructor_link = driver.find_element(HeaderPage.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed(), "Элемент «Конструктор» не отображается"

    def test_login_via_forgot_password_page(driver, wait, user):
        driver.get(URL_FORGOT_PAS)

    # Клик по ссылке «Войти» на странице восстановления пароля
        login_link = wait.until(EC.element_to_be_clickable(PasswordRecoveryPage.LOGIN_LINK))
        login_link.click()

    # Авторизация
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        login = UserGenerator.generate_login()
        password = UserGenerator.generate_password()
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

     # Успешный вход: пользователь снова на главной, видна ссылка «Конструктор»
        wait.until(EC.visibility_of_element_located(HeaderPage.CONSTRUCTOR_LINK))
        constructor_link = driver.find_element(HeaderPage.CONSTRUCTOR_LINK)
        assert constructor_link.is_displayed(), "Элемент «Конструктор» не отображается"