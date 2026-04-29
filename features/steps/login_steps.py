from behave import given, when, then
from pages.login_page import LoginPage
from utils.logger import Logger


# -----------------------------------
# Helper (Framework Standard)
# -----------------------------------

def _login(context):
    if not hasattr(context, "login_page"):
        context.login_page = LoginPage(
            context.page,
            context.settings.base_url
        )
    return context.login_page


# -----------------------------------
# GIVEN
# -----------------------------------

@given("I navigate to the login page")
def step_open_login(context):
    Logger.log_test_start("Login Feature Execution")
    Logger.log_step("Opening login page")

    _login(context).open()

    Logger.log_info("Login page opened successfully")


@given("user is logged into ecommerce application")
def step_generic_login(context):
    Logger.log_test_start("Generic Login for Background")
    Logger.log_step("Performing generic login")

    try:
        # Check if already logged in
        current_url = context.page.url
        if 'login' not in current_url.lower() and 'products' in current_url.lower():
            Logger.log_info("Already logged in - skipping login")
            return
        
        login_page = _login(context)
        
        # Fast login approach - try primary selectors first
        try:
            Logger.log_info("Attempting fast login")
            
            # Navigate to login page
            login_page.open()
            context.page.wait_for_timeout(500)  # Reduced wait
            
            # Try primary email selector
            try:
                context.page.get_by_role("textbox", name="Email*").wait_for(state="visible", timeout=5000)
                context.page.get_by_role("textbox", name="Email*").fill(context.settings.username)
            except:
                # Fallback to alternative selectors
                email_selectors = [
                    ("input[name='email']"),
                    ("input[type='email']"),
                    ("#email"),
                    ("input[placeholder*='email']")
                ]
                for selector in email_selectors:
                    try:
                        context.page.locator(selector[0]).wait_for(state="visible", timeout=2000)
                        context.page.locator(selector[0]).fill(context.settings.username)
                        break
                    except:
                        continue
            
            # Try primary password selector
            try:
                context.page.get_by_role("textbox", name="Password*").wait_for(state="visible", timeout=5000)
                context.page.get_by_role("textbox", name="Password*").fill(context.settings.password)
            except:
                # Fallback to alternative selectors
                password_selectors = [
                    ("input[name='password']"),
                    ("input[type='password']"),
                    ("#password"),
                    ("input[placeholder*='password']")
                ]
                for selector in password_selectors:
                    try:
                        context.page.locator(selector[0]).wait_for(state="visible", timeout=2000)
                        context.page.locator(selector[0]).fill(context.settings.password)
                        break
                    except:
                        continue
            
            # Try primary login button
            try:
                context.page.get_by_role("button", name="Login").wait_for(state="visible", timeout=5000)
                context.page.get_by_role("button", name="Login").click()
            except:
                # Fallback to alternative selectors
                login_selectors = [
                    ("button[type='submit']"),
                    ("input[type='submit']"),
                    ("button:has-text('Login')"),
                    ("#submit")
                ]
                for selector in login_selectors:
                    try:
                        context.page.locator(selector[0]).wait_for(state="visible", timeout=2000)
                        context.page.locator(selector[0]).click()
                        break
                    except:
                        continue
            
            # Wait for login to complete
            context.page.wait_for_timeout(2000)  # Reduced wait
            
            # Verify login success
            new_url = context.page.url
            if 'login' not in new_url.lower():
                Logger.log_info(f"Login successful - redirected to: {new_url}")
            else:
                raise Exception("Login failed - still on login page")
                
        except Exception as e:
            Logger.log_error(f"Fast login failed: {e}")
            raise
        
        Logger.log_info("Generic login completed successfully")
        
    except Exception as e:
        Logger.log_error(f"Generic login failed: {e}")
        raise


# -----------------------------------
# WHEN
# -----------------------------------

@when('user logs in with "{email}" and "{password}"')
def step_login(context, email, password):
    Logger.log_step(f"Logging in with email: {email}")

    _login(context).login(email, password)


@when("user clicks login button without entering credentials")
def step_blank_login(context):
    Logger.log_step("Attempting login without credentials")

    _login(context).login_blank()

    Logger.log_warning("Login attempted with empty credentials")


@when("user logs out")
def step_logout(context):
    Logger.log_step("Logging out user")

    _login(context).logout()

    Logger.log_info("User logged out successfully")


# -----------------------------------
# Login Feature Specific Steps
# -----------------------------------

@when('I enter email "{email}"')
def step_enter_email(context, email):
    Logger.log_step(f"Entering email: {email}")
    _login(context).enter_email(email)


@when('I enter password "{password}"')
def step_enter_password(context, password):
    Logger.log_step(f"Entering password")
    _login(context).enter_password(password)


@when('I enter email ""')
def step_enter_empty_email(context):
    Logger.log_step("Entering empty email")
    _login(context).enter_email("")


@when('I enter password ""')
def step_enter_empty_password(context):
    Logger.log_step("Entering empty password")
    _login(context).enter_password("")


@when("I click the Login button")
def step_click_login(context):
    Logger.log_step("Clicking login button")
    _login(context).click_login()


@when("I click the user menu button")
def step_click_user_menu(context):
    Logger.log_step("Clicking user menu")
    # Use the username from settings
    username = context.settings.username
    _login(context).open_user_menu(username)


@when("I click the Log out button")
def step_click_logout(context):
    Logger.log_step("Clicking logout")
    _login(context).logout()


@when("I click the Logout confirmation button")
def step_click_logout_confirm(context):
    Logger.log_step("Confirming logout")
    # The logout method already handles both clicks
    pass


# -----------------------------------
# THEN
# -----------------------------------

@then("I should be logged in successfully")
def step_login_success(context):
    Logger.log_step("Verifying successful login")
    _login(context).verify_login_successful()


@then("I should be logged out")
def step_logout_success(context):
    Logger.log_step("Verifying logout")
    _login(context).verify_logged_out()


@then('I should see error message "{message}"')
def step_see_error(context, message):
    Logger.log_step(f"Verifying error message: {message}")
    _login(context).verify_error_message(message)


@then("user should be logged in successfully")
def step_success_login(context):
    Logger.log_step("Verifying successful login")

    _login(context).verify_login_successful()


@then("error messages should be displayed")
def step_required_errors(context):
    Logger.log_step("Verifying required field errors")

    _login(context).verify_required_errors()


@then('"{message}" message should be shown')
def step_error_message(context, message):
    Logger.log_step(f"Verifying error message: {message}")

    _login(context).verify_error_message(message)


@then("user should be logged out")
def step_logged_out(context):
    Logger.log_step("Verifying logout")

    _login(context).verify_logged_out()

