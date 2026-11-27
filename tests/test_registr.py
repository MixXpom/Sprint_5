from locators import RegisterForm
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def test_register_new_user(driver, wait):

    driver.get("https://stellarburgers.education-services.ru/register")

# Ввод данных для регистрации
    driver.find_element(*RegisterForm.NAME_INPUT).send_keys("Миша")
    driver.find_element(*RegisterForm.EMAIL_INPUT).send_keys("misha_khromyak_58111@gmail.com")
    driver.find_element(*RegisterForm.PASSWORD_INPUT).send_keys("123456")

# Найди кнопку "Регистрироваться" и кликни по ней
    driver.find_element(RegisterForm.REGISTER_BUTTON).click()
    
# Дождаться перехода на страницу логина после успешной регистрации
    wait.until(EC.url_contains("/login"))