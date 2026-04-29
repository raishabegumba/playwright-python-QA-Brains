from behave import given, when, then

from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def _products(context):
    if not hasattr(context, "products_page"):
        context.products_page = ProductsPage(context.page)
    return context.products_page


def _cart(context):
    if not hasattr(context, "cart_page"):
        context.cart_page = CartPage(context.page)
    return context.cart_page


@when("user adds the first product to cart")
def step_add_first_product(context):
    _products(context).add_first_product()


@when('user adds products with indexes "{product_indexes}"')
def step_add_products_by_indexes(context, product_indexes):
    # Parse the comma-separated indexes and convert to integers
    indexes = [int(idx.strip()) for idx in product_indexes.split(',')]
    _products(context).add_multiple_products(indexes)


@given('user adds products with indexes "{product_indexes}"')
def step_add_products_by_indexes_given(context, product_indexes):
    # Parse the comma-separated indexes and convert to integers
    indexes = [int(idx.strip()) for idx in product_indexes.split(',')]
    _products(context).add_multiple_products(indexes)


# Original step definitions (non-parameterized)
@given("user adds products with indexes 0,1")
def step_add_two_products(context):
    _products(context).add_multiple_products([0, 1])


@given("user adds products with indexes 0,1,2")
def step_add_three_products(context):
    _products(context).add_multiple_products([0, 1, 2])


@then('cart badge should display "{count}"')
def step_verify_badge(context, count):
    _products(context).verify_cart_count(count)


@when("user removes first product from cart")
def step_remove_first_product(context):
    try:
        _products(context).remove_product_by_index(0)
    except Exception:
        _cart(context).remove_item(0)


@given("user opens cart page")
def step_open_cart(context):
    _products(context).open_cart()
    _cart(context).verify_cart_loaded()


@when('user "{action}" quantity by "{amount}"')
def step_quantity_operation(context, action, amount):
    amount = int(amount)
    if action == "increase":
        _cart(context).increase_quantity(index=0, times=amount)
    elif action == "decrease":
        _cart(context).decrease_quantity(index=0, times=amount)
    else:
        raise ValueError(f"Unknown action: {action}")


@when("user increases quantity by 2")
def step_increase_quantity(context):
    _cart(context).increase_quantity(index=0, times=2)


@when("user decreases quantity by 1")
def step_decrease_quantity(context):
    _cart(context).decrease_quantity(index=0, times=1)


@when("user decreases quantity by 5")
def step_decrease_boundary(context):
    _cart(context).decrease_quantity(index=0, times=5)


@then("cart should be empty or badge hidden")
def step_verify_empty_cart(context):
    _cart(context).verify_cart_empty_or_hidden()


@then("quantity should remain valid")
def step_quantity_valid(context):
    _cart(context).verify_quantity_valid()


@then("cart page labels should be visible")
def step_cart_labels(context):
    _cart(context).verify_cart_loaded()


# Additional step definitions for data-driven tests
@given('user adds products with indexes "0,1,2"')
def step_add_products_given_0_1_2(context):
    _products(context).add_multiple_products([0, 1, 2])


@given('user adds products with indexes "0,1"')
def step_add_products_given_0_1(context):
    _products(context).add_multiple_products([0, 1])


@when('user adds products with indexes "0"')
def step_add_products_when_0(context):
    _products(context).add_multiple_products([0])


@when('user adds products with indexes "0,1,2"')
def step_add_products_when_0_1_2(context):
    _products(context).add_multiple_products([0, 1, 2])


@when('user adds products with indexes "1,3,5,7"')
def step_add_products_when_1_3_5_7(context):
    _products(context).add_multiple_products([1, 3, 5, 7])


@when('user "increase" quantity by "2"')
def step_increase_quantity_by_2(context):
    _cart(context).increase_quantity(index=0, times=2)


@when('user "decrease" quantity by "1"')
def step_decrease_quantity_by_1(context):
    _cart(context).decrease_quantity(index=0, times=1)


@when('user "increase" quantity by "3"')
def step_increase_quantity_by_3(context):
    _cart(context).increase_quantity(index=0, times=3)
