# Sprint_5
final project 5 sprint

# Проект автоматизации тестирования онлайн-кинотеатра
1. Основа для написания автотестов — фреймворк pytest.
2. Установить зависимости — 
3. Команда для запуска — 

# Перечень проверок
1. test_exit.py - проверка выхода при нажатии кнопки «Выйти» в личном кабинете
2. test_inter_buttom_1 - Проверка входа по кнопке «Войти в аккаунт» на главной
3. test_inter_buttom_2 - Проверка входа через кнопку «Личный кабинет»
4. test_inter_buttom_3 - Проверка входа через кнопку в форме регистрации
5. test_inter_buttom_4 - Проверка входа через кнопку в форме восстановления пароля
6. test_perehod_v_constructor1 - Проверка перехода из личного кабинета по клику на «Конструктор»
7. test_perehod_v_constructor2 - Проверка перехода из личного кабинета по клику на логотип Stellar Burgers
8. test_perehod_v_person_cabinet - Проверка перехода по клику на «Личный кабинет»
9. test_walk_to_constructor - Проверка работы перехода к разделам:«Булки»,«Соусы»,«Начинки».
10. test_wrong_pas_reg - Ошибка регистрации для некорректного пароля (5 символов).

# Перечень локаторов
1. NAME-(XPath, //div[label[text()='Имя']]/input): находит поле ввода имени (input внутри div с label «Имя»)
2. EMAIL_INPUT-(XPath, //label[text()='Email']/parent::div//input): находит поле ввода почты (от label «Email» поднимается к родителю и спускается к input)
3. PASSWORD_INPUT-(NAME, Пароль): находит поле ввода пароля по атрибуту name
4. REGISTER_BUTTON-(XPath, html/body/div/div/main/div/form/button): находит кнопку «Зарегистрироваться» по абсолютному пути
5. TEXT_ERROR-(XPath, //p[normalize-space()='Некорректный пароль']): находит сообщение об ошибке «Некорректный пароль»
6. LOGIN_BUTTON-(XPath, html/body/div/div/main/div/div/p/a[text()='Войти']): находит ссылку «Войти» под формой авторизации
7. PERSONAL_ACCOUNT-(XPath, html/body/div/div/header/nav/a/p[text()='Личный Кабинет']): находит ссылку «Личный Кабинет» в шапке сайта
8. CONSTRUCTOR_LINK-(XPath, //p[text()='Конструктор']): находит ссылку «Конструктор» в навигации
9. LOGO-(CLASS_NAME, AppHeader_header__logo): находит логотип «Stellar Burgers» по классу
10.LOGOUT_BUTTON-(XPath, //button[contains(@class, 'Account_button') and text()='Выход']): находит кнопку «Выход» по классу и тексту
11.PROFILE_LINK-(CSS_SELECTOR, a[href='/account/profile']): находит ссылку на профиль по атрибуту href
12.LOGIN_LINK-(XPath, html/body/div/div/main/div/div/p/a[text()='Войти']): находит ссылку «Войти» на странице восстановления пароля
13.LOGIN_TO_ACCOUNT_BUTTON-(XPath, html/body/div/div/main/section/div/button[text()='Войти в аккаунт']): находит кнопку «Войти в аккаунт» на главной странице
14.TAB_SOUСЕ-(XPath, //div[contains(@class, 'tab_tab') and .//span[normalize-space()='Соусы']]): находит вкладку «Соусы» (контейнер div с текстом «Соусы»)
15.TAB_BULKI-(XPath, //div[contains(@class, 'tab_tab') and .//span[normalize-space()='Булки']]): находит вкладку «Булки» (контейнер div с текстом «Булки»)
16.TAB_NACINKI-(XPath, html/body/div/div/main/section/div/div/span[contains(@class,'text_type_main-default') and contains(text(),'Начинки')]): находит элемент с текстом «Начинки» по абсолютному пути и классу
17.BURGER_BUILDER_TITLE-(XPath, //h1[text() = 'Соберите бургер']): находит заголовок «Соберите бургер» как признак главной страницы
