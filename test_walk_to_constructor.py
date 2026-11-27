from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

driver.get("https://stellarburgers.education-services.ru/login")

email = driver.find_element(By.XPATH, "//label[text()='Email']/parent::div//input").send_keys('misha_khromyak_58111@gmail.com') 
password = driver.find_element(By.NAME, 'Пароль').send_keys('123456')

driver.find_element(By.XPATH, "html/body/div/div/header/nav/a/p[text()='Личный Кабинет']").click() #Переход в личный кабинет 

# Найди кнопку "Конструктор" и кликни по ней
driver.find_element(By.XPATH, "html/body/div/div/header/nav/ul/li/a/p[text()='Конструктор']").click()

wait = WebDriverWait(driver, 10)
text_complit_burger = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[text() = 'Соберите бургер']"))) #проверка успешного входа (отображение главной страницы)
assert text_complit_burger.text  == 'Соберите бургер'

#Нажатие кнопки "Булки"
bulka= driver.find_element(By.XPATH, "html/body/div/div/main/section/div/div/span[contains(@class,'text_type_main-default') and contains(text(),'Булки')]")
driver.execute_script("arguments[0].click();",bulka)
assert "tab_tab_type_current" in driver.find_element(By.XPATH, "html/body/div/div/main/section/div/div[contains(@class,'tab_tab_type_current__2BEPc')]").get_attribute("class")


#Нажатие кнопки "Соусы"
wait2 = WebDriverWait(driver, 10)
souce = wait2.until(EC.element_to_be_clickable((By.XPATH, "html/body/div/div/main/section/div/div/span[contains(@class,'text_type_main-default') and contains(text(), 'Соусы')]")))
driver.execute_script("arguments[0].click();",souce)
WebDriverWait(driver, 10)
assert "tab_tab_type_current" in driver.find_element(By.XPATH, "//span[normalize-space()='Соусы']/parent::div").get_attribute("class")

#Нажатие кнопки "Начинки"
nachinka= driver.find_element(By.XPATH, "html/body/div/div/main/section/div/div/span[contains(@class,'text_type_main-default') and contains(text(),'Начинки')]")
driver.execute_script("arguments[0].click();",nachinka)
assert "tab_tab_type_current" in driver.find_element(By.XPATH, "//span[normalize-space()='Начинки']/parent::div").get_attribute("class")

# Закрой браузер
driver.quit()