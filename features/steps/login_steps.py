from behave import given, when, then
from pages.login_page import LoginPage
from pages.home_page import HomePage


@given('the user navigates to the login page')
def step_given_on_login_page(context):
    print("Navigating to the login page")
    loginPage = LoginPage(context.page)
    loginPage.navigate()
    print("Login page loaded successfully ", loginPage.base_url)

@when('the user enters email "{email}" and password "{password}"')
def step_when_enter_valid_credentials(context, email, password):
    loginPage = LoginPage(context.page)
    print(f"Entering email: {email}")
    loginPage.enter_email(email)
    print(f"Entering password: {password}")
    loginPage.enter_password(password)
    loginPage.click_login()
    

@then('the user should view Successful Login message')
def step_then_logged_in_successfully(context):
    print("Verifying user logged in successfully")

    homepage = HomePage(context.page)
    homepage.page.wait_for_timeout(2000)  # Wait 2 seconds

    homepage.is_successful_heading_visible()
    print("User successfully logged in")