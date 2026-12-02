from locators import RegisterForm, LoginPage
from urls import URL_REGISTER, URL_LOGIN
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC


class TestRegistration:
    def test_register_with_invalid_password(self, driver, wait):
        driver.get(URL_REGISTER)

        login = UserGenerator.generate_login()
        driver.find_element(*RegisterForm.NAME).send_keys("Миша")
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*RegisterForm.PASSWORD_INPUT).send_keys("12345")  # короткий пароль

    # Найди кнопку "Зарегистрироваться" и кликни по ней
        register_btn = wait.until(EC.element_to_be_clickable(RegisterForm.REGISTER_BUTTON))
        register_btn.click()

    # Проверь атрибут Текст ошибки ввода длины пароля
        assert wait.until(EC.visibility_of_element_located(RegisterForm.TEXT_ERROR)).is_displayed(), "Ошибка «Некорректный пароль» не отображается"

    def test_register_new_user(self, driver, wait):

        driver.get(URL_REGISTER)

    # Ввод данных для регистрации
        name_input = driver.find_element(*RegisterForm.NAME)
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
        driver.find_element(*RegisterForm.REGISTER_BUTTON).click()
        
    # Дождаться перехода на страницу логина после успешной регистрации
        assert  wait.until(EC.url_to_be(URL_LOGIN)), "После регистрации не открылась страница входа"
        