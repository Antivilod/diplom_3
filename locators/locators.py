from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопки навигации
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")

    # Ингредиенты
    INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient')]")
    BUN_INGREDIENT = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient')])[1]")
    INGREDIENT_COUNTER = (By.XPATH, ".//*[contains(@class, 'counter')]")
    INGREDIENT_DETAILS_POPUP = (By.XPATH, "//section[contains(@class, 'Modal_modal')]//h2[text()='Детали ингредиента']")
    POPUP_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal')]//button[contains(@class, 'close')]")

    # Конструктор бургера
    BUN_TOP = (By.XPATH, "//span[text()='Перетяните булочку сюда (верх)']")
    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shaded')]")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    SHOW_HIDE_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon')]")
    PASSWORD_FIELD_ACTIVE = (By.XPATH, "//div[contains(@class, 'input_status_active')]")
    # Дополнительные локаторы для страницы сброса пароля
    CODE_INPUT = (By.XPATH, "//input[@name='code']")  # поле для ввода кода из письма
    NEW_PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")
    # Оверлей, который может мешать клику
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")


class ProfilePageLocators:
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ORDER_IN_HISTORY = (By.CSS_SELECTOR, "a[href*='/account/order-history/'], li[class*='OrderHistory_listItem']")


class OrderFeedPageLocators:
    ORDER_CARD = (By.CSS_SELECTOR, "a[href*='/feed/'], li[class*='OrderHistory_listItem']")
    ORDER_DETAILS_POPUP = (By.XPATH, "//section[contains(@class, 'Modal_modal')]//p[text()='Cостав']")
    COUNTER_TOTAL = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    COUNTER_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]/li")