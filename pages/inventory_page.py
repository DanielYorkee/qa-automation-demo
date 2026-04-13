# pages/inventory_page.py

from selenium.webdriver.common.by import By                      # 🔴 obligatorio
from selenium.webdriver.support.ui import WebDriverWait         # 🔴 obligatorio
from selenium.webdriver.support import expected_conditions as EC  # 🔴 obligatorio


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # =========================
    # SELECTORES
    # =========================

    TITLE = (By.CLASS_NAME, "title")  # 🔴 depende del HTML

    # =========================
    # ACCIONES / GETTERS
    # =========================

    def get_title(self):
        return self.wait.until(
            EC.presence_of_element_located(self.TITLE)
        ).text