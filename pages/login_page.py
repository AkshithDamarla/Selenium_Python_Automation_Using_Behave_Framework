from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from pages.Inventory_page import InventoryPage
from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    username_locator= (By.XPATH, "//input[@id='user-name']")
    password_locator= (By.XPATH, "//input[@id='password']")
    login_btn_locator=(By.XPATH, "//input[@id='login-button']")
    login_error_msg_locator = (By.CSS_SELECTOR, ".error-message-container.error")

    def input_username(self, username):
        self.send_keys(LoginPage.username_locator, username)

    def input_password(self, password):
        self.send_keys(LoginPage.password_locator, password)

    def click_on_login_btn(self):
        self.click_element(LoginPage.login_btn_locator)

    def get_login_error_msg(self):
        return self.get_text(LoginPage.login_error_msg_locator)

    def login(self, username, password):
        self.input_username(username)
        self.input_password(password)
        self.click_on_login_btn()
