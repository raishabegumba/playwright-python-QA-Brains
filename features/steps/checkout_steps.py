from behave import given, when, then

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.products_page import ProductsPage
from utils.test_data import VALID_CHECKOUT


def _cart(context):
    if not hasattr(context, "cart_page"):
        context.cart_page = CartPage(context.page)
    return context.cart_page


def _checkout(context):
    if not hasattr(context, "checkout_page"):
        context.checkout_page = CheckoutPage(context.page)
    return context.checkout_page


def _products(context):
    if not hasattr(context, "products_page"):
        context.products_page = ProductsPage(context.page, context.settings.base_url)
    return context.products_page


@given("user proceeds to checkout")
def step_go_checkout(context):
    _cart(context).go_to_checkout()


@then("checkout information page should be displayed")
def step_verify_info(context):
    _checkout(context).verify_info_page()


@when("user enters checkout details")
def step_enter_valid_checkout(context):
    data = VALID_CHECKOUT

    _checkout(context).fill_customer_info(
        data["first_name"],
        data["last_name"],
        data["zip_code"]
    )


@when('user enters first name "{first}" last name "{last}" zip "{zip_code}"')
def step_enter_custom_checkout(context, first, last, zip_code):
    _checkout(context).fill_customer_info(
        first,
        last,
        zip_code
    )


@when("user continues checkout")
def step_continue_checkout(context):
    _checkout(context).continue_checkout()


@when("user cancels checkout")
def step_cancel_checkout(context):
    _checkout(context).cancel_checkout()


@then("checkout information page should remain displayed")
def step_info_page_remains(context):
    _checkout(context).verify_info_page()


@then("checkout overview page should be displayed")
def step_overview_page(context):
    _checkout(context).verify_overview_page()


@then("price summary should be visible")
def step_price_summary(context):
    _checkout(context).verify_price_summary()


@when("user finishes the order")
def step_finish_order(context):
    _checkout(context).finish_order()


@then("order confirmation page should be displayed")
def step_order_success(context):
    _checkout(context).verify_order_success()


@when("user clicks continue shopping")
def step_continue_shopping(context):
    _checkout(context).continue_shopping()


@then("products page should be displayed")
def step_products_page(context):
    _products(context).verify_products_loaded()


# Missing step definitions for checkout feature
@given("user adds products with indexes 0,2")
def step_add_products_0_2(context):
    _products(context).add_multiple_products([0, 2])


@when('user enters first name "" last name "Begum" zip "400052"')
def step_enter_missing_first_name(context):
    _checkout(context).fill_customer_info("", "Begum", "400052")


@when('user enters first name "Raisha" last name "Begum" zip ""')
def step_enter_missing_zip(context):
    _checkout(context).fill_customer_info("Raisha", "Begum", "")