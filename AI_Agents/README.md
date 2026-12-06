# Agentes y decisiones de inventario

- [Ejecutar la decisión OC-009](demo_publica.py)
- [Reglas de decisión](oc009_decision.py)
- [Cuatro escenarios y criterios del supervisor](OC-009-decision-conjunta.md)
- [Prueba de los escenarios](test_oc009.py)
- [Agente de inventario INV-AGENT-001](INV-AGENT-001/README.md)
- [Diseño de los agentes](Framework_v0.1.docx)

## Probar la decisión OC-009

Desde la raíz de la descarga completa, con Python 3 y openpyxl instalados, ejecuta:

~~~sh
python AI_Agents/demo_publica.py --pedido 120
python AI_Agents/test_oc009.py
~~~

Con 115,52 L disponibles, una solicitud de 120 L deja un faltante de 4,48 L.
