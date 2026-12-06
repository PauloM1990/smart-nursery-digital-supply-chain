# Supply Chain Control+ | Compras, inventario, ventas y despachos

Supply Chain Control+ es un proyecto demostrativo terminado de arquitectura de datos y analítica de la cadena de suministro para el caso del Vivero Rincón Verde. Incluye un tablero de Power BI de seis páginas con datos sintéticos, tres libros de Excel y un caso de decisión de abastecimiento que se puede ejecutar en Python.

El caso OC-009 muestra cómo usar el stock disponible, las reservas y las fechas de las órdenes de compra para decidir si se puede comprometer una entrega.

**[Explorar el tablero de seis páginas (ZIP)](Power_BI/Control_Tower_Power_BI.zip)** · **[Probar la decisión OC-009](AI_Agents/README.md#probar-la-decisión-oc-009)**

## Archivos del caso demostrativo

| Qué quieres revisar | Acceso directo |
|---|---|
| Tableros de Power BI | [Control Tower de seis páginas (ZIP)](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Power_BI/Control_Tower_Power_BI.zip) · [Inventario de apertura (ZIP)](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Power_BI/Inventario_de_Apertura.zip) · [Vista previa de apertura](Power_BI/Inventario_Apertura.png) · [Guía](Power_BI/README.md) |
| Libros de Excel | [Modelo de datos · 17 hojas](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Excel/Modelo_de_Datos_Aprobado_v1.5.xlsx) · [Reconstrucción de inventario · 34 hojas](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Excel/Supply_Chain_Control_Plus_INV-002_Reconstruccion_Inventario_v1.7.xlsx) · [Saldo de apertura · 19 hojas](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Excel/Supply_Chain_Control_Plus_INV-003_Saldo_de_Apertura_v2.2_ACTUALIZADO.xlsx) |
| Arquitectura | [Diagrama de relaciones](Data_Model/02_Entity_Relationship_Diagram.md) · [Modelo y reglas de negocio](Data_Model/01_Data_Architecture_Business_Logic.md) · [Especificación de inventario y valorización](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Documentation/DM-INV-001_v1.2.docx) |
| Decisión OC-009 en Python | [Ejemplo e instrucciones](AI_Agents/README.md) · [Código de la demo](AI_Agents/demo_publica.py) · [Prueba automática](AI_Agents/test_oc009.py) |
| Datos, pruebas y automatización | [Ocho tablas del tablero](Data/README.md) · [Flujo WEB-005](Automations/WEB-005-ciclo-de-despacho.md) · [Agente de inventario](AI_Agents/INV-AGENT-001/README.md) · [Evidencia de verificación](Evidence/Verificacion_entrega.json) · [Descargas verificadas](Releases/README.md) |
| Documentación del proyecto | [Plan Maestro v2.0](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Documentation/Plan_Maestro_v2.0.docx) · [Adenda v2.1](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Documentation/Continuidad_v2.1.docx) · [Adenda v2.2](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Documentation/Continuidad_v2.2.docx) · [Framework de agentes](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/AI_Agents/Framework_v0.1.docx) · [Registro de transición](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Documentation/Registro_Transicion_v1.0.docx) |

[Descargar esta rama completa en un ZIP](https://codeload.github.com/PauloM1990/smart-nursery-digital-supply-chain/zip/refs/heads/deliverables/synthetic-workbooks). Incluye los tableros, los tres Excel y los documentos.

## Qué puedes probar

**Power BI.** Extrae todo el ZIP, abre el archivo PBIP en Power BI Desktop y pulsa **Actualizar**. El modelo incorpora sus datos de ejemplo. [Guía de apertura y navegación](Power_BI/README.md).

| Página | Qué permite revisar |
|---|---|
| Compras | Órdenes emitidas, pendientes de recibir y vencidas, con fecha prometida y saldo por proveedor. |
| Despachos web | Pedidos ingresados, despachados y por despachar, con su situación de entrega. |
| Inventario al 30 de noviembre | Existencias por SKU y ubicación, posiciones y valor físico en pesos por estado. |
| Alertas de stock | SKU sin stock o con saldo crítico, con desglose por categoría. |
| Ventas de tienda | Tickets, venta neta del período y del día anterior, y ventas por categoría. |
| Exactitud de inventario | Conteos, porcentaje de exactitud y posiciones por recontar, con detalle de lote y ubicación. |

**Python · OC-009.** Ante un pedido de 120 L y una disponibilidad de 115,52 L, el evaluador calcula un faltante de 4,48 L. Recomienda priorizar el recuento y revisar una entrega parcial o alternativa antes de comprometer el despacho. Inventario aporta el saldo, Distribución revisa los compromisos y Compras evalúa la orden vencida. La decisión final corresponde al supervisor. [Ver los cuatro escenarios](AI_Agents/OC-009-decision-conjunta.md) · [Abrir la prueba pública](AI_Agents/test_oc009.py).

## Qué se entregó y cómo se verificó

| Entrega | Verificación |
|---|---|
| **Excel y Power Query.** Modelo de datos v1.5, reconstrucción de inventario v1.7 y saldo de apertura v2.2. | Se compararon las 70 hojas publicadas con las fuentes del proyecto (17, 34 y 19 por libro). [Inventario de hojas](Evidence/Verificacion_entrega.json) |
| **Power BI.** Tablero de seis páginas con datos de ejemplo incorporados e informe complementario de apertura (PBI-004). | Se comprobaron las seis páginas del ZIP público. Para PBI-004 se conciliaron los indicadores con INV-003 v2.2 y se revisó el diseño en Power BI Desktop. [Guía de ambos informes](Power_BI/README.md) |
| **Agentes de decisión.** Agente de inventario de solo lectura y evaluador público OC-009. La integración de Compras, Inventario y Distribución se probó localmente. | Pasaron las 46 pruebas del agente de inventario y la prueba pública de OC-009. [Código y pruebas](AI_Agents/README.md) |
| **Valorización CPPM.** Piloto local con tratamiento de costos faltantes y recálculo sujeto a aprobación. | Se comprobó que la revisión conservaba la valorización anterior y los saldos físicos. [Adenda de continuidad v2.2](Documentation/Continuidad_v2.2.docx) |
| **n8n.** Dos flujos manuales de apertura y valorización probados localmente. | Se verificaron el registro de la decisión, la repetición de una ejecución y la recuperación del historial. [Evidencia del piloto](Documentation/Continuidad_v2.2.docx) |

### Inventario de apertura

El informe complementario de apertura reconstruye 120 movimientos de 100 SKU y concilia 118 posiciones. [Descargar inventario de apertura (una página)](Power_BI/Inventario_de_Apertura.zip).

[![Inventario de apertura con 118 posiciones, 100 SKU y 100 lotes](Power_BI/Inventario_Apertura.png)](Power_BI/Inventario_Apertura.png)

[Ver el diagrama del modelo de datos](Data_Model/02_Entity_Relationship_Diagram.md)

Para actualizar las consultas del informe complementario de apertura en otro equipo, configura las rutas de los Excel indicados en la [guía](Power_BI/README.md).

## Data Architecture & Business Logic

El modelo de datos es uno de los activos centrales del proyecto. La línea base aprobada v1.5 define el catálogo comercial a nivel de SKU/presentación, la separación entre productos y atributos botánicos, categorías jerárquicas, unidades de medida, lotes, movimientos, estados, ubicaciones, incidencias y responsables.

El trabajo incluye claves, relaciones, granularidad, diccionario de datos, reglas de negocio, casos de prueba y revisión del modelo. Excel fue la primera materialización estructurada de esa arquitectura, no una simple planilla plana.

**Documento técnico:** [Data Architecture & Business Logic](Data_Model/01_Data_Architecture_Business_Logic.md).

## Alcance de inventario y valorización

INV-003 consolida 100 SKU, 100 lotes técnicos, 120 movimientos fuente y 118 posiciones de apertura. Las cantidades y valorizaciones corresponden exclusivamente a un escenario sintético de demostración; los importes de los tres libros publicados corresponden al caso sintético.

La apertura representa el inventario al corte del 17 de noviembre de 2026. El piloto de valorización cubre los escenarios documentados con datos sintéticos. La recuperabilidad del IVA y la incorporación de costos indirectos quedan fuera de su alcance.

## Estructura del repositorio

- `00_Master_Plan.md`: plan original e historial de hitos.
- `01_Metodologia_Trabajo.md`: ciclo de trabajo y criterios de cierre.
- `02_Registro_Decisiones.md`: decisiones arquitectónicas y de gobierno.
- `03_Registro_Sesiones.md`: historial y continuidad.
- `Data_Model/`: arquitectura de datos y lógica de negocio.
- `Excel/`: fuentes y libros de trabajo.
- `Data/`: datasets demostrativos.
- `Power_BI/`: modelo, medidas y reportes.
- `AI_Agents/`: diseño y evaluación de agentes.
- `Automations/`: flujos e integraciones.
- `Testing/`: pruebas y evidencias.
- `Evidence/`: evidencias de validación.
- `Releases/`: entregas publicables.

Cada carpeta de esta entrega incluye archivos del proyecto y un índice. La documentación de WEB-005 describe la prueba manual ejecutada localmente.

## Principios de control

1. Distinguir diseñado, implementado, probado, validado, aprobado y desplegado.
2. Preservar líneas base aprobadas; desarrollar en ramas y revisar mediante pull request.
3. Los agentes leen los datos, los analizan y emiten recomendaciones. Los cambios productivos requieren aprobación humana.
4. Los indicadores deben mostrar definición, granularidad, filtros, unidad y limitaciones.
5. No presentar datos sintéticos como resultados reales.

## Política de publicación

Este repositorio es público. Solo deben publicarse documentación técnica depurada, código sin secretos y datasets sintéticos preparados para demostración. No publicar libros maestros internos, costos unitarios, detalle CPPM, valor total de inventario, datos personales, información de proveedores/clientes, credenciales, tokens, claves API, conexiones ni evidencias que los expongan. La documentación pública debe limitarse a resultados agregados no sensibles y a datos sintéticos depurados.

Los tres libros y el proyecto de Power BI enlazados arriba cuentan con autorización específica para publicar sus datos sintéticos. Para otros archivos, la capa pública de datos debe excluir costos unitarios, CPPM y valor total de inventario. Los archivos de trabajo completos se conservan fuera del repositorio público. Antes de cada publicación se debe revisar el contenido y el historial Git; borrar un archivo en un commit posterior no elimina su exposición histórica.

## Licencia y uso

No se concede una licencia de reutilización específica mediante este README. Los terceros deben respetar los derechos aplicables hasta que se incorpore una licencia expresa.
