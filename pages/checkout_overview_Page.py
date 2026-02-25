from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_complete_Page import CheckoutCompletePage


class CheckoutOverviewPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    finish_btn_locator = (By.CSS_SELECTOR, "button[id='finish']")

    def click_on_finish_btn(self):
        self.click_element(CheckoutOverviewPage.finish_btn_locator)
        return CheckoutCompletePage(self.driver)
