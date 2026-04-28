"""
Centralized selectors for all pages.
Use semantic Playwright selectors first.
Fallback to CSS/XPath only if required.
"""


class LoginSelectors:
    EMAIL_INPUT = ("textbox", "Email*")
    PASSWORD_INPUT = ("textbox", "Password*")
    LOGIN_BUTTON = ("button", "Login")
    LOGOUT_BUTTON = ("button", "Log out")
    LOGOUT_CONFIRM_BUTTON = ("button", "Logout")
    EMAIL_REQUIRED_ERROR = "Email is a required field"
    PASSWORD_REQUIRED_ERROR = "Password is a required field"
    PASSWORD_INCORRECT_ERROR = "Password is incorrect."
    USERNAME_INCORRECT_ERROR = "Username is incorrect."
    PRODUCTS_TEXT = "Products"


class ProductSelectors:
    PRODUCTS_HEADER = ('text', 'Products')
    ADD_TO_CART = ('role', 'button', 'Add to cart')
    REMOVE_FROM_CART = ('role', 'button', 'Remove from cart')

    SORT_DROPDOWN = ('text', 'Select...')
    SORT_AZ = ('role', 'option', 'A to Z (Ascending)')
    SORT_ZA = ('role', 'option', 'Z to A (Descending)')
    SORT_LOW_HIGH = ('role', 'option', 'Low to High (Price)')
    SORT_HIGH_LOW = ('role', 'option', 'High to Low (Price)')

    PRODUCT_NAME_LINK = ('role', 'link')
    PRODUCT_PRICE = ('text', '$')

    CART_BADGE = ('id', 'cart')
    USER_MENU = ('role', 'button', 'student@qabrains.com')
    LOGO = ('role', 'link', 'logo (Practice Site)')


class CartSelectors:
    CHECKOUT_BTN = ('role', 'button', 'Checkout')
    QUANTITY = ('text', 'Quantity')
    PRICE = ('text', 'Price')
    TOTAL = ('text', 'Total')

    PLUS_BTN = ('role', 'button', '+')
    MINUS_BTN = ('role', 'button', '-')
    REMOVE_BTN = ('role', 'button', 'Remove')

    EMPTY_MSG = ('text', 'Your cart is empty')


class CheckoutSelectors:
    INFO_HEADER = ('role', 'heading', 'Checkout: Your Information')
    OVERVIEW_HEADER = ('role', 'heading', 'Checkout: Overview')

    FIRST_NAME = ('role', 'textbox', 'Ex. John')
    LAST_NAME = ('role', 'textbox', 'Ex. Doe')
    ZIP_CODE = ('role', 'textbox')

    CONTINUE_BTN = ('role', 'button', 'Continue')
    CANCEL_BTN = ('role', 'button', 'Cancel')
    FINISH_BTN = ('role', 'button', 'Finish')

    SUCCESS_HEADER = ('role', 'heading', 'Thank you for your order!')
    CONTINUE_SHOPPING = ('role', 'button', 'Continue Shopping')

    TAX = ('text', 'Tax')
    ITEM_TOTAL = ('text', 'Item Total')
    GRAND_TOTAL = ('text', 'Total : $')


class FavoriteSelectors:
    FAVORITES_MENU = ('role', 'menuitem', 'Favorites')
    FAVORITES_HEADER = ('role', 'heading', 'Favorites')
    ADDED_MSG = ('text', 'Added to favorites')
    REMOVED_MSG = ('text', 'Removed from favorites')


class HomeSelectors:
    ADD_TO_CART_BTN = ('role', 'button', 'Add to cart')
    ADDED_TO_CART_MSG = ('text', 'Added to cart')
    CART_BADGE = ('role', 'button', '1')
    USER_MENU_BTN = ('role', 'button', 'student@qabrains.com')
    LOGOUT_BTN = ('role', 'button', 'Log out')
    LOGOUT_CONFIRM_BTN = ('role', 'button', 'Logout')


class CommonSelectors:
    LOADER = ('css', '.loading')
    TOAST = ('css', '.toast')
    MODAL = ('css', '.modal')