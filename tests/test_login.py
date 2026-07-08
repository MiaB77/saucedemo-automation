import pytest
from pages.login_page import LoginPage
from utils.data_loader import load_login_data

data = load_login_data()
valid_users = [(u["username"], u["password"]) for u in data["valid_users"]]
invalid_users = [(u["username"], u["password"]) for u in data["invalid_users"]]


class TestLogin:

    @pytest.mark.parametrize("username, password", valid_users)
    def test_valid_login(self, driver, username, password):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(username, password)
        assert "inventory" in driver.current_url

    @pytest.mark.parametrize("username, password", invalid_users)
    def test_invalid_login(self, driver, username, password):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(username, password)
        error = login_page.get_error_message()
        assert error is not None