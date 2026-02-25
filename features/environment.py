import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.Inventory_page import InventoryPage
from pages.login_page import LoginPage
from utilities.readProperties import ReadConfig
from utilities.custom_logger import LogGen
import os
import allure
from allure_commons.types import AttachmentType


def before_all(context):
    context.logger = LogGen.loggen()


def before_scenario(context, scenario):
    # Load configuration and logger
    context.logger = LogGen.loggen()
    context.baseURL = ReadConfig.getApplicationURL()

    chrome_options = Options()

    # Disable password manager completely
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2
    }

    chrome_options.add_experimental_option("prefs", prefs)

    chrome_options.add_argument("--disable-save-password-bubble")
    chrome_options.add_argument("--disable-password-generation")
    chrome_options.add_argument("--disable-features=PasswordCheck")
    chrome_options.add_argument("--disable-features=AutofillServerCommunication")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-popup-blocking")

    chrome_options.add_argument("--start-maximized")

    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.maximize_window()

    context.login_page = LoginPage(context.driver)
    context.inventory_page = InventoryPage(context.driver)

    # context.driver.implicitly_wait(10)
    context.logger.info(f"--- Scenario Started: {scenario.name} ---")


def after_step(context, step):
    """
    Take screenshot automatically on step failure
    """

    if step.status == "failed":
        # Create screenshots folder if not exists
        screenshots_dir = os.path.join(os.getcwd(), "reports", "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)

        # Clean step name (remove unsafe characters)
        safe_step_name = step.name.replace(" ", "_").replace("/", "_")

        # Add timestamp to avoid overwrite
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_name = f"{safe_step_name}_{timestamp}.png"
        file_path = os.path.join(screenshots_dir, file_name)

        # Save screenshot
        context.driver.save_screenshot(file_path)

        print(f"Screenshot saved at: {file_path}")

        # Attach to Allure report (if using Allure)
        screenshot = context.driver.get_screenshot_as_png()
        allure.attach(
            screenshot,
            name="Failure Screenshot",
            attachment_type=AttachmentType.PNG
        )


def after_scenario(context, scenario):
    """
    Quit driver safely after scenario
    """
    if context.driver:
        context.driver.quit()

    context.logger.info(f"--- Scenario Finished: {scenario.name} ---")
