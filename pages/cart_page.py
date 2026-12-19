from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_BTN = (By.XPATH, "//span[normalize-space()='Shopping cart']")
    CART_ROWS = (By.CSS_SELECTOR, "tr.cart-item-row")
    REMOVE_CHECKBOX_IN_ROW = (By.CSS_SELECTOR, "input[type='checkbox'][name='removefromcart']")
    UPDATE_CART_BTN = (By.CSS_SELECTOR, "input[name='updatecart']")
    GIFT_CARD_INFO = (By.CSS_SELECTOR, "tr.cart-item-row td.product div.attributes")

    def go_to_cart(self):
        self.click(self.CART_BTN)

    def get_gift_card_info(self) -> list[str]:
        rows = self.driver.find_elements(*self.CART_ROWS)
        if not rows:
            return []

        return [
            element.text
            for element in self.driver.find_elements(*self.GIFT_CARD_INFO)
        ]


    def has_gift_card_for(self, recipient_name: str, recipient_email: str) -> bool:
        gift_cards = self.get_gift_card_info()
        return any(
            recipient_name in card and recipient_email in card
            for card in gift_cards
        )

    def remove_gift_card_for(self, recipient_name: str, recipient_email: str):
        rows = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.CART_ROWS)
        )

        for row in rows:
            row_text = row.text
            if recipient_name in row_text and recipient_email in row_text:
                checkbox = row.find_element(*self.REMOVE_CHECKBOX_IN_ROW)
                if not checkbox.is_selected():
                    checkbox.click()
                self.click(self.UPDATE_CART_BTN)
                return

        raise AssertionError(
            f"Не найдена строка в корзине для {recipient_name} ({recipient_email})"
        )
