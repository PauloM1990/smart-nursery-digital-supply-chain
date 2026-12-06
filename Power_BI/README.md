# Control Tower de noviembre · Seis páginas

[Descargar el proyecto de seis páginas](Control_Tower_Power_BI.zip).

1. Extrae todo el ZIP en una carpeta nueva para evitar mezclarlo con el informe de apertura, que usa el mismo nombre de archivo.
2. Abre **Supply_Chain_Control_Plus.pbip** en Power BI Desktop y pulsa **Actualizar**. Las consultas contienen los datos de muestra. La carpeta `datos` incluye los CSV para inspección.
3. Usa las pestañas inferiores para cambiar de página. La página inicial es **Despachos web**.

| Página | Qué permite revisar |
|---|---|
| Compras | Órdenes emitidas, pendientes de recibir y vencidas, con fecha prometida y saldo por proveedor. |
| Despachos web | Pedidos ingresados, despachados y por despachar, con su situación de entrega. |
| Inventario al 30 de noviembre | Existencias por SKU y ubicación, posiciones y valor físico en pesos por estado. |
| Alertas de stock | SKU sin stock o con saldo crítico, con desglose por categoría. |
| Ventas de tienda | Tickets, venta neta del período y del día anterior, y ventas por categoría. |
| Exactitud de inventario | Conteos, porcentaje de exactitud y posiciones por recontar, con detalle de lote y ubicación. |

## Informe complementario de apertura

[Descargar el informe de apertura de una página](Inventario_de_Apertura.zip)

1. Descarga el ZIP y extrae su contenido en una carpeta.
2. Abre **Supply_Chain_Control_Plus.pbip** con Power BI Desktop. Mantén juntas las carpetas del informe y del modelo semántico.
3. Explora la página **01 | Inventario - Apertura** con los datos sintéticos guardados. El paquete incluye el modelo importado.

## Actualización de datos

El proyecto conserva las consultas originales del Escritorio. Para actualizar los datos en otro equipo, configura las rutas de estos tres libros en Power Query:

- Smart_Nursery_INV-002_Reconstruccion_Inventario_v1.0.xlsx
- SN_INV_VAL_001_Apertura_y_Valorizacion_v1.4 (2).xlsx
- Supply_Chain_Control_Plus_INV-003_Saldo_de_Apertura_v1.2.xlsx

Las versiones de Excel publicadas en el repositorio son posteriores. Sustituir una fuente requiere validar sus tablas y volver a conciliar los indicadores.

Versión del proyecto guardada el 6 de diciembre de 2026.

## Verificación de la apertura sintética

PBI-004 registró la revisión visual y la conciliación de indicadores contra INV-003 v2.2. Los gráficos distinguen UN, kg y L. El resumen y el detalle tienen desactivado el total general. PBI-AUTO-001 verificó la estructura PBIP y estableció una línea base para comparar el modelo semántico y el informe.
