
"""Pruebas funcionales de SauceDemo utilizando Page Object Model."""

import logging

import pytest

from pages.login import LoginPage
from pages.inventory import InventoryPage
from pages.cart import CartPage
from tests.conftest import screenshot_ok

logger = logging.getLogger(__name__)

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_login_exitoso(driver):
    """Verifica el inicio de sesion y acceso al inventario."""

    login = LoginPage(driver)
    login.login_standard()

    inventory = InventoryPage(driver)

    assert "/inventory.html" in inventory.current_url()
    assert inventory.logo() == "Swag Labs"
    assert inventory.title() == "Products"

    screenshot_ok(driver, "test_login_exitoso")

    logger.info("Inicio de sesion validado correctamente")


@pytest.mark.regression
def test_catalogo_productos(driver):
    """Verifica productos y controles del catalogo."""

    LoginPage(driver).login_standard()

    inventory = InventoryPage(driver)

    assert inventory.title() == "Products"
    assert inventory.product_count() > 0
    assert inventory.menu_visible()
    assert inventory.sort_visible()

    name = inventory.first_product_name()
    price = inventory.first_product_price()

    assert name.strip()
    assert price.startswith("$")
    assert len(price) > 1

    logger.info(
        "Primer producto: %s | Precio: %s",
        name,
        price,
    )

    screenshot_ok(driver, "test_catalogo_productos")


@pytest.mark.regression
def test_agregar_producto_carrito(driver):
    """Verifica que un producto pueda agregarse al carrito."""

    LoginPage(driver).login_standard()

    inventory = InventoryPage(driver)

    product_name = inventory.add_first_product()

    assert inventory.cart_count() == 1

    screenshot_ok(driver, "carrito_01_producto_agregado")

    inventory.open_cart()

    cart = CartPage(driver)

    assert cart.title() == "Your Cart"
    assert product_name in cart.product_names()
    assert cart.product_count() == 1

    screenshot_ok(driver, "carrito_02_producto_verificado")

    logger.info(
        "Producto verificado en carrito: %s",
        product_name,
    )


@pytest.mark.regression
def test_eliminar_producto_carrito(driver):
    """Verifica la eliminacion de un producto del carrito."""

    LoginPage(driver).login_standard()

    inventory = InventoryPage(driver)

    product_name = inventory.add_first_product()

    inventory.open_cart()

    cart = CartPage(driver)

    assert product_name in cart.product_names()

    cart.remove_first_product()

    assert product_name not in cart.product_names()
    assert cart.product_count() == 0

    screenshot_ok(driver, "test_carrito_vacio")

    logger.info("Producto eliminado correctamente")
