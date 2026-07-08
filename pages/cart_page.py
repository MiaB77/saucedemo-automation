from selenium.webdriver.common.by import By


class CartPage:

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "[data-test^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEMS)

    def get_item_names(self):
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [e.text for e in elements]

    def remove_first_item(self):
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        buttons[0].click()

    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

    def click_continue_shopping(self):
        self.driver.find_element(*self.CONTINUE_SHOPPING_BUTTON).click()

    def get_cart_count(self):
        return len(self.get_cart_items())