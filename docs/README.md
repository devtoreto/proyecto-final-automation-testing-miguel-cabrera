# QA Automation Testing Framework

Proyecto final de Automation Testing — Miguel Cabrera

Framework de pruebas automatizadas de interfaz web y API, desarrollado a partir de la preentrega realizada con anterioridad para la ampliación del código, la depuración y la documentación.

## Objetivo y alcance

Automatizar flujos funcionales y negativos de SauceDemo y validar respuestas HTTP y JSON de JSONPlaceholder mediante una arquitectura mantenible basada en Page Object Model (POM).

- UI: https://www.saucedemo.com/
- API: https://jsonplaceholder.typicode.com/

## Tecnologías

Python, Pytest, Selenium WebDriver, Requests, pytest-html, Git, GitHub y GitHub Actions. Entorno de ejecución final: Linux, Python 3.12.3, Pytest 9.2.0, pytest-html 4.2.0 y Chrome.

## Estructura

```text
pages/                 # Page Objects: base, login, inventario, carrito y checkout
tests/                 # Pruebas UI y API; fixtures y captura de evidencias
data/                  # Datos CSV y JSON
utils/                 # Esperas explícitas y utilidades Selenium
docs/                  # Documentación técnica
reports/               # Resultados locales generados durante la ejecución
evidencias/            # Resultados conservados para revisión
.github/workflows/     # Configuración de integración continua
pytest.ini             # Configuración de Pytest
requirements.txt       # Dependencias
```

## Instalación en Linux

Se requiere Python 3, soporte de entornos virtuales, Chrome o Firefox y conectividad a Internet. Selenium Manager puede gestionar los drivers automáticamente.

```bash
git clone https://github.com/devtoreto/proyecto-final-automation-testing-miguel-cabrera.git
cd proyecto-final-automation-testing-miguel-cabrera
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

## Ejecución

```bash
python -m pytest --collect-only -q
python -m pytest -v --html=reports/reporte-final.html --self-contained-html --junitxml=reports/resultados.xml
```

Navegador visible:

```bash
python -m pytest -v --headed --step-delay=1
```

Pruebas API únicamente:

```bash
python -m pytest tests/test_api_example.py -v
```

Pruebas UI únicamente:

```bash
python -m pytest tests/test_checkout.py tests/test_login_negative.py tests/test_saucedemo.py -v
```

Firefox (requiere navegador instalado):

```bash
python -m pytest -v --browser=firefox
```

## Arquitectura y datos

Las pruebas contienen las aserciones; los Page Objects encapsulan las interacciones con Selenium. BasePage centraliza esperas, clics, escritura y navegación. Cada prueba UI crea una instancia independiente del navegador mediante una fixture y la cierra al finalizar. Los datos de login se parametrizan mediante `data/login.csv`; los datos de API y checkout se leen desde `data/post.json` y `data/checkout.json`.

Las credenciales de SauceDemo son públicas y de demostración. La configuración del navegador temporal evita interrupciones del gestor de contraseñas durante las pruebas; no debe reutilizarse para navegación personal.

## Resultados de ejecución local — 04/12/2026

| Categoría | Ejecutadas | Aprobadas | Fallidas |
|---|---:|---:|---:|
| UI | 9 | 9 | 0 |
| API | 7 | 7 | 0 |
| Total | 16 | 16 | 0 |

Duración total: **12,79 segundos**. Tasa de aprobación: **100 %**. La ejecución previa registró dos fallos de navegación durante checkout; tras ajustar la configuración de Chrome, ambas pruebas aprobaron y posteriormente la suite completa también aprobó.

## Reportes y evidencias

- [Reporte HTML final](evidencias/final-20261204-011710/reporte-final.html): descargar y abrir localmente en un navegador para visualizar el reporte interactivo.
- [Resultados XML](evidencias/final-20261204-011710/resultados.xml): resultados compatibles con herramientas de CI.
- [Log de ejecución](evidencias/final-20261204-011710/logs/execution.log): pasos y diagnósticos; puede incluir ejecuciones anteriores.
- [Capturas exitosas](evidencias/final-20261204-011710/screenshots/OK/): evidencias visuales de los flujos.
- [Capturas de fallos anteriores](evidencias/diagnostico-fallos/): evidencias de diagnóstico, separadas de los resultados finales.

El reporte HTML muestra el estado y duración de cada prueba. PASSED indica que se cumplieron las aserciones; FAILED indica una aserción fallida o una excepción durante la prueba; ERROR indica un problema de preparación o finalización; SKIPPED indica una prueba omitida. El hook de Pytest guarda capturas de fallos UI con identificador y fecha/hora y las incorpora al reporte cuando el navegador está disponible.

## Integración continua

El workflow de GitHub Actions está configurado para ejecutar la suite y almacenar los reportes como artefactos. Consultar la pestaña Actions del repositorio para comprobar el resultado de cada ejecución. La ejecución remota todavía no está confirmada en este informe.

## Limitaciones y mejoras futuras

JSONPlaceholder simula POST, PUT, PATCH y DELETE: las operaciones no persisten cambios reales. La disponibilidad de los sitios externos y de los navegadores puede afectar las ejecuciones. La prueba local final se realizó con Chrome; la ejecución completa en Firefox queda como verificación futura. Se puede ampliar la cobertura con ordenamiento, múltiples productos, pruebas adicionales de API y ejecución multinavegador.

## Documentación complementaria

- [Plan y casos de prueba](docs/PLAN_Y_CASOS.md)
- [Matriz de trazabilidad](docs/MATRIZ_TRAZABILIDAD.md)
- [Resultados y diagnóstico](docs/RESULTADOS.md)

## Repositorio

https://github.com/devtoreto/proyecto-final-automation-testing-miguel-cabrera
