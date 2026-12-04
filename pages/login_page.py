from pages.base_page import BasePage


class LoginPage(BasePage):
    path = "/auth/login"

    def login(self, email: str, password: str):
        self.test_id("email").fill(email)
        self.test_id("password").fill(password)
        self.test_id("login-submit").click()

    @property
    def error(self):
        return self.test_id("login-error")

    @property
    def email_error(self):
        return self.test_id("email-error")

    @property
    def password_error(self):
        return self.test_id("password-error")

    @property
    def page_title(self):
        return self.test_id("page-title")
