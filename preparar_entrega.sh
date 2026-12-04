
#!/usr/bin/env bash

set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

FECHA="$(date +%Y%m%d-%H%M%S)"
DESTINO="evidencias/ejecucion-$FECHA"

echo "============================================"
echo " QA AUTOMATION - PREPARACION DE ENTREGA"
echo "============================================"

# Verificar repositorio
git rev-parse --is-inside-work-tree >/dev/null

# Preparar entorno virtual
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "[1/8] Instalando dependencias..."

python -m pip install -r requirements.txt

echo "[2/8] Validando dependencias..."

python -m pip check

echo "[3/8] Validando sintaxis Python..."

python -m compileall -q pages tests utils

echo "[4/8] Preparando directorios..."

mkdir -p "$DESTINO"
mkdir -p reports/screenshots/OK
mkdir -p reports/screenshots/FAIL
mkdir -p reports/logs

echo "[5/8] Detectando pruebas..."

python -m pytest --collect-only -q \
    | tee "$DESTINO/casos-detectados.txt"

echo "[6/8] Ejecutando pruebas..."

set +e

python -m pytest -v \
    --html="$DESTINO/reporte-final.html" \
    --self-contained-html \
    --junitxml="$DESTINO/resultados.xml" \
    2>&1 | tee "$DESTINO/ejecucion.txt"

RESULTADO=${PIPESTATUS[0]}

set -e

echo "[7/8] Guardando evidencias..."

cp -a reports/screenshots "$DESTINO/"
cp -a reports/logs "$DESTINO/"

python --version > "$DESTINO/entorno.txt"
python -m pip freeze >> "$DESTINO/entorno.txt"

git rev-parse HEAD > "$DESTINO/commit-base.txt"

echo "[8/8] Generando resumen..."

python - "$DESTINO" <<'PYTHON'
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

destino = Path(sys.argv[1])
root = ET.parse(destino / "resultados.xml").getroot()

cases = list(root.iter("testcase"))

total = len(cases)
failed = sum(c.find("failure") is not None for c in cases)
errors = sum(c.find("error") is not None for c in cases)
skipped = sum(c.find("skipped") is not None for c in cases)
passed = total - failed - errors - skipped

duration = sum(float(c.get("time", 0)) for c in cases)
percentage = passed / total * 100 if total else 0

api = sum("test_api" in c.get("classname", "") for c in cases)
ui = total - api

summary = f"""# Resultados de ejecución

| Metrica | Resultado |
|---|---:|
| Total | {total} |
| Aprobadas | {passed} |
| Fallidas | {failed} |
| Errores | {errors} |
| Omitidas | {skipped} |
| UI | {ui} |
| API | {api} |
| Tiempo acumulado | {duration:.2f} s |
| Porcentaje aprobado | {percentage:.2f}% |

## Casos ejecutados

"""

for case in cases:
    status = "PASSED"
    if case.find("failure") is not None:
        status = "FAILED"
    elif case.find("error") is not None:
        status = "ERROR"
    elif case.find("skipped") is not None:
        status = "SKIPPED"

    summary += f"- {case.get('name')}: {status}\n"

(destino / "RESUMEN.md").write_text(
    summary, encoding="utf-8"
)

print(summary)

print("\nCONTROL DE COBERTURA")
print("UI:", "OK" if ui >= 5 else "PENDIENTE")
print("API:", "OK" if api >= 3 else "PENDIENTE")
PYTHON

echo "============================================"
echo "Evidencias: $DESTINO"
echo "Codigo de salida Pytest: $RESULTADO"
echo "============================================"

git status --short

if [ "$RESULTADO" -ne 0 ]; then
    echo "Hay pruebas fallidas o errores."
    exit "$RESULTADO"
fi

echo "Ejecucion completada correctamente."
