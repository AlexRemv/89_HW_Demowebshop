from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
import logging


logger = logging.getLogger(__name__)

class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.XPATH,"//a[normalize-space()='Log in']")
    EMAIL_INPUT = (By.XPATH,"//input[@id='Email']")
    PASSWORD_INPUT = (By.XPATH,"//input[@id='Password']")
    LOGIN_BTN = (By.XPATH,"//input[@value='Log in']")
    SIGN_OUT_BTN = (By.XPATH, "//a[normalize-space()='Log out']")

    def open_login_page(self):
        logger.info(f"Opening Login Page")
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self,email):
        self.fill(self.EMAIL_INPUT,email)

    def fill_password(self,password):
        self.fill(self.PASSWORD_INPUT,password)

    def login(self):
        self.click(self.LOGIN_BTN)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False
