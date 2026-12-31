from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"

def login_as(page, base_url, username=STANDARD_USER, password=PASSWORD):
    login = LoginPage(page)
    login.open(base_url)
    login.login(username, password)
    return login

def test_valid_login_opens_inventory(page, base_url):
    login_as(page, base_url)
    inventory = InventoryPage(page)
    assert page.url.endswith("/inventory.html")
    assert inventory.title.inner_text() == "Products"
    assert inventory.inventory_items.count() == 6

def test_invalid_login_shows_error(page, base_url):
    login = login_as(page, base_url, "wrong_user", "wrong_password")
    assert login.error.is_visible()
    assert "Username and password do not match" in login.error.inner_text()

def test_locked_out_user_cannot_login(page, base_url):
    login = login_as(page, base_url, "locked_out_user", PASSWORD)
    assert login.error.is_visible()
    assert "locked out" in login.error.inner_text().lower()
    assert not page.url.endswith("/inventory.html")

def test_inventory_sort_price_low_to_high(page, base_url):
    login_as(page, base_url)
    inventory = InventoryPage(page)
    inventory.sort.select_option("lohi")
    prices = page.locator(".inventory_item_price").all_inner_texts()
    values = [float(price.replace("$", "")) for price in prices]
    assert values == sorted(values)

def test_add_backpack_updates_cart_badge(page, base_url):
    login_as(page, base_url)
    inventory = InventoryPage(page)
    inventory.add_backpack()
    assert inventory.cart_badge.is_visible()
    assert inventory.cart_badge.inner_text() == "1"

def test_remove_backpack_clears_cart_badge(page, base_url):
    login_as(page, base_url)
    inventory = InventoryPage(page)
    inventory.add_backpack()
    inventory.remove_backpack()
    assert inventory.cart_badge.count() == 0

def test_checkout_requires_customer_information(page, base_url):
    login_as(page, base_url)
    inventory = InventoryPage(page)
    inventory.add_backpack()
    inventory.open_cart()
    page.locator('[data-test="checkout"]').click()
    assert page.locator('[data-test="firstName"]').is_visible()
    page.locator('[data-test="continue"]').click()
    error = page.locator('[data-test="error"]')
    assert error.is_visible()
    assert "First Name is required" in error.inner_text()
