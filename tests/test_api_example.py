"""Ejemplo de GET; completar los escenarios POST y DELETE como práctica."""
import requests

import json
from pathlib import Path

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_obtener_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=15)
    assert response.status_code == 200
    payload = response.json()
    assert payload["id"] == 1
    assert isinstance(payload["title"], str)
    assert isinstance(payload["userId"], int)

def test_crear_post():
    ruta = Path(__file__).resolve().parents[1] / "data" / "post.json"

    with ruta.open(encoding="utf-8") as archivo:
        datos = json.load(archivo)

    response = requests.post(
        f"{BASE_URL}/posts",
        json=datos,
        timeout=15
    )

    assert response.status_code == 201

    payload = response.json()

    assert payload["title"] == datos["title"]
    assert payload["body"] == datos["body"]
    assert payload["userId"] == datos["userId"]
    assert isinstance(payload["id"], int)