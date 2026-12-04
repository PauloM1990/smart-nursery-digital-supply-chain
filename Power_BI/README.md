# Power BI Control Tower

La página **Inventario de apertura** de Supply Chain Control+ está conciliada y verificada en Power BI Desktop para el escenario sintético.

- **PBI-001 a PBI-003:** modelo, relaciones y medidas de apertura completados según el registro del proyecto.
- **PBI-004:** cierre local con revisión visual y conciliación de KPI contra INV-003 v2.2. La página muestra posiciones, SKU y lotes, stock físico y disponible por unidad, y detalle por lote de apertura.
- **PBI-AUTO-001:** verificación de la estructura PBIP y línea base de comparación para el modelo semántico y el informe.

Los gráficos separan el stock por unidad. Tanto el resumen como el detalle tienen el total general desactivado. La conciliación de los indicadores se realizó contra INV-003 v2.2. La consulta del modelo sigue referenciando la versión anterior del archivo de apertura, por lo que un cambio de fuente requiere una validación propia.

El PBIP, el PBIX, sus definiciones completas y los libros fuente se conservan en el entorno local. Esta carpeta documenta su estado.
