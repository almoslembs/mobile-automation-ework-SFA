### Automated Test Cases
- **Login Test**: Verifies successful login with valid credentials
- **Company Creation Test**: Creates a new company with static test data
- **Company Verification Test**: Verifies company data matches input (partial implementation)

## Prerequisites

Python
Node.js dan npm
Appium Server
Android SDK (adb config PATH)
Android (Real or Emulator)
Apps eWork - SFA.

## Installation & Setup

1. **Install Python dependencies:**
   pip install -r requirements.txt

2. **Install Appium Driver** 

3. **Start Appium Server** 

4. **Config Device** 

desired_caps = {
    "platformName": "Android",
    "appium:platformVersion": "12.0", 
    "appium:deviceName": "Android Emulator", 
    "appium:appPackage": "com.ework.sfa", 
    "appium:appActivity": "com.ework.sfa.MainActivity", 
    "appium:automationName": "UiAutomator2",
    "appium:udid": "emulator-" 
}

virtual environment (opsional):
   `python -m venv venv`
   `venv\Scripts\activate`

## Running Tests

### Run All Tests
```bash
cd mobile_automation
python -m pytest tests/ -v --alluredir=allure-results
```

### Run Specific Test Files
```bash
# Login tests only
python -m pytest tests/test_TC1login -v --alluredir=allure-results

# Company tests only
python -m pytest tests/test_TC2customer -v --alluredir=allure-results
```

## Generating Allure Reports

### Serve Report Locally
```bash
allure serve allure-results
```

This will start a local server and automatically open the report in your browser.