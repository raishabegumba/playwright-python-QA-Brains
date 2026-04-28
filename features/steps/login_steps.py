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

    login_page = _login(context)
    login_page.open()
    login_page.login(context.settings.username, context.settings.password)
    
    Logger.log_info("Generic login completed successfully")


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

