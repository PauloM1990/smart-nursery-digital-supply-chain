# Data Architecture & Business Logic

**Proyecto:** Supply Chain Control+  
**Caso demostrativo:** Smart Nursery Digital Supply Chain  
**Fuente de diseño:** Modelo de Datos aprobado v1.5 (19-11-2026)  
**Estado:** Línea base aprobada del prototipo

## 1. Por qué esta capa es central

El modelo de datos y la lógica de negocio son la base sobre la que se construyen Excel, Power Query, Power BI, las automatizaciones y los futuros agentes. El libro Excel aprobado no es solo una plantilla de carga: contiene el diseño de entidades, claves, relaciones, dominios controlados, reglas de negocio, diccionario de datos y casos de prueba.

Esta documentación describe la arquitectura lógica sin publicar el libro maestro ni el catálogo detallado de productos, costos o valores operacionales.

## 2. Alcance documentado del modelo v1.5

El libro aprobado contiene 17 hojas:
- LEEME
- UnidadesMedida
- EstadosInventario
- Ubicaciones
- TiposMovimiento
- Lotes
- MovimientosInventario
- IncidenciasInventario
- CasosPrueba
- Productos
- Categorias
- ProductosPlantas
- DiccionarioDatos
- Relaciones
- ReglasNegocio
- RevisionModelo
- Responsables

Incluye 100 SKU iniciales, diccionario de datos, 15 relaciones documentadas y 23 reglas de negocio. La aprobación del modelo se registró el 17-11-2026. Las hojas de inventario transaccional definen estructuras; no implican que el modelo maestro por sí solo contenga transacciones operativas reales.

## 3. Principios de modelado

### 3.1 Producto comercial y presentación

- `Productos` representa la presentación comercial vendible.
- Cada presentación vendible tiene un SKU único.
- `ProductoID` es la clave interna estable y `SKU` la clave única de negocio.
- El tamaño, formato o empaque se refleja en `PresentacionComercial`; dos presentaciones distintas pueden tener SKU diferentes.

### 3.2 Separación del maestro botánico

- `ProductosPlantas` mantiene los atributos descriptivos de la especie/tipo de planta.
- `Productos` contiene los atributos comerciales.
- Una planta puede asociarse a varios SKU (por ejemplo, distintos tamaños de maceta).
- Los productos no vegetales dejan vacío el vínculo `ProductoPlantaID`.

### 3.3 Clasificación y unidades

- `Categorias` usa `CategoriaPadreID` para la jerarquía familia/subcategoría.
- Cada SKU se asigna a una categoría específica.
- `UnidadesMedida` normaliza unidades de conteo, masa, volumen y longitud.
- Cada SKU define una unidad de inventario; los movimientos se registran en esa unidad.
- Las conversiones entre unidades de compra/venta y unidad de inventario se difieren a los módulos correspondientes y requieren un factor definido por SKU.

### 3.4 Inventario como libro de movimientos

- `MovimientosInventario` es la fuente transaccional de verdad.
- El saldo se reconstruye desde movimientos y fecha de corte; no se mantiene como saldo editable por movimiento.
- `TipoMovimientoID` determina naturaleza y efecto físico.
- La cantidad se registra positiva; el signo/efecto se deriva del tipo de movimiento.
- Transferencias y reclasificaciones requieren pares de salida/entrada vinculados; el efecto físico neto debe ser cero.

### 3.5 Lotes, estados y ubicaciones

- `Lotes` identifica lotes asociados a SKU y conserva atributos de recepción y, cuando aplica, referencia del lote del proveedor.
- El diseño híbrido contempla proveedor + SKU + lote proveedor; cuando no existe lote externo, se utiliza la referencia de detalle de recepción según la especificación.
- `EstadosInventario` distingue condición de venta (por ejemplo disponible, segunda categoría, revisión, cuarentena y merma).
- `Ubicaciones` distingue zonas físicas y declara si habilitan stock disponible.
- Stock físico y stock disponible son conceptos distintos. La disponibilidad exige estado vendible y ubicación habilitada para stock disponible.

### 3.6 Incidencias y responsables

- `IncidenciasInventario` registra hallazgos y su seguimiento.
- `Responsables` normaliza la identidad del actor mediante `ResponsableID`, evitando nombres libres en referencias.
- La estructura de `IncidenciasInventario` contempla `ResponsableID` y `FechaLimiteRevision` para el seguimiento; los movimientos de saldo inicial exigen responsable válido.

## 4. Entidades principales

| Entidad | Propósito |
|---|---|
| Productos | Maestro comercial al nivel de SKU/presentación |
| ProductosPlantas | Atributos descriptivos botánicos |
| Categorias | Jerarquía de clasificación comercial |
| UnidadesMedida | Catálogo de unidades y dimensiones |
| Lotes | Identidad y referencias de lote/recepción |
| MovimientosInventario | Registro transaccional de entradas, salidas y movimientos lógicos |
| TiposMovimiento | Catálogo de naturaleza y efecto del movimiento |
| EstadosInventario | Estado de calidad/comercialización del stock |
| Ubicaciones | Localización física y habilitación de disponibilidad |
| IncidenciasInventario | Registro y resolución de incidencias |
| Responsables | Catálogo de actores responsables |

El modelo también contiene casos de prueba, diccionario de datos, relaciones, reglas y revisión del diseño como artefactos de gobierno del modelo.

## 5. Relaciones documentadas

La hoja `Relaciones` registra 15 relaciones. Este total incluye referencias a entidades externas de integración que no forman parte de las 17 hojas del libro, como `DetalleRecepcionCompra` y `Proveedores`. Las relaciones estructurales principales incluyen:

- Categorias → Categorias: relación padre/subcategoría autorreferente 1:N.
- Categorias → Productos: una categoría puede clasificar múltiples SKU.
- UnidadesMedida → Productos: cada SKU referencia su unidad de inventario.
- ProductosPlantas → Productos: una planta puede vincularse a múltiples SKU; relación opcional para no vegetales.
- Productos → Lotes: un SKU puede tener múltiples lotes.
- Productos → MovimientosInventario: un SKU puede aparecer en múltiples movimientos.
- Lotes → MovimientosInventario: un lote puede tener múltiples movimientos.
- TiposMovimiento, EstadosInventario, Ubicaciones y UnidadesMedida → MovimientosInventario: catálogos que contextualizan cada registro.
- Responsables → MovimientosInventario: referencia opcional según tipo de operación, obligatoria para saldo inicial.
- DetalleRecepcionCompra → MovimientosInventario: referencia de integración para generar el movimiento de recepción.
- Proveedores → Lotes: referencia externa resuelta desde el módulo de Compras.

Las cardinalidades y reglas completas deben consultarse en la hoja Relaciones de la línea base interna aprobada. Esta página pública es un resumen conceptual, no reemplaza el modelo físico.

## 6. Reglas de negocio destacadas

1. SKU único por presentación comercial.
2. Separación entre datos comerciales y atributos botánicos.
3. Una planta puede tener varios SKU/presentaciones.
4. Cada SKU pertenece a una categoría específica.
5. Categorías organizadas jerárquicamente.
6. Unidad de inventario definida por SKU.
7. Conversiones de compra/venta se modelan por SKU en sus módulos.
8. MovimientosInventario es la fuente de verdad del stock.
9. Cantidad positiva; efecto derivado del tipo de movimiento.
10. Transferencias y reclasificaciones se registran como pares relacionados.
11. Estado y ubicación determinan la disponibilidad, sin confundirla con existencia física.
12. Los agentes IA solo podrán escribir cuando existan permisos, validaciones, auditoría y reversión diseñados.

El libro aprobado contiene 23 reglas (RN-001 a RN-023) en total; esta lista destaca los principios de mayor impacto arquitectónico y no sustituye el registro íntegro de reglas.

## 7. Cómo se construyó la solución en Excel

El libro Excel materializa el modelo mediante:
- tablas maestras y catálogos normalizados;
- claves primarias y referencias foráneas;
- dominios controlados para unidades, estados, ubicaciones y tipos de movimiento;
- diccionario de datos con tipos, claves, definiciones y validaciones;
- hoja de relaciones con cardinalidades y reglas;
- registro de reglas de negocio;
- casos de prueba y revisión de decisiones de diseño.

Por tanto, Excel actuó como herramienta de modelado y primera implementación estructurada, no solo como una planilla plana de inventario.

## 8. Evolución hacia Power Query y Power BI

La arquitectura posterior conserva estos principios:
- Power Query reconstruye saldos y trazabilidad desde movimientos.
- Las consultas de INV-002 separan movimientos firmados, saldo, trazabilidad y controles.
- INV-003 aplica el modelo a una fotografía de apertura documentada.
- Power BI consume las entidades y resultados para relacionar dimensiones, calcular KPI y mostrar inventario físico y disponible.

La apertura INV-003 es una aplicación de la estructura del modelo y no demuestra por sí misma la implementación de todos los módulos futuros de compras, ventas, pedidos o costos.

## 9. Límites y decisiones diferidas

El modelo v1.5 deja explícitamente para módulos posteriores:
- conversiones específicas de compra/venta;
- precios y costos con vigencia e historial;
- vocabularios controlados para ciertos atributos botánicos;
- incorporación de datos ambientales si existe un caso de uso;
- permisos, auditoría y reversión antes de habilitar escrituras de agentes.

La publicación de esta documentación no incluye catálogo completo de SKU, datos personales, proveedores reales, costos unitarios ni saldos económicos internos.

## 10. Fuente y control de cambios

Documento derivado de **Modelo_de_Datos_Aprobado_v1.5.xlsx**, aprobado como línea base del proyecto. Cualquier cambio de entidades, claves, cardinalidades o reglas debe proponerse como nueva versión del modelo y evaluarse por impacto en Excel, Power Query, Power BI, pruebas y agentes.

