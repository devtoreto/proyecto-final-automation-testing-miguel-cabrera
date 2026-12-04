# Guía de continuación de la preentrega

Base: preentrega de Miguel Cabrera, conservada con su historial Git.

| Requisito | Estado de implementación |
|---|---|
| UI: mínimo cinco ejecuciones | Tres originales y tres parametrizadas negativas; pendiente ejecutar |
| POM | Ejemplo LoginPage; migrar catálogo y carrito y crear CheckoutPage |
| CSV | Datos negativos de login |
| JSON | Payload de ejemplo; pendiente usar en POST |
| API | GET de ejemplo; completar POST y DELETE y escenario 404 |
| Screenshots | Fecha UTC y adjunto HTML de fallos cuando hay navegador |
| Logging | Conservado de la preentrega |
| CI | Workflow de ejemplo; pendiente validar en GitHub |
| Git | Historial original conservado, cambios nuevos sin commit |

## Ejercicios pendientes
1. Migrar los selectores de los tests originales a InventoryPage y CartPage, manteniendo las assertions en los tests.
2. Crear CheckoutPage con acciones para completar nombre, apellido, código postal y confirmar la compra; validar el mensaje final. Añadir un escenario con dato obligatorio ausente.
3. En POST /posts leer data/post.json, enviar json=payload y comprobar 201, id y campos. En DELETE /posts/1 comprobar 200 y respuesta vacía JSON. JSONPlaceholder simula modificaciones, no persiste los cambios. Añadir GET /posts/999999 y comprobar 404.
4. Ejecutar scripts/test.sh y registrar resultados reales. Verificar captura en un fallo deliberado local y revertirlo. No presentar resultados inventados.
5. Revisar los cambios con git diff y git status.
