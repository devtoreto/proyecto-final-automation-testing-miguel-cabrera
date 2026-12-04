"""Ejemplo de GET; completar los escenarios POST y DELETE como práctica."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_obtener_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=15)
    assert response.status_code == 200
    payload = response.json()
    assert payload["id"] == 1
    assert isinstance(payload["title"], str)
    assert isinstance(payload["userId"], int)
