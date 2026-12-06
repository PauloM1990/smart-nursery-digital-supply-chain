# Decisión conjunta sobre una orden de compra atrasada

**Prueba local · 5 de diciembre de 2026.** Corte de prueba del 30 de noviembre con identificadores y cantidades preparados para proteger la información del vivero. La pregunta de evaluación fue si una promesa de despacho cambia la prioridad de una compra atrasada.

## Evidencia que recibe cada especialidad

- Inventario consolidó el disponible de dos ubicaciones y lo contrastó con el stock de seguridad. El libro no contenía un conteo físico del SKU seleccionado. El saldo procede del sistema.
- Distribución revisó pedidos web activos. Las reservas existentes ya estaban descontadas del disponible. Los pedidos hipotéticos se agregaron en memoria para la prueba.
- Compras recibió ambas lecturas. La orden tenía seis días de atraso y saldo pendiente. La recepción futura quedó fuera del disponible. La decisión de compra o reprogramación corresponde al supervisor.

## Resultado de cuatro escenarios

| Demanda adicional para el día siguiente | Saldo proyectado | Recomendación |
|---|---:|---|
| Sin pedido nuevo | 115,52 L | Solicitar nueva fecha en el seguimiento ordinario |
| 1 L | 114,52 L | Mantener el seguimiento ordinario |
| 110 L | 5,52 L | Verificar el saldo y pedir fecha firme. El stock de seguridad es 15 L |
| 120 L | −4,48 L | Priorizar recuento y evaluar entrega parcial o abastecimiento alternativo antes de comprometer el despacho |

La prueba comprobó que un pedido pequeño conserva la recomendación y que cruzar el umbral de seguridad o agotar el disponible la cambia. La implementación ejecuta tres funciones deterministas que intercambian resultados en un proceso local. La coordinación entre agentes IA independientes, el aprendizaje a partir de decisiones humanas y la evaluación de proveedores quedan para una fase posterior.

## Evidencia operativa previa

El informe de Power BI reúne compras, despachos web, inventario, alertas, ventas y conteos. En una prueba independiente, n8n 2.50.7 ejecutó cuatro lecturas del reporte operativo. Detectó un nuevo atraso, suprimió su repetición y registró su resolución al reprogramar la orden. El flujo se ejecutó manualmente sobre una copia temporal.