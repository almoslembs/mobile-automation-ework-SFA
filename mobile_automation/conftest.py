import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import allure


@pytest.fixture(scope="function")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "5ea9f246"
    options.platform_version = "12.0"
    options.app_package = "id.edot.ework"
    options.app_activity = "id.edot.onboarding.ui.splash.SplashScreenActivity"
    options.app = "C:\\Users\\MOSLEM\\Documents\\Kerjaan\\EDOT\\ework.apk"
    # options.no_reset = True
    options.set_capability("appium:autoGrantPermissions", True)
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def login_credentials():
    """Login credentials for ework app"""
    return {
        'company_id': '5113604',
        'email': 'almos123',
        'password': 'almos'
    }

@pytest.fixture(scope="session")
def customer_test_data():
    """Test data for new customer creation"""
    return {
        'outlet_name': 'almos',
        'phone': '85161547683',
        'email': 'almos@gmail.com',
        'contact_person': 'almos',
        'channel_type': 'Modern Trade (MT)',
        'customer_type': 'Big Grosir',
        'pricelist': 'Default',
        'address_type': 'Others',
        'address': 'Jln ada',
        'province': 'PAPUA BARAT',
        'city': 'KOTA SORONG',
        'district': 'KLAURUNG',
        'subdistrict': 'GIWU',
        'postal_code': '98417',
        'document_name': 'almos',
        'document_number': '123456789'
    }

def pytest_configure(config):
    """Configure pytest with allure"""
    config.addinivalue_line(
        "markers", "login: mark test as login functionality test"
    )
    config.addinivalue_line(
        "markers", "company: mark test as company creation functionality test"
    )

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot to allure report on failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        if hasattr(item, "funcargs") and "driver" in item.funcargs:
            driver = item.funcargs["driver"]
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Failed to take screenshot: {e}")