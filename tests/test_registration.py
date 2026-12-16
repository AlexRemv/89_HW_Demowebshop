from faker import Faker
from pages.registration_page import RegistrationPage
fake = Faker()

FAKE_EMAIL = fake.email()
FAKE_FIRST_NAME = fake.first_name()
FAKE_LAST_NAME = fake.last_name()
PASSWORD = "qa89111"

def test_registration(driver):
    registration_page = RegistrationPage(driver)
    registration_page.open_registration_form()
    registration_page.select_gender()
    registration_page.fill_first_name(FAKE_FIRST_NAME)
    registration_page.fill_last_name(FAKE_LAST_NAME)
    registration_page.fill_email(FAKE_EMAIL)
    registration_page.fill_password(PASSWORD)
    registration_page.confirm_password(PASSWORD)
    registration_page.submit_registration()
    assert registration_page.is_registered()
