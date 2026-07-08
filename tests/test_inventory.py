import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


class TestInventory:

    @pytest.fixture(autouse=True)
    def login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        self.inventory_page = InventoryPage(driver)
        self.driver = driver

    def test_products_are_displayed(self):
        titles = self.inventory_page.get_product_titles()
        assert len(titles) == 6

    def test_add_first_product_to_cart(self):
        self.inventory_page.add_product_to_cart(0)
        assert self.inventory_page.get_cart_count() == 1

    def test_add_multiple_products_to_cart(self):
        self.inventory_page.add_product_to_cart(0)
        self.inventory_page.add_product_to_cart(1)
        assert self.inventory_page.get_cart_count() == 2

    def test_navigate_to_cart(self):
        self.inventory_page.add_product_to_cart(0)
        self.inventory_page.go_to_cart()
        assert "cart" in self.driver.current_url