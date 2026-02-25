from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.checkout_info_Page import CheckoutInfoPage


class CartPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    checkout_btn_locator = (By.CSS_SELECTOR, "button[id='checkout']")
    prod_name_locator =  "//div[text()='{}']"

    def is_cart_page(self):
        return "cart" in self.driver.current_url

    def click_on_checkout_btn(self):
        # WebDriverWait(self.driver, 10) \
        #     .until(EC.visibility_of_element_located(CartPage.checkout_btn_locator)).click()
        self.click_element(CartPage.checkout_btn_locator)
        return CheckoutInfoPage(self.driver)

    def is_prod_with_name_present(self, product_name):
        formatted_locator = (By.XPATH,self.prod_name_locator.format(product_name))
        return self.get_text(formatted_locator) == product_name