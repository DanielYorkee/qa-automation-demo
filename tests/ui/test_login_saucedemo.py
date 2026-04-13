# tests/ui/test_login_saucedemo.py

from pages.login_page import LoginPage          # 🔴 importa tus Page Objects
from pages.inventory_page import InventoryPage


def test_login_saucedemo(driver):               # 🔴 driver viene de conftest.py

    login_page = LoginPage(driver)              # 🔴 obligatorio crear instancia
    inventory_page = InventoryPage(driver)

    login_page.open()                           # 🔴 acción
    login_page.login("standard_user", "secret_sauce")  
    # 🟢 credenciales → variables (puedes moverlas a config)

    title = inventory_page.get_title()

    assert title == "Products", f"Expected 'Products' but got '{title}'"
    # 🟢 "Products" → depende del sistema (puede cambiar)