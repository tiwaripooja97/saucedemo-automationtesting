import pytest
from pages.login_page import LoginPage

@pytest.mark.negative
def test_failed_login_locked_out_user(driver, base_url):
    login = LoginPage(driver, base_url)
    login.load()
    login.login("locked_out_user", "secret_sauce")

    error_text = login.get_error_text()
    assert "Sorry, this user has been banned" in error_text or "locked out" in error_text.lower(), \
        f"Unexpected error message: {error_text}"