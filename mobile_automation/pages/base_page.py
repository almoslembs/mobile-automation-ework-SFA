import time
import allure
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    @allure.step("Navigate to URL: {url}")
    def navigate_to(self, url):
        self.driver.get(url)

    @allure.step("Find element by locator: {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Find elements by locator: {locator}")
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Click element: {locator}")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Enter text '{text}' into element: {locator}")
    def enter_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Get text from element: {locator}")
    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    @allure.step("Wait for element to be visible: {locator} (timeout={timeout})")
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Check if element is present: {locator}")
    def is_element_present(self, locator):
        try:
            self.find_element(locator)
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    @allure.step("Get current page title")
    def get_page_title(self):
        return self.driver.title
    
    @allure.step("Get current URL")
    def get_current_url(self):
        return self.driver.current_url
    




    @allure.step("Scroll to and click element with text: {text}")
    def scroll_and_click_by_text(self, text, timeout=30):
        """
        Melakukan scrolling dan klik pada elemen berdasarkan teksnya.
        Ini adalah metode paling andal untuk scrolling di Android.
        """
        try:
            locator = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiScrollable(new UiSelector().scrollable(true).instance(0)).scrollIntoView(new UiSelector().text("{text}").instance(0))')
            element = self.wait_for_element_visible(locator, timeout)
            element.click()
        except TimeoutException:
            raise TimeoutException(f"Could not scroll to and click element with text: '{text}' within {timeout} seconds.")

    @allure.step("Scroll to text: {text}")
    def scroll_to_text(self, text, timeout=30):
        """Melakukan scrolling hingga teks tertentu terlihat di layar."""
        try:
            locator = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiScrollable(new UiSelector().scrollable(true).instance(0)).scrollIntoView(new UiSelector().text("{text}").instance(0))')
            self.wait_for_element_visible(locator, timeout)
        except TimeoutException:
            raise TimeoutException(f"Could not scroll to text: '{text}' within {timeout} seconds.")
