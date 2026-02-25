from behave import when, then, given
from pages.Inventory_page import InventoryPage
from pages.login_page import LoginPage


@when(u'I login using username "{username}" and password "{password}"')
def step_impl(context, username, password):
    context.login_page.login(username, password)


@when(u'I sort items by "Price (high to low)"')
def step_impl(context):
    context.inventory_page = InventoryPage(context.driver)
    context.inventory_page.click_on_sort_hightolow()


@when(u'I add the first 2 items to the cart')
def step_impl(context):
    context.inventory_page = InventoryPage(context.driver)
    context.inventory_page.add_items_into_cart()


@then(u'the cart badge should show {expected_cart_count}')
def step_impl(context, expected_cart_count):
    context.inventory_page = InventoryPage(context.driver)

    actual_cart_count = int(context.inventory_page.get_cart_count())
    expected_cart_count = int(expected_cart_count.strip('"'))
    context.logger.info(
        f"Actual cart count is '{actual_cart_count}' whereas expected is '{expected_cart_count}'"
    )

    assert actual_cart_count == expected_cart_count, \
        f"Expected {expected_cart_count}, but got {actual_cart_count}"


@then(u'the products should be sorted in desc order')
def step_impl(context):
    context.inventory_page = InventoryPage(context.driver)

    assert context.inventory_page.is_sorted_products_desc(), "Products are not sorted"


@when(u'Add Product dynamically by prod name “{product_name}”')
def step_impl(context, product_name):
    context.inventory_page = InventoryPage(context.driver)
    context.inventory_page.add_to_cart_by_product_name(product_name)
    context.cart_page = context.inventory_page.click_on_cart()


@then(u'“{product_name}” should be displayed in cart')
def step_impl(context, product_name):
    context.inventory_page = InventoryPage(context.driver)

    assert context.cart_page.is_prod_with_name_present(product_name)
