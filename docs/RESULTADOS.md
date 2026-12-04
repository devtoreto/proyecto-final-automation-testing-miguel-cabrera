# Resultados y diagnóstico

## Ejecución final

Fecha: 04/12/2026. Entorno: Linux, Python 3.12.3, Pytest 9.2.0, pytest-html 4.2.0 y Chrome.

| Métrica | Valor |
|---|---:|
| Total | 16 |
| UI | 9 |
| API | 7 |
| Aprobadas | 16 |
| Fallidas | 0 |
| Duración | 12,79 s |
| Tasa de aprobación | 100 % |

## Evolución

En una ejecución anterior se registraron 14 pruebas aprobadas y dos fallos por TimeoutException durante la navegación de checkout. Los logs confirmaron la captura automática de PNG. El navegador de pruebas fue ajustado para evitar advertencias del gestor de contraseñas asociadas con las credenciales públicas de demostración. Después del ajuste, los dos casos de checkout aprobaron en 12,90 s y finalmente las 16 pruebas aprobaron juntas en 12,79 s. La advertencia del navegador es una explicación probable, no una causa raíz demostrada de forma independiente.

## Evidencias

Los resultados finales se conservaron en `evidencias/final-20261204-011710/`: reporte HTML, XML, log y 13 capturas PNG de escenarios exitosos. Los PNG de fallos anteriores se copiaron a `evidencias/diagnostico-fallos/`. Los logs pueden contener registros acumulados de ejecuciones previas y no deben interpretarse como fallos de la última ejecución.

El mensaje de tubería rota al abrir el navegador ocurrió después de finalizar Pytest; no cambia el resultado informado por la suite. Abrir el HTML descargado para comprobar su visualización.

## Pendientes de verificación externa

Confirmar la visualización del reporte de fallo con captura incorporada, la publicación final de archivos, la visibilidad pública del repositorio y el resultado de GitHub Actions. No se atribuyen resultados a CI ni a Firefox sin una ejecución comprobada.
