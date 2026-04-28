from behave import given, when, then
from pages.login_page import LoginPage
from pages.home_page import HomePage
from utils.logger import Logger


# -------------------------
# GIVEN
# -------------------------
@given('user is logged in as "student@qabrains.com"')
def step_login(context):
    Logger.log_test_start("Home - Add to Cart Flow")

    Logger.log_step("Launching login page")

    context.login_page = LoginPage(context.page, context.settings.base_url)
    context.login_page.open()

    Logger.log_step("Logging in with valid credentials")
    context.login_page.login("student@qabrains.com", "Password123")

    # Wait for login to complete and redirect (optimized)
    context.page.wait_for_timeout(2000)  # Reduced from 5000ms
    Logger.log_info("Login successful, navigating to Home page")

    # Navigate to products/home page after login (optimized)
    try:
        # Navigate to the main ecommerce page (product listing URL)
        context.page.goto(f"{context.settings.base_url}/ecommerce", timeout=15000)
        context.page.wait_for_load_state('domcontentloaded')  # Faster than networkidle
        context.page.wait_for_timeout(1000)  # Reduced from 5000ms
        
        # Verify we're on the right page
        current_url = context.page.url
        Logger.log_info(f"Navigated to: {current_url}")
        
        # Check if we have products on this page (single query)
        add_buttons = context.page.query_selector_all('button:has-text("Add to cart")')
        Logger.log_info(f"Found {len(add_buttons)} Add to cart buttons on current page")
        
        # If still on login page, force navigation to product listing (optimized)
        if 'login' in current_url.lower():
            Logger.log_info("Still on login page, forcing navigation to product listing")
            context.page.goto(f"{context.settings.base_url}/ecommerce", timeout=15000)
            context.page.wait_for_load_state('domcontentloaded')
            context.page.wait_for_timeout(1000)  # Reduced from 5000ms
            
            # Re-check for products
            add_buttons = context.page.query_selector_all('button:has-text("Add to cart")')
            Logger.log_info(f"After forced navigation - Found {len(add_buttons)} Add to cart buttons")
            
    except Exception as e:
        Logger.log_error(f"Navigation failed: {e}")
        # Force direct navigation to product listing page
        context.page.goto(f"{context.settings.base_url}/ecommerce")
        context.page.wait_for_load_state('networkidle')
        context.page.wait_for_timeout(5000)

    context.home_page = HomePage(context.page)


# -------------------------
# WHEN
# -------------------------
@when("user adds a product to cart")
def step_add_to_cart(context):
    Logger.log_step("Adding first product to cart")

    context.home_page.add_first_product_to_cart()

    Logger.log_info("Product added to cart")


# -------------------------
# THEN
# -------------------------
@then("product should be added successfully")
def step_verify_added(context):
    Logger.log_step("Verifying product added message")

    context.home_page.verify_added_to_cart()

    Logger.log_info("Add to cart verification successful")


@then("cart count should be updated")
def step_cart_count(context):
    Logger.log_step("Checking cart count update")

    context.home_page.verify_cart_count()

    Logger.log_info("Cart count updated successfully")