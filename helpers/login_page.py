from playwright.sync_api import Page, expect
class LoginLocators:
    username_field = '#username'
    password_field = '#password'
    submit_button = '#kc-login'
    success_url_mask = "**/campaigns"
    create_campaign_button = ".button_type_primary"
    error_locator = "#input-error"
    blocked_user_error_locator = ".pf-c-alert__title"
    forbidden_error = ".mfui-content-view__title"
    profile_button = "div[data-test='profile-menu']"
    title_auth_page = "#kc-page-title"
    new_password_field = '#password-new'
    confirm_new_password_field = '#password-confirm'
    checkbox_logout_from_other_devices = '#logout-sessions'

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def enter_username(self, username: str):
        self.page.fill(LoginLocators.username_field, username)

    def enter_password(self, password: str):
        self.page.fill(LoginLocators.password_field, password)

    def click_login_button(self):
        self.page.click(LoginLocators.submit_button)

    def is_logged_in(self):
        self.page.wait_for_url(LoginLocators.success_url_mask, wait_until="domcontentloaded")
        self.page.wait_for_selector(LoginLocators.create_campaign_button)
        return self.page.is_visible(LoginLocators.create_campaign_button)

    def click_logout_button(self):
        self.page.click(LoginLocators.profile_button)
        self.page.locator(':text-is("Выйти")').click()

    def is_logout_page(self):
        locator = self.page.locator(LoginLocators.title_auth_page)
        expect(locator).to_contain_text("Вход", timeout=10000)
