import csv
from pathlib import Path
import pytest
from pages.login import LoginPage

with (Path(__file__).resolve().parents[1] / "data/login.csv").open(encoding="utf-8", newline="") as source:
    CASES = list(csv.DictReader(source))

@pytest.mark.parametrize("case", CASES, ids=["locked", "wrong-password", "empty-user"])
def test_login_rechazado(driver, case):
    page = LoginPage(driver).open()
    page.submit(case["username"], case["password"])
    assert case["error"] in page.error()
