from selenium.webdriver.common.by import By
from .base_page import BasePage
import allure

class LoginPage(BasePage):
    # Login Page Locators
    LOGIN_PAGE_TITLE = (By.ID, "id.edot.ework:id/text_title")
    COMPANY_ID_INPUT = (By.ID, "id.edot.ework:id/tv_company_id")
    EMAIL_USERNAME_INPUT = (By.ID, "id.edot.ework:id/tv_username")
    PASSWORD_INPUT = (By.ID, "id.edot.ework:id/tv_password")
    LOGIN_BUTTON = (By.ID, "id.edot.ework:id/button_text")
    SUB_MENU = (By.ID, "id.edot.ework:id/imgDrawer")
    TODAY_TAB = (By.ID, "id.edot.ework:id/tabToday")
    MONTH_TAB = (By.ID, "id.edot.ework:id/tabThisMonth")
    ATTENDANCE_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[1]")
    STOREVISIT_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[2]")
    MASTEROUTLET_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[3]")
    MASTERPRODUCT_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[4]")
    NEWCUSTOMER_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[5]")
    PAYMENTTRACKING_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[6]")
    ORDERTRACKING_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[7]")
    CLAIMTRACKING_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[8]")

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Verify login page is loaded")
    def is_login_page_loaded(self, timeout=30):
        try:
            self.wait_for_element_visible(self.LOGIN_PAGE_TITLE, timeout=timeout)
            return True
        except Exception:
            return False

    @allure.step("Enter company ID: {company_id}")
    def enter_company_id(self, company_id):
        self.enter_text(self.COMPANY_ID_INPUT, company_id)

    @allure.step("Enter email/username: {username}")
    def enter_username(self, username):
        self.enter_text(self.EMAIL_USERNAME_INPUT, username)

    @allure.step("Enter password")
    def enter_password(self, password):
        self.enter_text(self.PASSWORD_INPUT, password)

    @allure.step("Click login button")
    def click_login_button(self):
        self.click_element(self.LOGIN_BUTTON)

    @allure.step("Login with valid credentials")
    def login(self, company_id, username, password):
        self.enter_company_id(company_id)
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Verify successful login")
    def is_login_successful(self, timeout=30):
        try:
            self.wait_for_element_visible(self.SUB_MENU, timeout=timeout)
            self.wait_for_element_visible(self.TODAY_TAB, timeout=timeout)
            self.wait_for_element_visible(self.MONTH_TAB, timeout=timeout)
            self.wait_for_element_visible(self.ATTENDANCE_MENU, timeout=timeout)
            self.wait_for_element_visible(self.STOREVISIT_MENU, timeout=timeout)
            self.wait_for_element_visible(self.MASTEROUTLET_MENU, timeout=timeout)
            self.wait_for_element_visible(self.MASTERPRODUCT_MENU, timeout=timeout)
            self.wait_for_element_visible(self.NEWCUSTOMER_MENU, timeout=timeout)
            self.wait_for_element_visible(self.PAYMENTTRACKING_MENU, timeout=timeout)
            self.wait_for_element_visible(self.ORDERTRACKING_MENU, timeout=timeout)
            self.wait_for_element_visible(self.CLAIMTRACKING_MENU, timeout=timeout)            
            return True
        except Exception:
            return False