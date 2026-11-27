from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

driver.get("https://stellarburgers.education-services.ru/account/profile")

email = driver.find_element(By.XPATH, "//label[text()='Email']/parent::div//input").send_keys('misha_khromyak_58111@gmail.com') 
password = driver.find_element(By.NAME, 'Пароль').send_keys('123456')

driver.find_element(By.XPATH, "html/body/div/div/header/nav/a/p[text()='Личный Кабинет']").click() #Переход в личный кабинет 

# Найди кнопку "Конструктор" и кликни по ней
driver.find_element(By.XPATH, "html/body/div/div/header/nav/ul/li/a/p[text()='Конструктор']").click()

wait = WebDriverWait(driver, 10)
text_complit_burger = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = 'Соберите бургер']"))) #проверка успешного входа (отображение главной страницы)

assert text_complit_burger.text  == 'Соберите бургер'


# Закрой браузер
driver.quit()