from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    success_msg_locator = (By.XPATH, "//h2[text()='Thank you for your order!']")

    def retrieve_success_msg(self):
        return self.get_text(CheckoutCompletePage.success_msg_locator)
