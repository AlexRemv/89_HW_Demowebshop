from pages.login_page import LoginPage

VALID_EMAIL = "sanyabelto@gmail.com"
VALID_PASSWORD = "qa89111"

def test_login_successful(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.login()
    assert login_page.is_logged_in()