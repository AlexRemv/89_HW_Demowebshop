import re
from datetime import datetime
from pathlib import Path
import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from pages.cart_page import CartPage
from pages.gift_card_page import GiftCardPage
from pages.login_page import LoginPage
import logging
from utils.logger_config import configure_logger
from utils.selenium_listener import SeleniumEventListener

VALID_EMAIL ="sanyabelto@gmail.com"
VALID_PASSWORD = "qa89111"

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"

@pytest.fixture(scope="module")
def driver():
    logger.info(f"start driver")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    yield EventFiringWebDriver(driver,SeleniumEventListener())
    logger.info(f"end driver")
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    report = outcome.get_result()
    setattr(item,"rep_"+ report.when,report)

@pytest.fixture(autouse=True)
def save_screenshot_on_failure(request, driver):
    yield

    setup_report  = getattr(request.node , "rep_setUp", None)
    call_report  = getattr(request.node , "rep_call", None)
    failed = (setup_report and setup_report.failed ) or (call_report and call_report.failed)

    if not failed:
        return
    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\|?*"]', '_', request.node.name)

    filename = f"{safe_test_name}_{timestamp}.png"

    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)

    if driver.save_screenshot(str(screenshot_path)):
        logger.info(f"Screenshot saved: %s", screenshot_path)



@pytest.fixture(scope="module")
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