# pages/login_page.py

from selenium.webdriver.common.by import By                      # 🔴 obligatorio (Selenium)
from selenium.webdriver.support.ui import WebDriverWait         # 🔴 obligatorio
from selenium.webdriver.support import expected_conditions as EC  # 🔴 obligatorio


class LoginPage:
    def __init__(self, driver): # self es la instancia actual del objeto
        self.driver = driver                                    # 🔴 obligatorio (driver viene de pytest fixture)
        self.wait = WebDriverWait(driver, 10)                   # 🔵 10 = tiempo en segundos (puedes cambiarlo)

    # =========================
    # SELECTORES
    # =========================

    USERNAME = (By.ID, "user-name")        # 🔴 "user-name" depende del HTML de la página
    PASSWORD = (By.ID, "password")         # 🔴 idem
    LOGIN_BUTTON = (By.ID, "login-button") # 🔴 idem

    # =========================
    # ACCIONES
    # =========================

    def open(self): #def es metodo
        self.driver.get("https://www.saucedemo.com/")  
        # 🟢 URL es variable (puedes moverla a config.py si quieres hacerlo más profesional)

    def login(self, username, password):
        # 🔴 username, password → datos que le pasas desde el test

        self.wait.until(
            EC.presence_of_element_located(self.USERNAME)
        ).send_keys(username)

        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

        # 🔵 opcional (flujo más elegante):
        # return InventoryPage(self.driver)