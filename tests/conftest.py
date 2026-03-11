import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from helpers import create_user_via_api, delete_user_via_api


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("--browser")
    if browser_name == "chrome":
        # Путь из which chromedriver
        service = ChromeService(executable_path="/usr/local/bin/chromedriver")
        driver = webdriver.Chrome(service=service)
    elif browser_name == "firefox":
        # Путь из which geckodriver
        service = FirefoxService(executable_path="/snap/bin/geckodriver")
        driver = webdriver.Firefox(service=service)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def user():
    """Создаёт пользователя через API и возвращает его данные."""
    user_data = create_user_via_api()
    assert user_data is not None, "Failed to create user via API"
    yield user_data
    delete_user_via_api(user_data["access_token"])


@pytest.fixture
def logged_in_user(browser, user):
    """Возвращает пользователя и выполняет его логин на сайте."""
    from pages.login_page import LoginPage
    from data import URL_LOGIN

    browser.get(URL_LOGIN)
    login_page = LoginPage(browser)
    login_page.login(user["email"], user["password"])
    return user