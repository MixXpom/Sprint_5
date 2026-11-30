from locators import RegisterForm
from urls import URL_REGISTER
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC


class TestRegistration:
    def test_register_with_invalid_password(driver, wait, user):
        driver.get(URL_REGISTER)

        login = UserGenerator.generate_login()
        driver.find_element(*RegisterForm.NAME_INPUT).send_keys("Миша")
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*RegisterForm.PASSWORD_INPUT).send_keys("12345")  # короткий пароль


    # Найди кнопку "Зарегистрироваться" и кликни по ней
        register_btn = wait.until(EC.element_to_be_clickable(RegisterForm.REGISTER_BUTTON))
        register_btn.click()

    # Проверь атрибут Текст ошибки ввода длины пароля
        text_error = driver.find_element(RegisterForm.TEXT_ERROR).text
        assert text_error == 'Некорректный пароль'

    def test_register_new_user(driver, wait, user):

        driver.get(URL_REGISTER)

    # Ввод данных для регистрации
        name_input = driver.find_element(*RegisterForm.NAME_INPUT)
        name_input.clear()
        name_input.send_keys("Миша")

        email_input = driver.find_element(*RegisterForm.EMAIL_INPUT)
        email_input.clear()
        login = UserGenerator.generate_login()        
        email_input.send_keys(login)
        
        password_input = driver.find_element(*RegisterForm.PASSWORD_INPUT)
        password = UserGenerator.generate_password()
        password_input.clear()
        password_input.send_keys(password)

    # Найди кнопку "Регистрироваться" и кликни по ней
        driver.find_element(RegisterForm.REGISTER_BUTTON).click()
        
    # Дождаться перехода на страницу логина после успешной регистрации
        wait.until(EC.url_contains("/login"))

        