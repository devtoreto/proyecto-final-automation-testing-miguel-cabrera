# Matriz de trazabilidad de consignas

| Requisito | Implementación / evidencia | Estado |
|---|---|---|
| Python, Pytest, Selenium, Requests | `requirements.txt`, `tests/` | Validado localmente |
| Organización y POM | `pages/`, `tests/`, `utils/`, `data/` | Implementado y ejecutado |
| Cinco pruebas UI como mínimo | `test_saucedemo.py`, `test_checkout.py`, `test_login_negative.py` | 9 aprobadas |
| Flujos y escenario negativo | Login, inventario, carrito, checkout y mensajes de error | Validado |
| Parametrización y datos externos | `data/login.csv`, `data/post.json`, `data/checkout.json` | Validado |
| Screenshots automáticos de fallos | `tests/conftest.py`, `evidencias/diagnostico-fallos/` | Guardado de PNG comprobado en ejecución anterior; revisar visualización HTML del fallo |
| Tres pruebas API como mínimo | `tests/test_api_example.py` | 7 aprobadas |
| GET, POST, DELETE | `test_obtener_post`, `test_crear_post`, `test_eliminar_post` | Validado |
| Validación HTTP/JSON y errores | Pruebas API positivas y HTTP 404 | Validado |
| Encadenamiento de peticiones | No implementado; API de persistencia simulada | Opcional |
| Reporte HTML y duración | `evidencias/final-20261204-011710/reporte-final.html` | Generado |
| Logging | `evidencias/final-20261204-011710/logs/execution.log` | Generado |
| Git, commits, ramas y fusiones | Historial del repositorio, ramas `feature/api-testing` y `docs/evidencias-finales` | Verificado previamente |
| README e instrucciones | `README.md` | Documentación preparada |
| GitHub Actions | `.github/workflows/automation.yml` | Opcional; ejecución remota pendiente de verificar |
| Repositorio público y enlace | Repositorio de entrega | Confirmar publicación final y visibilidad |

La aprobación de 16 escenarios corresponde a la ejecución local observada, no a una certificación externa de todos los requisitos.
