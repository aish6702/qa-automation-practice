"""
SauceDemo E-commerce Test Suite (Selenium + Pytest)
Target site: https://www.saucedemo.com/

Covers:
1. Login - valid credentials
2. Login - invalid credentials (negative test)
3. Login - locked out user (negative test)
4. Add to cart flow
5. Full checkout flow (end-to-end)
6. Cart item count validation

Setup:
    pip install selenium pytest webdriver-manager

Run:
    pytest test_saucedemo.py -v
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://www.saucedemo.com/"

VALID_USER = "standard_user"
LOCKED_USER = "locked_out_user"
PASSWORD = "secret_sauce"


@pytest.fixture
def driver():
    """Sets up and tears down the Chrome WebDriver for each test."""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # Uncomment below to run headless (useful for CI pipelines)
    # options.add_argument("--headless=new")

    drv = webdriver.Chrome(service=service, options=options)
    drv.get(BASE_URL)
    yield drv
    drv.quit()


def login(driver, username, password):
    """Helper function to perform login."""
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


class TestLogin:
    """Test cases for login functionality."""

    def test_valid_login(self, driver):
        login(driver, VALID_USER, PASSWORD)
        WebDriverWait(driver, 10).until(
            EC.url_contains("inventory.html")
        )
        assert "inventory.html" in driver.current_url
        title = driver.find_element(By.CLASS_NAME, "title").text
        assert title == "Products"

    def test_invalid_login_wrong_password(self, driver):
        login(driver, VALID_USER, "wrong_password")
        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )
        assert "Username and password do not match" in error.text

    def test_locked_out_user(self, driver):
        login(driver, LOCKED_USER, PASSWORD)
        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )
        assert "locked out" in error.text.lower()

    def test_empty_credentials(self, driver):
        driver.find_element(By.ID, "login-button").click()
        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )
        assert "Username is required" in error.text


class TestCartAndCheckout:
    """Test cases for cart and checkout functionality."""

    def test_add_single_item_to_cart(self, driver):
        login(driver, VALID_USER, PASSWORD)
        WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        assert cart_badge.text == "1"

    def test_add_multiple_items_and_verify_count(self, driver):
        login(driver, VALID_USER, PASSWORD)
        WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

        add_to_cart_buttons = driver.find_elements(
            By.CSS_SELECTOR, "button.btn_inventory"
        )
        items_to_add = 3
        for button in add_to_cart_buttons[:items_to_add]:
            button.click()

        cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        assert cart_badge.text == str(items_to_add)

    def test_full_checkout_flow(self, driver):
        """End-to-end: login -> add item -> checkout -> confirm order."""
        login(driver, VALID_USER, PASSWORD)
        WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

        # Add item to cart
        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

        # Go to cart
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        WebDriverWait(driver, 10).until(EC.url_contains("cart.html"))

        # Proceed to checkout
        driver.find_element(By.ID, "checkout").click()
        WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-one.html"))

        # Fill checkout info
        driver.find_element(By.ID, "first-name").send_keys("Muhammad")
        driver.find_element(By.ID, "last-name").send_keys("Aish")
        driver.find_element(By.ID, "postal-code").send_keys("44000")
        driver.find_element(By.ID, "continue").click()

        # Verify overview page and complete order
        WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-two.html"))
        driver.find_element(By.ID, "finish").click()

        # Verify order confirmation
        confirmation = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        )
        assert confirmation.text == "Thank you for your order!"

    def test_remove_item_from_cart(self, driver):
        login(driver, VALID_USER, PASSWORD)
        WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

        cart_badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        assert len(cart_badges) == 0  # badge disappears when cart is empty
