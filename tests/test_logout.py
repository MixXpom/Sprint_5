from locators import LoginPage, HeaderPage, ProfilePage, RegisterForm
from urls import URL_LOGIN, URL_REGISTER
from generators import UserGenerator
from selenium.webdriver.support import expected_conditions as EC


class TestLogout:
    def test_logout(self, driver, wait):

        driver.get(URL_REGISTER)
        login = UserGenerator.generate_login()   # если generate_login возвращает полный email
        password = UserGenerator.generate_password()

        name_input = driver.find_element(*RegisterForm.NAME)
        name_input.clear()
        name_input.send_keys("Миша")

        email_input = driver.find_element(*RegisterForm.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(login)

        password_input = driver.find_element(*RegisterForm.PASSWORD_INPUT)
        password_input.clear()
        password_input.send_keys(password)

        driver.find_element(*RegisterForm.REGISTER_BUTTON).click()
        wait.until(EC.url_contains("/login"))

        # Выходим и заходим заново через страницу логина
        driver.get(URL_LOGIN)
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()
    


    #Переход в личный кабинет 
        driver.find_element(*HeaderPage.PERSONAL_ACCOUNT).click() 

    # Найди кнопку "Выход" и кликни по ней
        wait.until(EC.visibility_of_element_located((ProfilePage.LOGOUT_BUTTON)))
        driver.find_element(*ProfilePage.LOGOUT_BUTTON).click()

    #проверка успешного выхода (отображение главной страницы)

        
        assert wait.until(EC.visibility_of_element_located((ProfilePage.EMAIL_INPUT))).get_attribute("value") == ""
