# Pruebas y resultados

Verificación de la entrega demostrativa del 6 de diciembre de 2026.

| Componente | Qué se comprobó | Código o evidencia |
|---|---|---|
| Agente de inventario | Pasaron 46 pruebas del agente, incluidas reconstrucción de saldos, conciliación, alertas e historial. | [Suite de pruebas](../AI_Agents/INV-AGENT-001/tests) |
| Decisión de compra OC-009 | Pasó la prueba con cuatro demandas simuladas (0, 1, 110 y 120 L). Para 120 L se obtuvo un faltante de 4,48 L. | [Prueba ejecutable](../AI_Agents/test_oc009.py) · [Escenarios](../AI_Agents/OC-009-decision-conjunta.md) |
| Despacho WEB-005 | En el piloto local, informar solo la fecha dejó la incidencia en gestión. La guía, la salida física y la liberación de la reserva acreditaron el despacho. Repetir la lectura conservó un solo cierre. | [Procedimiento y resultados](../Automations/WEB-005-ciclo-de-despacho.md) |
| Excel y Power BI | Se verificaron 17, 34 y 19 hojas en los tres libros, seis páginas en el tablero operativo y una en el informe complementario de apertura. | [Inventario de hojas y páginas](../Evidence/Verificacion_entrega.json) |

## Reproducir la prueba OC-009

Desde la raíz del repositorio, con Python y openpyxl instalados:

```sh
python AI_Agents/test_oc009.py
python AI_Agents/demo_publica.py --pedido 120
```
