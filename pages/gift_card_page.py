import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class GiftCardPage(BasePage):
    CATEGORY_GIFT_CARDS = (
        By.XPATH,
        "//li[@class='inactive']//a[normalize-space()='Gift Cards']",
    )
    SELECT_25_USD_GIFTCARD = (
        By.XPATH,
        "//h2[@class='product-title']//a[contains(text(),'$25 Virtual Gift Card')]",
    )
    RECIPIENTS_NAME = (By.XPATH, "//input[@id='giftcard_2_RecipientName']")
    RECIPIENTS_EMAIL = (By.XPATH, "//input[@id='giftcard_2_RecipientEmail']")
    ADD_TO_CART = (By.XPATH, "//input[@id='add-to-cart-button-2']")

    def open_gift_cards_page(self):
        self.click(self.CATEGORY_GIFT_CARDS)

    def select_25_usd_gift_card(self):
        logger.info(f"selected 25 usd gift card")
        self.click(self.SELECT_25_USD_GIFTCARD)

    def fill_recipient_name(self, name):
        self.fill(self.RECIPIENTS_NAME, name)

    def fill_recipient_email(self, email):
        self.fill(self.RECIPIENTS_EMAIL, email)

    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART)
