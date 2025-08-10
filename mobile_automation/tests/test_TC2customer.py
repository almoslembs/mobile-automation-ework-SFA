import pytest
import allure
from pages.login_page import LoginPage
from pages.customer_page import CustomerPage


@allure.feature("Create Customer")
@allure.story("Customer Creation and Verification")
@allure.severity(allure.severity_level.CRITICAL)
class TestLogin:

    @pytest.mark.login
    @allure.title("TC-MOBILE-002: As a QA SALESMAN, I am able to Create Customer with valid data")
    @allure.description("Verify that user can successfully login to ework app with valid credentials")
    def test_successful_login(self, driver, login_credentials, customer_test_data):
        """Test successful login to ework application"""
        
        login_page = LoginPage(driver)
        customer_page = CustomerPage(driver)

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

        with allure.step("Navigate to new customer registration form"):
            customer_page.navigate_to_new_customer_form()
            assert customer_page.is_element_present(customer_page.BASIC_TITLE), "Basic information page not found"

        with allure.step("Fill in basic information"):
            customer_page.fill_basic_data(customer_test_data)
            customer_page.fill_sales_information(customer_test_data)
        
        with allure.step("Fill in store and location information"):
            customer_page.fill_store_information(customer_test_data)
            
        with allure.step("Fill in documents and submit the form"):
            customer_page.fill_documents_and_submit(customer_test_data)

        with allure.step("Verify customer creation was successful"):
            assert customer_page.is_customer_created_successfully(), "Customer creation failed."

        allure.attach(
            driver.get_screenshot_as_png(),
            name="final_screenshot",
            attachment_type=allure.attachment_type.PNG
        )