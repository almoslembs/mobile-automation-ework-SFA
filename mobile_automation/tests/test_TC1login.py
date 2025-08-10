import pytest
import allure
from pages.login_page import LoginPage

@allure.feature("Authentication Login")
@allure.story("User Login")
@allure.severity(allure.severity_level.CRITICAL)
class TestLogin:

    @pytest.mark.login
    @allure.title("TC-MOBILE-001: As a QA SALESMAN, I am able to login ework - SFA Apps with valid username and password")
    @allure.description("Verify that user can successfully login to ework app with valid credentials")
    def test_successful_login(self, driver, login_credentials):
        """Test successful login to ework application"""
        
        login_page = LoginPage(driver)

        with allure.step("Verify login page is loaded"):
            assert login_page.is_login_page_loaded(), "Login page title is not displayed"

        with allure.step("Input Company ID, Username, and Password with valid credentials"):
            login_page.login(
                login_credentials['company_id'],
                login_credentials['email'],
                login_credentials['password']
            )

        with allure.step("Verify login was successful by checking for home screen menu"):
            assert login_page.is_login_successful(), "Login failed. Home screen menu not found."

        allure.attach(
            driver.get_screenshot_as_png(),
            name="successful_login_screenshot",
            attachment_type=allure.attachment_type.PNG
        )