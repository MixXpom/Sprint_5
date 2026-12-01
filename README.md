# Sprint_5
Final project 5 sprint

# Проект автоматизации тестирования сервиса Stellar Burgers
1. Основа для написания автотестов — фреймворк pytest.
2. Установить зависимости — 
3. Команда для запуска —  pytest tests/... -v

# Перечеь вспомогательных файлов
1. conftest.py - содержит фикстуры драйвера, генерации логина и пароля, ожидания
2. urls.py - содержит url ссылки на страницы  
3. locators.py - содежит локаторы для кнопки, поля, текст сервиса Stellar Burgers(описаны ниже)
4. generator.py - Генерирует случайные данные пользователя для тестов

# Перечень проверок
1. test_exit.py - проверка выхода при нажатии кнопки «Выйти» в личном кабинете;
2. test_login_4_buttom - Проверка входа по кнопке «Войти в аккаунт» на главной, проверка входа через кнопку «Личный кабинет»,проверка входа через кнопку в форме регистрации, проверка входа через кнопку в форме восстановления пароля;
3. test_perehod_from_person_cab - Проверка перехода из личного кабинета по клику на «Конструктор», Проверка перехода из личного кабинета по клику на логотип Stellar Burgers;
4. test_perehod_v_person_cabinet - Проверка перехода по клику на «Личный кабинет»
5. test_walk_to_constructor - Проверка работы перехода к разделам:«Булки»,«Соусы»,«Начинки».
6. test_registration - Проверка успешной регистрации. Проверка наличие ошибки регистрации для некорректного пароля (5 символов).

# Перечень локаторов
1. NAME - (XPath, //div[label[text()='Имя']]/input): находит поле ввода имени (input внутри div с label «Имя»)
2. EMAIL_INPUT - (XPath, //label[text()='Email']/parent::div//input): находит поле ввода почты (от label «Email» поднимается к родителю и спускается к input)
3. PASSWORD_INPUT - (NAME, 'Пароль'): находит поле ввода пароля по атрибуту name
4. REGISTER_BUTTON - (By.XPATH, "//button[normalize-space()='Зарегистрироваться']")): находит кнопку «Зарегистрироваться»
5. TEXT_ERROR - (XPath, //p[normalize-space()='Некорректный пароль']): находит сообщение об ошибке «Некорректный пароль»
6. LOGIN_BUTTON - (XPath, //a[text()='Войти']): находит ссылку «Войти» под формой авторизации
7. PERSONAL_ACCOUNT - (XPath, //p[text()='Личный Кабинет']): находит ссылку «Личный Кабинет» в шапке сайта
8. CONSTRUCTOR_LINK - (XPath, //p[text()='Конструктор']): находит ссылку «Конструктор» в навигации
9. LOGO - (CLASS_NAME, AppHeader_header__logo): находит логотип «Stellar Burgers» по классу
10.LOGOUT_BUTTON - (XPath, //button[contains(@class, 'Account_button') and text()='Выход']): находит кнопку «Выход» по классу и тексту
11.PROFILE_LINK - (CSS_SELECTOR, a[href='/account/profile']): находит ссылку на профиль по атрибуту href
12.LOGIN_LINK - (XPath, //a[text()='Войти']): находит ссылку «Войти» на странице восстановления пароля
13.LOGIN_TO_ACCOUNT_BUTTON -(XPath, //button[text()='Войти в аккаунт']): находит кнопку «Войти в аккаунт» на главной странице
14.TAB_SOUСЕ - (XPath, //div[contains(@class, 'tab_tab') and .//span[normalize-space()='Соусы']]): находит вкладку «Соусы» (контейнер div с текстом «Соусы»)
15.TAB_BULKI - (XPath, //div[contains(@class, 'tab_tab') and .//span[normalize-space()='Булки']]): находит вкладку «Булки» (контейнер div с текстом «Булки»)
16.TAB_NACINKI - (XPath, html/body/div/div/main/section/div/div/span[contains(@class,'text_type_main-default') and contains(text(),'Начинки')]): находит элемент с текстом «Начинки»
17.BURGER_BUILDER_TITLE - (XPath, //h1[text() = 'Соберите бургер']): находит заголовок «Соберите бургер» как признак главной страницы
