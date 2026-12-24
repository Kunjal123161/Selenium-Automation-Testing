
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://www.saucedemo.com/")

    # Login
    browser.find_element(By.ID, "user-name").send_keys("standard_user")
    browser.find_element(By.ID, "password").send_keys("secret_sauce")
    browser.find_element(By.ID, "login-button").click()

    yield browser
    browser.quit()


def test_add_product_to_cart(driver):
    # Add first product to cart
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Verify cart badge
    cart_count = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    ).text

    assert cart_count == "1"


def test_verify_cart_product(driver):
    # Add product
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Open cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Verify product name
    product = driver.find_element(
        By.CLASS_NAME, "inventory_item_name"
    )

    assert product.text == "Sauce Labs Backpack"
