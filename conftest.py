from faker import Faker
import pytest
from selenium import webdriver
from pages.cart_page import CartPage
from pages.gift_card_page import GiftCardPage
from pages.login_page import LoginPage

VALID_EMAIL ="sanyabelto@gmail.com"
VALID_PASSWORD = "qa89111"

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    yield driver
    driver.quit()


@pytest.fixture
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.login()
    return driver

@pytest.fixture
def gift_card_in_cart(authenticated_driver):
    fake = Faker()
    recipient_name = fake.first_name()
    recipient_email = fake.email()

    gift_card_page = GiftCardPage(authenticated_driver)
    gift_card_page.open_gift_cards_page()
    gift_card_page.select_25_usd_gift_card()
    gift_card_page.fill_recipient_name(recipient_name)
    gift_card_page.fill_recipient_email(recipient_email)
    gift_card_page.click_add_to_cart()

    cart_page = CartPage(authenticated_driver)
    cart_page.go_to_cart()
    assert cart_page.has_gift_card_for(recipient_name, recipient_email), (
        f"Предусловие не выполнено: карта для {recipient_name} ({recipient_email}) не попала в корзину"
    )

    return {
        "recipient_name": recipient_name,
        "recipient_email": recipient_email,
    }