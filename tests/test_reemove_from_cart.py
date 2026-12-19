from pages.cart_page import CartPage


def test_remove_gift_card_from_cart(authenticated_driver, gift_card_in_cart):
    recipient_name = gift_card_in_cart["recipient_name"]
    recipient_email = gift_card_in_cart["recipient_email"]

    cart_page = CartPage(authenticated_driver)
    cart_page.remove_gift_card_for(recipient_name, recipient_email)

    assert not cart_page.has_gift_card_for(recipient_name, recipient_email), (
        f"Карта для {recipient_name} ({recipient_email}) всё ещё присутствует в корзине"
    )
