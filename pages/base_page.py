import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import EXPLICIT_WAIT

logger = logging.getLogger(__name__)


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    def open(self, url):
        logger.info(f"Navigating to: {url}")
        self.driver.get(url)
        
    def find(self, locator):
        logger.info(f"Finding element: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        logger.info(f"Clicking element: {locator}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        logger.info(f"Typing '{text}' into element: {locator}")
        self.find(locator).send_keys(text)

    def get_text(self, locator):
        logger.info(f"Getting text from element: {locator}")
        return self.find(locator).text

    def find_all(self, locator):
        logger.info(f"Finding all elements: {locator}")
        try:
            self.wait.until(EC.presence_of_element_located(locator))
        except:
            return []
        return self.driver.find_elements(*locator)

    def get_current_url(self):
        return self.driver.current_url