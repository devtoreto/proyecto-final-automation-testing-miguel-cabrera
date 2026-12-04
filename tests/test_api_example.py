
"""Pruebas automatizadas de la API JSONPlaceholder."""

import json
import logging
from pathlib import Path

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 15

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

logger = logging.getLogger(__name__)


def cargar_datos():
    """Carga los datos externos utilizados en las pruebas."""
    with (DATA_DIR / "post.json").open(
        encoding="utf-8"
    ) as archivo:
        return json.load(archivo)


def test_obtener_post():
    """GET: verifica la consulta de un recurso existente."""
    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=TIMEOUT,
    )

    assert response.status_code == 200

    payload = response.json()

    assert payload["id"] == 1
    assert isinstance(payload["title"], str)
    assert isinstance(payload["body"], str)
    assert isinstance(payload["userId"], int)

    logger.info("GET: recurso obtenido correctamente")


def test_listar_posts():
    """GET: verifica el listado de recursos."""
    response = requests.get(
        f"{BASE_URL}/posts",
        timeout=TIMEOUT,
    )

    assert response.status_code == 200

    payload = response.json()

    assert isinstance(payload, list)
    assert len(payload) > 0

    for post in payload:
        assert "id" in post
        assert "title" in post
        assert "body" in post
        assert "userId" in post

    logger.info("GET: %s recursos obtenidos", len(payload))


def test_crear_post():
    """POST: verifica la creación simulada de un recurso."""
    datos = cargar_datos()

    response = requests.post(
        f"{BASE_URL}/posts",
        json=datos,
        timeout=TIMEOUT,
    )

    assert response.status_code == 201

    payload = response.json()

    assert payload["title"] == datos["title"]
    assert payload["body"] == datos["body"]
    assert payload["userId"] == datos["userId"]
    assert isinstance(payload["id"], int)

    logger.info("POST: recurso creado correctamente")


def test_actualizar_post():
    """PUT: verifica la actualización completa de un recurso."""
    datos = cargar_datos()
    datos["id"] = 1

    response = requests.put(
        f"{BASE_URL}/posts/1",
        json=datos,
        timeout=TIMEOUT,
    )

    assert response.status_code == 200

    payload = response.json()

    assert payload["id"] == 1
    assert payload["title"] == datos["title"]
    assert payload["body"] == datos["body"]
    assert payload["userId"] == datos["userId"]

    logger.info("PUT: recurso actualizado correctamente")


def test_actualizar_parcialmente_post():
    """PATCH: verifica una modificación parcial."""
    datos = {"title": "Titulo actualizado"}

    response = requests.patch(
        f"{BASE_URL}/posts/1",
        json=datos,
        timeout=TIMEOUT,
    )

    assert response.status_code == 200

    payload = response.json()

    assert payload["id"] == 1
    assert payload["title"] == datos["title"]

    logger.info("PATCH: recurso modificado correctamente")


def test_eliminar_post():
    """DELETE: verifica la eliminación simulada."""
    response = requests.delete(
        f"{BASE_URL}/posts/1",
        timeout=TIMEOUT,
    )

    assert response.status_code == 200
    assert response.json() == {}

    logger.info("DELETE: eliminacion simulada correctamente")


def test_obtener_post_inexistente():
    """GET negativo: verifica la respuesta de un recurso inexistente."""
    response = requests.get(
        f"{BASE_URL}/posts/999999",
        timeout=TIMEOUT,
    )

    assert response.status_code == 404
    assert response.json() == {}

    logger.info("GET negativo: HTTP 404 validado")
