
"""Configuracion general de Pytest, Selenium y evidencias."""

import logging
import re

from datetime import datetime, timezone
from pathlib import Path

import pytest

from pytest_html import extras

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


ROOT = Path(__file__).resolve().parents[1]

REPORTS = ROOT / "reports"
SCREENSHOTS = REPORTS / "screenshots"
LOGS = REPORTS / "logs"

OK = SCREENSHOTS / "OK"
FAIL = SCREENSHOTS / "FAIL"

logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    """Define las opciones de ejecucion del framework."""

    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
    )

    parser.addoption(
        "--headed",
        action="store_true",
        help="Mostrar ventana del navegador",
    )

    parser.addoption(
        "--step-delay",
        type=float,
        default=0,
        help="Pausa visual entre pasos",
    )


def pytest_configure(config):
    """Prepara directorios y configura el logging."""

    for directory in (REPORTS, LOGS, SCREENSHOTS, OK, FAIL):
        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    logging.basicConfig(
        filename=LOGS / "execution.log",
        level=logging.INFO,
        format=(
            "%(asctime)s "
            "%(levelname)s "
            "%(name)s: "
            "%(message)s"
        ),
        encoding="utf-8",
        force=True,
    )


def crear_chrome(headed):
    """Configura una instancia de Chrome para pruebas."""

    options = ChromeOptions()

    if not headed:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-notifications")

    # Evita las advertencias de contrasenas
    # para las credenciales publicas del sitio demo.

    options.add_argument(
        "--disable-features="
        "PasswordLeakDetection,"
        "PasswordManagerLeakDetection"
    )

    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
            "autofill.profile_enabled": False,
            "autofill.credit_card_enabled": False,
        },
    )

    return webdriver.Chrome(options=options)


def crear_firefox(headed):
    """Configura una instancia de Firefox para pruebas."""

    options = FirefoxOptions()

    if not headed:
        options.add_argument("-headless")

    options.set_preference(
        "signon.rememberSignons",
        False,
    )

    options.set_preference(
        "dom.webnotifications.enabled",
        False,
    )

    return webdriver.Firefox(options=options)


@pytest.fixture
def driver(request):
    """Crea un navegador independiente para cada prueba."""

    browser = request.config.getoption("--browser")
    headed = request.config.getoption("--headed")

    if browser == "firefox":
        instance = crear_firefox(headed)
    else:
        instance = crear_chrome(headed)

    request.node._driver = instance

    try:
        instance.set_window_size(1440, 900)

        instance.step_delay = (
            max(
                0,
                request.config.getoption("--step-delay"),
            )
            if headed
            else 0
        )

        logger.info(
            "Navegador iniciado: %s",
            browser,
        )

        yield instance

    finally:
        instance.quit()

        logger.info(
            "Navegador cerrado: %s",
            browser,
        )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura evidencias automaticamente ante fallos."""

    outcome = yield
    report = outcome.get_result()

    if not report.failed:
        return

    logger.error(
        "Fallo en %s (%s): %s",
        item.nodeid,
        report.when,
        report.longreprtext,
    )

    browser = getattr(item, "_driver", None)

    if browser is None:
        return

    FAIL.mkdir(
        parents=True,
        exist_ok=True,
    )

    name = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        item.nodeid,
    )

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S_%fZ"
    )

    path = FAIL / (
        f"{name}_{report.when}_{timestamp}.png"
    )

    try:
        if not browser.save_screenshot(str(path)):
            raise RuntimeError(
                "No se pudo guardar la captura"
            )

        report.extras = [
            *getattr(report, "extras", []),
            extras.png(
                browser.get_screenshot_as_base64()
            ),
        ]

        logger.info(
            "Captura de fallo guardada: %s",
            path,
        )

    except Exception:
        logger.exception(
            "No fue posible guardar la captura"
        )


def screenshot_ok(driver, filename):
    """Guarda evidencias de escenarios exitosos."""

    OK.mkdir(
        parents=True,
        exist_ok=True,
    )

    safe_name = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        filename,
    )

    path = OK / f"{safe_name}.png"

    if not driver.save_screenshot(str(path)):
        raise RuntimeError(
            f"No se pudo guardar captura: {path}"
        )

    logger.info(
        "Evidencia OK guardada: %s",
        path,
    )

    return path