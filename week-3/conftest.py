import os
import pytest
from playwright.sync_api import sync_playwright

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(7000)
        yield page
        context.close()
        browser.close()
