import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
import time

# Store driver instance globally to use in hook
_driver = None

@pytest.fixture()
def driver(request):
    global _driver
    options = webdriver.ChromeOptions()
    # Remove headless so you CAN see the browser window
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    time.sleep(5)
    driver.maximize_window()
    
    _driver = driver
    
    yield driver
    
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Capture screenshot on test failure
    """
    global _driver
    outcome = yield
    rep = outcome.get_result()
    
    # If test failed, capture screenshot
    if rep.failed and _driver is not None:
        screenshot_dir = 'screenshots'
        os.makedirs(screenshot_dir, exist_ok=True)
        screenshot_path = os.path.join(screenshot_dir, f'{item.name}_failure.png')
        
        try:
            _driver.save_screenshot(screenshot_path)
            print(f"\n✓ Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"\n✗ Failed to save screenshot: {e}")