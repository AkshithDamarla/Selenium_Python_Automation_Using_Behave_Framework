from behave import when, then


@when(u'I add "Sauce Labs Backpack" to the cart')
def step_impl(context):
    context.inventory_page.add_items_into_cart()


@then(u'I should be on the "Your Cart" page')
def step_impl(context):
    assert context.cart_page.is_cart_page(),"Not in cart page"



# Transition 1: Inventory -> Cart
@when('I click the cart icon')
def step_impl(context):
    # inventory_page was created in the login/background step
    context.cart_page = context.inventory_page.click_on_cart()


# Transition 2: Cart -> Info
@when('I click "Checkout"')
def step_impl(context):
    # This method in CartPage returns a CheckoutInfoPage object
    context.info_page = context.cart_page.click_on_checkout_btn()


# Transition 3: Info -> Overview
@when('I enter shipping info "{fname}" "{lname}" "{zipcode}"')
def step_impl(context, fname, lname, zipcode):
    # This method in CheckoutInfoPage returns a CheckoutOverviewPage object
    context.overview_page = context.info_page.fill_the_delivery_info(fname, lname, zipcode)


# Transition 4: Overview -> Complete
@when('I click "Finish"')
def step_impl(context):
    # This method in CheckoutOverviewPage returns a CheckoutCompletePage object
    context.complete_page = context.overview_page.click_on_finish_btn()


# Final Assertions
@then('the success header should read "{msg}"')
def step_impl(context, msg):
    actual_msg = context.complete_page.retrieve_success_msg()
    assert msg == actual_msg, f"Expected {msg} but got {actual_msg}"


@then('I should see the "{page_title}" page')
def step_impl(context, page_title):
    # Simple verification using page source or URL
    assert page_title in context.driver.page_source
