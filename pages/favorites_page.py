from pages.base_page import BasePage
from locators.selectors import FavoriteSelectors


class FavoritesPage(BasePage):
    """
    Favorites / Wishlist Page Object
    Handles favorite items validation and actions.
    """

    def __init__(self, page):
        super().__init__(page)

    # ---------------------------------
    # Locators
    # ---------------------------------

    @property
    def header(self):
        return self.page.get_by_role(
            FavoriteSelectors.FAVORITES_HEADER[1],
            name=FavoriteSelectors.FAVORITES_HEADER[2]
        )

    @property
    def remove_buttons(self):
        return self.page.get_by_role("button", name="Remove")

    # ---------------------------------
    # Validations
    # ---------------------------------

    def verify_page_loaded(self):
        self.should_be_visible(self.header)

    def verify_product_visible(self, product_name):
        self.should_be_visible(
            self.page.get_by_text(product_name)
        )

    def verify_multiple_products(self, product_names):
        for product in product_names:
            self.verify_product_visible(product)

    # ---------------------------------
    # Actions
    # ---------------------------------

    def open_product(self, product_name):
        self.page.get_by_role(
            "link",
            name=product_name
        ).first.click()

    def remove_favorite(self, index=0):
        self.remove_buttons.nth(index).click()

    def remove_all_favorites(self):
        count = self.remove_buttons.count()

        for _ in range(count):
            self.remove_buttons.first.click()

    # ---------------------------------
    # Empty State
    # ---------------------------------

    def verify_empty_state(self):
        self.should_be_visible(
            self.page.get_by_text("Favorites")
        )

    def verify_product_detail(self, product_name):
        """Verify product details page is displayed for specific product"""
        product_text = self.page.get_by_text(product_name).first
        product_text.wait_for()
        assert product_text.is_visible()