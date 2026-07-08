from selenium.webdriver.common.by import By


class InventoryPage:

    PRODUCT_TITLES = (By.CLASS_NAME, "inventory_item_name")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def get_product_titles(self):
        elements = self.driver.find_elements(*self.PRODUCT_TITLES)
        return [e.text for e in elements]

    def add_product_to_cart(self, index=0):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        buttons[index].click()

    def get_cart_count(self):
        return int(self.driver.find_element(*self.CART_BADGE).text)

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()