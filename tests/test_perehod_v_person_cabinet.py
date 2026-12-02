from urls import BASE_URL, URL_REGISTER, URL_LOGIN
from generators import UserGenerator
from locators import HeaderPage, LoginPage, ProfilePage, RegisterForm
from selenium.webdriver.support import expected_conditions as EC

class TestNavigation:
    def test_profile_section_visible_after_login(self, driver, wait):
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
                        
              
        driver.get(BASE_URL)

        # Переход в личный кабинет с главной — открывается форма логина
        account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
        account_link.click()

        # Авторизация
        wait.until(EC.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(login)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        # Повторный переход в личный кабинет
        account_link = wait.until(EC.element_to_be_clickable(HeaderPage.PERSONAL_ACCOUNT))
        account_link.click()

        # На странице кабинета видна ссылка «Профиль»
       
        assert wait.until(EC.visibility_of_element_located(ProfilePage.PROFILE_LINK)).is_displayed(), "После входа раздел «Профиль» не отображается в личном кабинете"
        
