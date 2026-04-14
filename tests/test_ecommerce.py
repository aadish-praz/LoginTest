import pytest
import openpyxl
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

# ---- Read data from Excel ----
def read_test_data(filename="test_data/test_data.xlsx"):
    wb = openpyxl.load_workbook(filename)
    ws = wb.active
    data = []
    for row in ws.iter_rows(min_row=2, values_only=True):  # skip header row
        data.append(row)
    return data

TEST_DATA = read_test_data()

# ---- Test 1: Data-driven login ----
@pytest.mark.parametrize("username, password, expected, product", TEST_DATA)
def test_login_scenarios(driver, username, password, expected, product):
    page = LoginPage(driver)
    page.open()
    page.login(username, password)

    if expected == "success":
        inventory = InventoryPage(driver)
        assert inventory.is_loaded(), f"Expected successful login for {username}"

    elif expected == "locked":
        error = page.get_error_message()
        assert "locked out" in error.lower()

    elif expected == "fail":
        error = page.get_error_message()
        assert "do not match" in error.lower()

# ---- Test 2: Add to cart and verify ----
@pytest.mark.parametrize("username, password, expected, product", 
    [row for row in TEST_DATA if row[2] == "success" and row[3]])
def test_add_to_cart(driver, username, password, expected, product):
    # Login
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    # Add product
    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    inventory.add_product_by_name(product)

    # Verify cart badge updated
    assert inventory.get_cart_count() == 1, "Cart count should be 1"

    # Go to cart and verify item is there
    inventory.go_to_cart()
    cart = CartPage(driver)
    assert cart.is_loaded()
    assert product in cart.get_item_names(), f"{product} not found in cart"