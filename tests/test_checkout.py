import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        self.inventory_page = InventoryPage(driver)
        self.cart_page = CartPage(driver)
        self.checkout_page = CheckoutPage(driver)
        self.driver = driver
        self.inventory_page.add_product_to_cart(0)
        self.inventory_page.go_to_cart()
        self.cart_page.click_checkout()

    def test_checkout_with_valid_info(self):
        self.checkout_page.fill_checkout_info("John", "Doe", "12345")
        self.checkout_page.click_finish()
        assert "Thank you" in self.checkout_page.get_complete_header()

    def test_checkout_without_first_name(self):
        self.checkout_page.fill_checkout_info("", "Doe", "12345")
        error = self.checkout_page.get_error_message()
        assert "First Name is required" in error

    def test_checkout_without_last_name(self):
        self.checkout_page.fill_checkout_info("John", "", "12345")
        error = self.checkout_page.get_error_message()
        assert "Last Name is required" in error

    def test_checkout_without_postal_code(self):
        self.checkout_page.fill_checkout_info("John", "Doe", "")
        error = self.checkout_page.get_error_message()
        assert "Postal Code is required" in error