from behave import given, when, then

from pages.Inventory_page import InventoryPage
from pages.login_page import LoginPage


@given(u'I launch the browser and open SauceDemo')
def step_impl(context):
    context.driver.get(context.baseURL)
    context.login_page = LoginPage(context.driver)


@when(u'I login using username "{username}" and "{password}"')
def step_impl(context, username, password):
    context.login_page.login(username, password)


@then(u'I should be redirected to the inventory page')
def step_impl(context):
    context.inventory_page = InventoryPage(context.driver)
    assert context.inventory_page.is_inventory_page_loaded()


@then(u'the page header should display "{expected_text}"')
def step_impl(context, expected_text):
    context.inventory_page = InventoryPage(context.driver)
    assert expected_text == context.inventory_page.get_page_header()


@then(u'I should see error message "{expected_message}"')
def step_impl(context, expected_message):
    error_msg = context.login_page.get_login_error_msg()
    assert error_msg in expected_message
