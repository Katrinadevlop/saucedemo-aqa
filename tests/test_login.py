from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_login_standard_user_success(driver, base_url):
    LoginPage(driver, base_url).open().login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.url_contains_inventory()
    assert inventory.is_products_list_displayed()


def test_login_wrong_password_shows_error(driver, base_url):
    page = LoginPage(driver, base_url).open()
    page.login("standard_user", "wrong_password")

    assert page.get_error_text() == (
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_login_locked_out_user_shows_block_message(driver, base_url):
    page = LoginPage(driver, base_url).open()
    page.login("locked_out_user", "secret_sauce")

    assert page.get_error_text() == "Epic sadface: Sorry, this user has been locked out."


def test_login_empty_fields_validation_error(driver, base_url):
    page = LoginPage(driver, base_url).open()
    page.login("", "")

    assert page.get_error_text() == "Epic sadface: Username is required"


def test_login_performance_glitch_user_inventory_loaded_with_explicit_wait(driver, base_url):
    LoginPage(driver, base_url).open().login("performance_glitch_user", "secret_sauce")

    wait = WebDriverWait(driver, 15)
    wait.until(EC.url_contains("/inventory.html"))
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_item")))

    inventory = InventoryPage(driver)
    assert inventory.url_contains_inventory()
    assert inventory.is_products_list_displayed()
