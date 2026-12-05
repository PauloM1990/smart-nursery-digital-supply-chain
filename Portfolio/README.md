# Supply Chain Control+ | Una decisión de abastecimiento que puedes probar

**¿Qué le prometes a un cliente que pide 120 litros si el sistema muestra 115,52 y la orden de reposición lleva seis días de atraso?** Este piloto usa un vivero como caso demostrativo. Conecta compras, inventario, ventas y despachos para que una persona pueda decidir con evidencia. Todos los datos de la demostración son sintéticos.

## Qué ve el usuario

En Power BI, el encargado identifica stock crítico, ubicación por lote, OC pendientes y pedidos web por despachar. Los especialistas reúnen información para decidir qué hacer. Inventario comprueba disponibilidad y conteos; Distribución revisa reservas y promesas; Compras evalúa cobertura y fechas. Una bandeja local conserva el aviso, el responsable que lo toma y la evidencia que permite cerrarlo.

## Una decisión explicada

En el caso OC-009, el sistema registra 115,52 L disponibles en dos ubicaciones. El stock de seguridad es 15 L. Para este SKU el libro carece de un conteo físico registrado. Una OC vencida no suma unidades disponibles. Si llega una solicitud de 120 L, faltan 4,48 L. En checkout, el piloto recomienda bloquear la confirmación hasta validar cobertura. Si el pedido ya fue confirmado excepcionalmente, el supervisor indicó verificar el saldo y acordar una entrega parcial con el cliente.

## Probar la regla pública

Necesitas Python 3 y el paquete openpyxl, importado por el evaluador compartido. Desde un entorno Python y una carpeta de trabajo:

```sh
git clone --branch avance/control-tower-decision-oc009 https://github.com/PauloM1990/smart-nursery-digital-supply-chain.git
cd smart-nursery-digital-supply-chain
python -m pip install openpyxl
python AI_Agents/demo_publica.py --pedido 120
python AI_Agents/test_oc009.py
```

El primer comando de Python que ejecuta la demo devuelve un saldo proyectado de −4,48 L, un faltante de 4,48 L y una recomendación para revisión. La prueba automática cubre cuatro escenarios. El evaluador funciona sin cuenta de Power BI, sin claves de IA y sin descargar el libro interno.

Prueba `python AI_Agents/demo_publica.py --pedido 110`. Quedan 5,52 L y la prioridad cambia porque se cruza el mínimo. Con `--pedido 1` quedan 114,52 L y corresponde un seguimiento ordinario. Para explorar otro negocio cambia también `--disponible` y `--seguridad`. Mantén todos los valores en la misma unidad.

## Tecnología y alcance

| Componente | Función | Evidencia disponible |
|---|---|---|
| Excel y Power Query | Registro de pedidos, movimientos, reservas y conteos | Modelo y documentación; libros completos de operación en el entorno local |
| Power BI y DAX | Seis vistas operativas y comparación de dos cortes | Prueba local de cuatro a tres pedidos pendientes tras un despacho |
| Python y SQLite | Especialistas por reglas, intercambio de evidencia y memoria de revisión | Evaluador y prueba pública de OC-009; memoria y especialistas completos probados localmente |
| n8n | Orquestación manual, deduplicación y seguimiento | [Prueba de atención WEB-005](../Testing/WEB-005-ciclo-de-despacho.md) |

## Cómo se definió el criterio

La IA apoyó el desarrollo. La lógica operativa proviene de decisiones del supervisor convertidas en reglas y casos de aceptación. Por ejemplo: reservar al confirmar una venta web; descontar físico al despachar; alertar desde el primer día de atraso; conservar una corrección con su contexto; exigir guía, salida física y liberación de reserva para cerrar el despacho. La memoria conserva decisiones explícitas. Los especialistas actuales ejecutan reglas deterministas.

## Cómo llevar el enfoque a otro proceso

1. Elegir una decisión concreta, quién responde por ella y el plazo.
2. Identificar qué datos la justifican, su unidad, su fecha de corte y qué evidencia podría faltar.
3. Definir la acción permitida al sistema y qué decisión requiere una persona.
4. Probar tres casos: operación normal, cruce de umbral y excepción. Repetir el mismo evento para verificar que no genere avisos duplicados.
5. Elegir la evidencia de cierre. Un despacho se verifica con su salida; una entrega al cliente necesita una confirmación posterior.

[Detalle de la prueba de compras](../AI_Agents/OC-009-decision-conjunta.md) · [Prueba unitaria](../AI_Agents/test_oc009.py) · [Política de publicación y uso](../README.md#licencia-y-uso)
