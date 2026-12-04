
"""Pruebas negativas de login parametrizadas mediante CSV."""

import csv
import logging
from pathlib import Path

import pytest

from pages.login import LoginPage
from tests.conftest import screenshot_ok


logger = logging.getLogger(__name__)

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "login.csv"
)

with DATA_FILE.open(
    encoding="utf-8",
    newline="",
) as source:
    CASES = list(csv.DictReader(source))


pytestmark = [
    pytest.mark.ui,
    pytest.mark.negative,
]


@pytest.mark.parametrize(
    "case",
    CASES,
    ids=[
        "locked",
        "wrong-password",
        "empty-user",
    ],
)
def test_login_rechazado(driver, case):
    """Verifica mensajes de error para credenciales invalidas."""

    page = LoginPage(driver).open()

    page.submit(
        case["username"],
        case["password"],
    )

    mensaje = page.error()

    assert case["error"] in mensaje

    screenshot_ok(
        driver,
        f"login_negativo_{case['username'] or 'vacio'}_{case['error']}",
    )

    logger.info("Mensaje de error validado: %s", mensaje)
