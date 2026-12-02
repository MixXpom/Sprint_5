from locators import RegisterForm
from selenium.webdriver.support import expected_conditions as EC


def test_register_with_invalid_password(driver, wait, user):
    driver.get("https://stellarburgers.education-services.ru/register")

    driver.find_element(*RegisterForm.NAME_INPUT).send_keys("Миша")
    driver.find_element(*RegisterForm.EMAIL_INPUT).send_keys(user["login"])
    driver.find_element(*RegisterForm.PASSWORD_INPUT).send_keys("12345")  # короткий пароль


# Найди кнопку "Зарегистрироваться" и кликни по ней
    register_btn = wait.until(EC.element_to_be_clickable(RegisterForm.REGISTER_BUTTON))
    register_btn.click()

# Проверь атрибут Текст ошибки ввода длины пароля
    text_error = driver.find_element(RegisterForm.TEXT_ERROR).text
    assert text_error == 'Некорректный пароль'
