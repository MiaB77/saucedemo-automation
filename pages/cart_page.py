from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "[data-test^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def get_cart_items(self):
        return self.find_all(self.CART_ITEMS)

    def get_item_names(self):
        elements = self.find_all(self.ITEM_NAMES)
        return [e.text for e in elements]

    def remove_first_item(self):
        buttons = self.find_all(self.REMOVE_BUTTONS)
        buttons[0].click()

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def get_cart_count(self):
        return len(self.get_cart_items())