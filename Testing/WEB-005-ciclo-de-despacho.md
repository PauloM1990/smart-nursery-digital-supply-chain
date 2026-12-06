# Prueba de despacho WEB-005

[Procedimiento, resultados y condiciones para cerrar una incidencia](../Automations/WEB-005-ciclo-de-despacho.md).

Una orden marcada como atendida puede seguir pendiente de despacho. En el escenario del vivero, el piloto separa tres hitos: el sistema detecta el atraso, una persona toma el caso y la fuente de pedidos confirma la salida.

## Qué se probó

1. Un flujo manual de n8n 2.50.7 leyó una copia local del libro de noviembre. El servicio creó un aviso de despacho y registró un escalamiento al supervisor en la bandeja interna.
2. Un encargado de prueba tomó el aviso. Repetir el acuse conservó el registro original.
3. Al informar fecha de despacho sin guía, la incidencia siguió en gestión.
4. Al aparecer la guía y comprobar la salida física y la liberación de la reserva, el caso pasó a despacho confirmado. Repetir la lectura no generó un segundo cierre.

La evidencia de despacho acredita la salida del pedido. Confirmar que el cliente lo recibió requiere otro evento. La bandeja y el supervisor son locales al piloto. La prueba se ejecutó con un pedido de ejemplo y un responsable de prueba para documentar el recorrido sin exponer datos comerciales ni personales.

## Control de fecha

En una sesión aislada de Power BI se contrastaron dos cortes de la misma muestra. Tras registrar el despacho había tres pedidos pendientes, frente a cuatro en el corte inicial. La fecha de corte también gobierna el cálculo de ventas del día anterior, incluso en un día sin ventas.

## Qué puede reproducirse públicamente

La [prueba de decisión OC-009](../AI_Agents/OC-009-decision-conjunta.md) y su prueba unitaria ilustran cómo las recomendaciones de los especialistas cambian con la disponibilidad. Los detalles de los libros, rutas, costos y conexiones se mantienen en el entorno local.
