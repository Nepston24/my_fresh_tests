import pytest
from playwright.sync_api import sync_playwright
from helpers.login_page import LoginPage
from helpers.credentials import LoginCredentials


@pytest.fixture()
def chromium():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=500, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://avcp--develop.kvcd.ru")
        yield page
        browser.close()

@pytest.fixture()
def chromium_with_auth():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, slow_mo=500, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://avcp--develop.kvcd.ru")
        login = LoginPage(page)
        login.enter_username(LoginCredentials.admin_account_login)
        login.enter_password(LoginCredentials.admin_account_password)
        login.click_login_button()
        login.is_logged_in()
        yield page
        browser.close()
