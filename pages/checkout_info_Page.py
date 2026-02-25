from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_overview_Page import CheckoutOverviewPage


class CheckoutInfoPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    firstname_locator= (By.CSS_SELECTOR, "input[id='first-name']")
    lastname_locator= (By.CSS_SELECTOR, "input[id='last-name']")
    postal_code_locator= (By.CSS_SELECTOR, "input[id='postal-code']")
    continue_btn_locator= (By.CSS_SELECTOR, "input[id='continue']")

    def fill_the_delivery_info(self, firstname, lastname, postalcode):

        self.send_keys(CheckoutInfoPage.firstname_locator, firstname)
        self.send_keys(CheckoutInfoPage.lastname_locator, lastname)
        self.send_keys(CheckoutInfoPage.postal_code_locator, postalcode)

        self.click_element(CheckoutInfoPage.continue_btn_locator)
        return CheckoutOverviewPage(self.driver)

