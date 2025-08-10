from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import allure

class CustomerPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    # Locators New Customer Page
    NEWCUSTOMER_MENU = (By.XPATH, "(//android.widget.ImageView[@resource-id='id.edot.ework:id/img_menu'])[5]")
    NEWCUSTOMERLIST_TITLE = (By.ID, "id.edot.ework:id/tvTitleHeader")
    BACK_BUTTON = (By.ID, "id.edot.ework:id/imgBackArrowHeader")
    ALL_FILTER = (By.XPATH, "//android.widget.TextView[@resource-id='id.edot.ework:id/tvTabNoo' and @text='All']")
    ACTIVE_FILTER = (By.XPATH, "//android.widget.TextView[@resource-id='id.edot.ework:id/tvTabNoo' and @text='Active']")
    WAITINGFORAPROVAL_FILTER = (By.XPATH, "//android.widget.TextView[@resource-id='id.edot.ework:id/tvTabNoo' and @text='Waiting for Approval']")
    REJECTED_FILTER = (By.XPATH, "//android.widget.TextView[@resource-id='id.edot.ework:id/tvTabNoo' and @text='Rejected']")
    INACTIVE_FILTER = (By.XPATH, "//android.widget.TextView[@resource-id='id.edot.ework:id/tvTabNoo' and @text='Inactive']")
    ADD_NEWCUSTOMER_BUTTON = (By.ID, "id.edot.ework:id/tvRegister")

    # BASIC
    BASIC_TITLE = (By.ID, "id.edot.ework:id/tv_stepper_customer_data")
    OUTLETNAME_INPUT = (By.ID, "id.edot.ework:id/et_outlet_name")
    OUTLETPHONENO_INPUT = (By.ID, "id.edot.ework:id/et_outlet_phone")
    OUTLETEMAIL_INPUT = (By.ID, "id.edot.ework:id/et_outlet_email")
    CONTACTPERSON_INPUT = (By.ID, "id.edot.ework:id/et_contact_person")

    # Sales Information Section
    CHANNEL_BUTTON = (By.ID, "id.edot.ework:id/et_choose_channel")
    CUSTOMER_BUTTON = (By.ID, "id.edot.ework:id/et_choose_customer")
    PRICELIST_BUTTON = (By.ID, "id.edot.ework:id/et_choose_pricelist")
    CONFIRM_BUTTON = (By.ID, "id.edot.ework:id/button_text")

    # Dropdown Option Sales Information
    CHANNEL_TYPE = (By.ID, "id.edot.ework:id/et_channel")
    CUSTOMER_TYPE = (By.ID, "id.edot.ework:id/et_outlet_type")

    # Store Information Section
    LOCATIONS_TITLE = (By.ID, "id.edot.ework:id/tv_stepper_payment_data")
    ADDRESS_BUTTON = (By.ID, "id.edot.ework:id/et_address_type")
    CURRENTLOCATION_BUTTON = (By.ID, "id.edot.ework:id/tv_use_my_location")
    ADDRESS_INPUT = (By.ID, "id.edot.ework:id/etAddress")
    PROVINCE_BUTTON = (By.XPATH, "//android.widget.EditText[@resource-id='id.edot.ework:id/etInput' and @text='Choose Province']")
    CITY_BUTTON = (By.XPATH, "//android.widget.EditText[@resource-id='id.edot.ework:id/etInput' and @text='Choose City']")
    DISTRICT_BUTTON = (By.XPATH, "//android.widget.EditText[@resource-id='id.edot.ework:id/etInput' and @text='Choose District']")
    SUBDISTRICT_BUTTON = (By.XPATH, "//android.widget.EditText[@resource-id='id.edot.ework:id/etInput' and @text='Choose Sub district']")
    POSTALCODE_BUTTON = (By.XPATH, "//android.widget.EditText[@resource-id='id.edot.ework:id/etInput' and @text='Choose Postal code']")
    LONGITUDE_INPUT = (By.ID, "id.edot.ework:id/et_longitude")
    LATITUDE_INPUT = (By.ID, "id.edot.ework:id/et_latitude")
    PREVIOUSBASIC_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Previous']")
    CONTINUEDOCUMENTS_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Continue']")

    # Documents Section
    DOCUMENTS_TITLE = (By.ID, "id.edot.ework:id/tv_stepper_location_data")
    ADD_DOCUMENTS_BUTTON = (By.ID, "id.edot.ework:id/tvAddDocument")
    PREVIOUSLOCATIONS_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Previous']")
    SUBMITDOCUMENTS_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Submit']")

    # Documents Popup
    DOCUMENT_NAME_INPUT = (By.ID, "id.edot.ework:id/etName")
    DOCUMENT_NUMBER_INPUT = (By.ID, "id.edot.ework:id/etNumber")
    UPLOAD_FILE_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Upload File")')
    CHOOSE_DOCUMENTS_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Choose']")
    CAPTURE_BUTTON = (By.ID, "id.edot.ework:id/btn_capture")
    PICTURE_BUTTON = (By.ID, "id.edot.ework:id/img_preview")

    # Confirmation Popup
    CONFIRMATION_POPUP = (By.ID, "id.edot.ework:id/dialog_title")
    YES_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Yes']")
    CANCEL_BUTTON = (By.XPATH, "//android.widget.Button[@resource-id='id.edot.ework:id/button_text' and @text='Cancel']")

    @allure.step("Navigate to new customer registration form")
    def navigate_to_new_customer_form(self):
        """Navigate from dashboard to customer creation form"""
        self.click_element(self.NEWCUSTOMER_MENU)
        self.wait_for_element_visible(self.NEWCUSTOMERLIST_TITLE)
        self.click_element(self.ADD_NEWCUSTOMER_BUTTON) 

    @allure.step("Fill in basic information")
    def fill_basic_data(self, data):
        """Fill basic info (outlet name, phone, email, contact person)"""
        self.wait_for_element_visible(self.BASIC_TITLE)
        self.enter_text(self.OUTLETNAME_INPUT, data['outlet_name'])
        self.enter_text(self.OUTLETPHONENO_INPUT, data['phone'])
        self.enter_text(self.OUTLETEMAIL_INPUT, data['email'])
        self.enter_text(self.CONTACTPERSON_INPUT, data['contact_person'])

    @allure.step("Fill in sales information")
    def fill_sales_information(self, data):
        """Select values from sales info dropdowns"""
        self.scroll_and_click_by_text("Choose Channel")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['channel_type']}']"))
        
        self.scroll_and_click_by_text("Choose Customer Type")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['customer_type']}']"))        
        self.click_element(self.CONFIRM_BUTTON)

    @allure.step("Fill in store information")
    def fill_store_information(self, data):
        """Fill address and location details"""
        self.click_element(self.ADDRESS_BUTTON)
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['address_type']}']"))
                
        self.scroll_and_click_by_text("Choose Province")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['province']}']"))
        self.enter_text(self.ADDRESS_INPUT, data['address'])

        self.scroll_and_click_by_text("Choose City")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['city']}']"))

        self.scroll_and_click_by_text("Choose District")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['district']}']"))

        self.scroll_and_click_by_text("Choose Sub district")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['subdistrict']}']"))

        self.scroll_and_click_by_text("Choose Postal code")
        self.click_element((By.XPATH, f"//android.widget.TextView[@text='{data['postal_code']}']"))

        self.click_element(self.CONTINUEDOCUMENTS_BUTTON)

    @allure.step("Fill in documents and submit")
    def fill_documents_and_submit(self, data):
        """Add document, fill details, and submit the form"""
        self.wait_for_element_visible(self.DOCUMENTS_TITLE)
        
        self.click_element(self.ADD_DOCUMENTS_BUTTON)
        self.enter_text(self.DOCUMENT_NAME_INPUT, data['document_name'])
        self.enter_text(self.DOCUMENT_NUMBER_INPUT, data['document_number'])
        self.click_element(self.UPLOAD_FILE_BUTTON)

        self.wait_for_element_visible(self.CAPTURE_BUTTON)
        self.click_element(self.CAPTURE_BUTTON)
        self.wait_for_element_visible(self.CHOOSE_DOCUMENTS_BUTTON)
        self.click_element(self.CHOOSE_DOCUMENTS_BUTTON)

        self.wait_for_element_visible(self.PICTURE_BUTTON)
        self.wait_for_element_visible(self.SUBMITDOCUMENTS_BUTTON)
        self.click_element(self.SUBMITDOCUMENTS_BUTTON)
        self.wait_for_element_visible(self.CONFIRMATION_POPUP)
        self.click_element(self.YES_BUTTON)

    @allure.step("Verify customer creation success")
    def is_customer_created_successfully(self, timeout=30):
        """Verifies a success message or redirects to a success page."""
        try:
            self.wait_for_element_visible(self.NEWCUSTOMERLIST_TITLE, timeout)
            return True
        except:
            return False