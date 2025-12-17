from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

class InventoryPage:
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def url_contains_inventory(self) -> bool:
        return "/inventory.html" in self.driver.current_url

    def is_products_list_displayed(self) -> bool:
        items = self.driver.find_elements(*self.INVENTORY_ITEM)
        return len(items) > 0 and all(item.is_displayed() for item in items)
