from playwright.sync_api import expect
from helpers.login_page import LoginPage
import allure
from helpers.credentials import LoginCredentials as Cred


INVALID_LOGIN = Cred.invalid_login
INVALID_PASSWORD = Cred.invalid_password
BLOCKED_USER_LOGIN = Cred.blocked_user_login
BLOCKED_USER_PASSWORD = Cred.blocked_user_password
ADMIN_ACCOUNT_LOGIN = Cred.admin_account_login
ADMIN_ACCOUNT_PASSWORD = Cred.admin_account_password
MODERATOR_ACCOUNT_LOGIN = Cred.moderator_account_login
MODERATOR_ACCOUNT_PASSWORD = Cred.moderator_account_password
SUPPORT_ACCOUNT_LOGIN = Cred.support_account_login
SUPPORT_ACCOUNT_PASSWORD = Cred.support_account_password
NEW_PASSWORD = Cred.new_password

@allure.feature("Авторизация в ЛК")
@allure.story('Успешная авторизация админа клиента')
def test_success_auth(chromium):
        login = LoginPage(chromium)
        with allure.step("Ввод пароля"):
                login.enter_password(ADMIN_ACCOUNT_PASSWORD)
        with allure.step("Ввод логина"):
                login.enter_username(ADMIN_ACCOUNT_LOGIN)
        with allure.step("Нажать Войти"):
                login.click_login_button()
        with allure.step("Проверка входа"):
                assert login.is_logged_in()
        with allure.step("Выход из аккаунта"):
                login.click_logout_button()
        with allure.step("Проверка редиректа на страницу авторизации"):
                login.is_logout_page()
