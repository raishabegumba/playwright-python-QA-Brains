from behave import given, when, then

from pages.products_page import ProductsPage
from pages.favorites_page import FavoritesPage


def _products(context):
    if not hasattr(context, "products_page"):
        context.products_page = ProductsPage(context.page, context.settings.base_url)
    return context.products_page


def _favorites(context):
    if not hasattr(context, "favorites_page"):
        context.favorites_page = FavoritesPage(context.page)
    return context.favorites_page


@when("user adds first product to favorites")
def step_add_first_favorite(context):
    _products(context).click_favorite_icon(index=0)


@then("product should be added to favorites")
def step_verify_added(context):
    _products(context).verify_added_to_favorites()


@given("user adds first product to favorites")
def step_given_add_first(context):
    _products(context).click_favorite_icon(index=0)
    _products(context).verify_added_to_favorites()


@when("user removes first product from favorites")
def step_remove_first(context):
    _products(context).click_favorite_icon(index=0)


@then("product should be removed from favorites")
def step_verify_removed(context):
    _products(context).verify_removed_from_favorites()


@given("user opens favorites page")
def step_given_open_favorites(context):
    _products(context).open_favorites()


@when("user opens favorites page")
def step_open_favorites(context):
    _products(context).open_favorites()


@then("favorites page should be displayed")
def step_favorites_loaded(context):
    _favorites(context).verify_page_loaded()


@then('favorite product "{product_name}" should be visible')
def step_product_visible(context, product_name):
    _favorites(context).verify_product_visible(product_name)


@when('user opens favorite product "{product_name}"')
def step_open_favorite_product(context, product_name):
    _favorites(context).open_product(product_name)


@then('product details page for "{product_name}" should be displayed')
def step_verify_product_detail(context, product_name):
    _favorites(context).verify_product_detail(product_name)


@when("user adds favorite products 0,1,2")
def step_add_multiple_favorites(context):
    _products(context).click_favorite_icon(index=0)
    _products(context).click_favorite_icon(index=1)
    _products(context).click_favorite_icon(index=2)


@then("multiple favorites should be visible")
def step_verify_multiple(context):
    _favorites(context).verify_page_loaded()


@given("user adds favorite products 0,1")
def step_add_two_favorites(context):
    _products(context).click_favorite_icon(index=0)
    _products(context).click_favorite_icon(index=1)


@when("user removes all favorites")
def step_remove_all(context):
    _favorites(context).remove_all_favorites()
