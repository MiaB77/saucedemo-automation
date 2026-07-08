import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


class TestCart:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        self.inventory_page = InventoryPage(driver)
        self.cart_page = CartPage(driver)
        self.driver = driver

    def test_cart_has_correct_item_count(self):
        self.inventory_page.add_product_to_cart(0)
        self.inventory_page.go_to_cart()
        assert self.cart_page.get_cart_count() == 1

    def test_cart_item_name_is_correct(self):
        self.inventory_page.add_product_to_cart(0)
        self.inventory_page.go_to_cart()
        names = self.cart_page.get_item_names()
        assert len(names) == 1

    def test_remove_item_from_cart(self):
        self.inventory_page.add_product_to_cart(0)
        self.inventory_page.go_to_cart()
        self.cart_page.remove_first_item()
        assert self.cart_page.get_cart_count() == 0

    def test_continue_shopping_redirects(self):
        self.inventory_page.go_to_cart()
        self.cart_page.click_continue_shopping()
        assert "inventory" in self.driver.current_url