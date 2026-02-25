from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.cart_page import CartPage
from utilities.custom_logger import LogGen


class InventoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    logger = LogGen.loggen()

    login_success_locator = (By.XPATH, "//span[@class='title']")
    dropdown_locator = (By.XPATH, "//select[@class='product_sort_container']")
    item_locator = (By.XPATH, "//div[@class='inventory_item']")
    item_price_locator = (By.XPATH, "//div[@class = 'inventory_item_price']")
    item_add_btn_locator = (By.XPATH, "//button[@class='btn btn_primary btn_small btn_inventory ']")
    cart_num_locator = (By.XPATH, "//span[@class='shopping_cart_badge']")
    cart_locator = (By.XPATH, "//a[@class='shopping_cart_link']")
    page_header_locator = (By.XPATH, "//span[@class='title']")
    product_name_add_btn_locator = "//div[text()='{}']/ancestor::div[@class='inventory_item']//button"

    def add_to_cart_by_product_name(self, product_name):

        add_btn_locator = (By.XPATH, self.product_name_add_btn_locator.format(product_name))
        self.click_element(add_btn_locator)



    def is_sorted_products_desc(self):
        item_prices = self.find_elements(InventoryPage.item_price_locator)

        item_prices = [float(item_price.text.strip('$')) for item_price in item_prices]

        print(item_prices)
        if all(item_prices[i] >= item_prices[i + 1] for i in range(len(item_prices) - 1)):
            return True
        else:
            return False


    def is_inventory_page_loaded(self):
        return "inventory" in self.driver.current_url

    def get_page_header(self):
        return self.driver.find_element(*InventoryPage.page_header_locator).text

    def retrieve_login_success_info(self):
        element = WebDriverWait(self.driver, 10) \
            .until(EC.visibility_of_element_located(InventoryPage.login_success_locator))
        return element.text

    def click_on_sort_hightolow(self):
        dropdown_element = self.get_element(InventoryPage.dropdown_locator)
        dropdown = Select(dropdown_element)
        dropdown.select_by_visible_text("Price (high to low)")

    def click_on_sort_lowtohigh(self):
        dropdown_element = self.driver.find_element(*InventoryPage.dropdown_locator)
        dropdown = Select(dropdown_element)
        dropdown.select_by_visible_text("Price (low to high)")

    def add_item_in_range(self, low, high):

        items = self.driver.find_elements(*InventoryPage.item_locator)
        count = 0
        for item in items:
            price_text = item.find_element(By.CLASS_NAME, "inventory_item_price").text
            price = float(price_text.replace("$", ""))

            self.logger.info(f"Found item with price ${price}. Adding to cart.")
            # 4. Find the button INSIDE the same container
            item.find_element(By.TAG_NAME, "button").click()
            count += 1

    def validate_sort(self):

        items_prices_list = self.driver.find_elements(*InventoryPage.item_price_locator)
        prices = []
        for item in items_prices_list:
            prices.append(item.text[1:])

        print(prices)
        assert float(prices[0]) > float(prices[-1])

    def add_items_into_cart(self, count=2):

        self.logger.info(f"starting to add {count} items to the cart...")

        # items = self.driver.find_elements(By.CLASS_NAME, "inventory_item")
        # self.logger.info(f"Detected {len(items)} items on page.")

        items = self.driver.find_elements(*InventoryPage.item_add_btn_locator)
        self.logger.info(f"Detected {len(items)} in the Inventory Page")
        if items:
            for i in range(0, count):
                self.logger.debug(f"Adding item {i} to the cart")
                items[i].click()
                self.logger.info(f"successfully added item {i} to the cart")

        else:
            print('items add btn list is empty')

    def get_cart_count(self):

        elements = self.driver.find_elements(*InventoryPage.cart_num_locator)

        if not elements:
            self.logger.info("Cart badge not present — cart is empty")
            return "0"

        cart_num_badge = elements[0].text
        self.logger.info(f"Detected no. of items added to cart - {cart_num_badge}")
        return cart_num_badge

    def click_on_cart(self):
        self.click_element(InventoryPage.cart_locator)
        return CartPage(self.driver)
