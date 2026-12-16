from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, driver:WebDriver):
        self.driver =driver
    def find(self,locator):
        return self.driver.find_element(*locator)
    def click(self,locator):
        self.find(locator).click()

    def fill(self,locator,value):
        self.find(locator).clear()
        self.find(locator).send_keys(value)

    def get_alert_text(self):
        alert = WebDriverWait(self.driver, 5).until(
            expected_conditions.alert_is_present()
        )

        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()