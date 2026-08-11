from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):

    PRODUCT_TITLES = (By.CLASS_NAME, "inventory_item_name")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def get_product_titles(self):
        elements = self.find_all(self.PRODUCT_TITLES)
        return [e.text for e in elements]

    def add_product_to_cart(self, index=0):
        buttons = self.find_all(self.ADD_TO_CART_BUTTONS)
        buttons[index].click()

    def get_cart_count(self):
        return int(self.get_text(self.CART_BADGE))

    def go_to_cart(self):
        self.click(self.CART_ICON)