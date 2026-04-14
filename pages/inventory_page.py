from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_loaded(self):
        return "inventory" in self.driver.current_url

    def add_product_by_name(self, product_name):
        # Finds the Add to Cart button next to the specific product
        btn_xpath = f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button"
        btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, btn_xpath)))
        btn.click()

    def get_cart_count(self):
        try:
            return int(self.driver.find_element(*self.CART_BADGE).text)
        except:
            return 0

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()