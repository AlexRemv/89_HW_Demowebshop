from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException

class RegistrationPage(BasePage):
    REGISTRATION_NAV_LINK = (By.XPATH,"//a[normalize-space()='Register']")
    FIRST_NAME_INPUT = (By.XPATH,"//input[@id='FirstName']")
    LAST_NAME_INPUT = (By.XPATH,"//input[@id='LastName']")
    EMAIL_INPUT = (By.XPATH,"//input[@id='Email']")
    PASSWORD_INPUT = (By.XPATH,"//input[@id='Password']")
    CONFIRM_PASSWORD = (By.XPATH,"//input[@id='ConfirmPassword']")
    REGISTRATION_BTN = (By.XPATH,"//input[@id='register-button']")
    SIGN_OUT_BTN = (By.XPATH,"//button[text()='Sign Out']")
    GENDER_SELECT_MALE = (By.XPATH,"//input[@id='gender-male']")
    CONTINUE_BTN = (By.XPATH,"//input[@value='Continue']")
    SUCCESS_TEXT = (By.XPATH,"//div[@class='result']")
    # Your registration completed

    def open_registration_form(self):
        self.click(self.REGISTRATION_NAV_LINK)

    def select_gender(self):
        self.click(self.GENDER_SELECT_MALE)

    def fill_first_name(self,first_name):
        self.fill(self.FIRST_NAME_INPUT,first_name)

    def fill_last_name(self,last_name):
        self.fill(self.LAST_NAME_INPUT,last_name)

    def fill_email(self,email):
        self.fill(self.EMAIL_INPUT,email)

    def fill_password(self,password):
       self.fill(self.PASSWORD_INPUT,password)

    def confirm_password(self,password):
        self.fill(self.CONFIRM_PASSWORD,password)

    def submit_registration(self):
        self.click(self.REGISTRATION_BTN)

    def is_registered(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.CONTINUE_BTN)
            )
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SUCCESS_TEXT)
            )
            return self.find(self.CONTINUE_BTN).is_displayed() and \
                self.find(self.SUCCESS_TEXT).is_displayed()

        except TimeoutException:
            return False

