import logging

from faker import Faker

from pages.cart_page import CartPage
from pages.gift_card_page import GiftCardPage

logger = logging.getLogger(__name__)
def test_add_to_cart(authenticated_driver):
    fake = Faker()
    recipient_name = fake.first_name()
    recipient_email = fake.email()

    gift_card_page = GiftCardPage(authenticated_driver)
    gift_card_page.open_gift_cards_page()
    gift_card_page.select_25_usd_gift_card()
    gift_card_page.fill_recipient_name(recipient_name)
    gift_card_page.fill_recipient_email(recipient_email)
    gift_card_page.click_add_to_cart()
    logger.info(f"Added gift card for {recipient_name} to cart")
    cart_page = CartPage(authenticated_driver)
    cart_page.go_to_cart()
    gift_cards = cart_page.get_gift_card_info()

    assert cart_page.has_gift_card_for(recipient_name, recipient_email), (
        f"Не найдена подарочная карта для {recipient_name} ({recipient_email}) в {gift_cards}"
    )
