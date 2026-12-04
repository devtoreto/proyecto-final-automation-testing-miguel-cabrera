# Plan y casos de prueba

## Objetivo

Validar los flujos principales de SauceDemo y los contratos básicos de JSONPlaceholder. Se incluyen casos positivos, negativos y un flujo de compra de principio a fin.

## Estrategia

Pruebas UI con Selenium y POM; pruebas API con Requests y aserciones Pytest. Datos externos CSV y JSON. Cada escenario UI dispone de una sesión independiente. Se utiliza Chrome en la validación final y se ofrecen opciones de Firefox y modo visible. Los resultados se registran en HTML, XML, logs y capturas.

## Casos ejecutados

| ID | Prueba | Resultado esperado | Resultado local |
|---|---|---|---|
| UI-01 | `test_login_exitoso` | Acceso al inventario, logo y título correctos | PASSED |
| UI-02 | `test_login_rechazado[locked]` | Mensaje de usuario bloqueado | PASSED |
| UI-03 | `test_login_rechazado[wrong-password]` | Mensaje de credenciales incorrectas | PASSED |
| UI-04 | `test_login_rechazado[empty-user]` | Mensaje de usuario requerido | PASSED |
| UI-05 | `test_catalogo_productos` | Catálogo, controles, nombre y precio visibles | PASSED |
| UI-06 | `test_agregar_producto_carrito` | Contador y producto correctos en carrito | PASSED |
| UI-07 | `test_eliminar_producto_carrito` | Carrito vacío tras eliminar el producto | PASSED |
| UI-08 | `test_checkout_completo` | Resumen y confirmación de compra | PASSED |
| UI-09 | `test_checkout_datos_incompletos` | Mensaje de nombre obligatorio | PASSED |
| API-01 | `test_obtener_post` | HTTP 200, ID y tipos JSON correctos | PASSED |
| API-02 | `test_listar_posts` | HTTP 200, lista no vacía y campos requeridos | PASSED |
| API-03 | `test_crear_post` | HTTP 201, datos enviados e ID entero | PASSED |
| API-04 | `test_actualizar_post` | HTTP 200, ID y datos actualizados | PASSED |
| API-05 | `test_actualizar_parcialmente_post` | HTTP 200, ID y título actualizado | PASSED |
| API-06 | `test_eliminar_post` | HTTP 200 y objeto vacío | PASSED |
| API-07 | `test_obtener_post_inexistente` | HTTP 404 y objeto vacío | PASSED |

## Criterios de aceptación

Al menos cinco escenarios UI y tres API, métodos GET/POST/DELETE, escenarios negativos, datos externos, POM, logging, reportes y captura automática de fallos. Las pruebas deben poder ejecutarse independientemente y no depender de cambios persistentes en JSONPlaceholder.

Resultado de la ejecución local del 04/12/2026: 16 aprobadas de 16 ejecutadas. La verificación de CI y la visibilidad pública deben comprobarse en GitHub.
