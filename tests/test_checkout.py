
"""Pruebas automatizadas del proceso de compra."""

import json
import logging
from pathlib import Path

import pytest

from pages.login import LoginPage
from pages.inventory import InventoryPage
from pages.cart import CartPage
from pages.checkout import CheckoutPage
from tests.conftest import screenshot_ok


logger = logging.getLogger(__name__)

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "checkout.json"
)

pytestmark = pytest.mark.ui


def cargar_datos_checkout():
    """Obtiene los datos ficticios del comprador."""

    with DATA_FILE.open(encoding="utf-8") as archivo:
        return json.load(archivo)


@pytest.mark.e2e
def test_checkout_completo(driver):
    """Verifica el flujo completo de una compra."""

    datos = cargar_datos_checkout()

    LoginPage(driver).login_standard()

    inventory = InventoryPage(driver)

    product_name = inventory.add_first_product()

    assert inventory.cart_count() == 1

    inventory.open_cart()

    cart = CartPage(driver)

    assert product_name in cart.product_names()

    screenshot_ok(driver, "checkout_01_carrito")

    cart.checkout()

    checkout = CheckoutPage(driver)

    assert checkout.title() == "Checkout: Your Information"

    checkout.fill_information(
        datos["first_name"],
        datos["last_name"],
        datos["postal_code"],
    )

    screenshot_ok(driver, "checkout_02_datos")

    checkout.continue_checkout()

    assert checkout.title() == "Checkout: Overview"
    assert product_name in checkout.product_names()
    assert checkout.total().startswith("Total: $")

    screenshot_ok(driver, "checkout_03_resumen")

    checkout.finish()

    assert checkout.title() == "Checkout: Complete!"
    assert checkout.confirmation() == "Thank you for your order!"

    screenshot_ok(driver, "checkout_04_compra_exitosa")

    logger.info("Compra completa validada correctamente")


@pytest.mark.negative
def test_checkout_datos_incompletos(driver):
    """Verifica el rechazo de datos obligatorios vacios."""

    LoginPage(driver).login_standard()

    inventory = InventoryPage(driver)

    inventory.add_first_product()
    inventory.open_cart()

    cart = CartPage(driver)
    cart.checkout()

    checkout = CheckoutPage(driver)

    checkout.fill_information("", "", "")
    checkout.submit_information()

    assert "First Name is required" in checkout.error()

    screenshot_ok(driver, "checkout_error_datos")

    logger.info("Validacion negativa de checkout correcta")
