from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://stellarburgers.education-services.ru/register")

name = driver.find_element(By.XPATH, "//div[label[text()='Имя']]/input").send_keys('Миша') # ввод имени в поле Имя
email = driver.find_element(By.XPATH, "//label[text()='Email']/parent::div//input").send_keys('misha_khromyak_58111@gmail.com')  # Поле почты

password = driver.find_element(By.NAME, 'Пароль').send_keys('12345')  #поле пороля


# Найди кнопку "Войти" и кликни по ней
driver.find_element(By.XPATH, "html/body/div/div/main/div/form/button").click()
WebDriverWait(driver, 3)

# Проверь атрибут placeholder для каждого элемента
text_error = driver.find_element(By.XPATH, "//p[normalize-space()='Некорректный пароль']").text
assert text_error == 'Некорректный пароль'
# Закрой браузер
driver.quit()