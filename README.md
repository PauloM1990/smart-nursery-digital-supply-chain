# Supply Chain Control+ | Compras, inventario, ventas y despachos

Supply Chain Control+ es un proyecto de arquitectura de datos y transformación de la cadena de suministro para el caso demostrativo del Vivero Rincón Verde. Integra el modelado de datos de compras, inventario, ventas y despachos en un tablero de Power BI con seis vistas y datos sintéticos.

El caso OC-009 muestra cómo usar el stock disponible, las reservas y las fechas de las órdenes de compra para decidir si se puede comprometer una entrega.

**[Explorar el tablero de seis páginas (ZIP)](Power_BI/Control_Tower_Power_BI.zip)** · **[Probar la decisión OC-009](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/Portfolio/README.md#probar-la-regla-pública)**

## Archivos del caso demostrativo

| Qué quieres revisar | Acceso directo |
|---|---|
| Tableros de Power BI | [Control Tower de seis páginas (ZIP)](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Power_BI/Control_Tower_Power_BI.zip) · [Inventario de apertura (ZIP)](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Power_BI/Inventario_de_Apertura.zip) · [Vista previa de apertura](Power_BI/Inventario_Apertura.png) · [Guía](Power_BI/README.md) |
| Libros de Excel | [Modelo de datos · 17 hojas](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Excel/Modelo_de_Datos_Aprobado_v1.5.xlsx) · [Reconstrucción de inventario · 34 hojas](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Excel/Supply_Chain_Control_Plus_INV-002_Reconstruccion_Inventario_v1.7.xlsx) · [Saldo de apertura · 19 hojas](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Excel/Supply_Chain_Control_Plus_INV-003_Saldo_de_Apertura_v2.2_ACTUALIZADO.xlsx) |
| Arquitectura | [Diagrama de relaciones](Data_Model/02_Entity_Relationship_Diagram.md) · [Modelo y reglas de negocio](Data_Model/01_Data_Architecture_Business_Logic.md) · [Especificación de inventario y valorización](https://raw.githubusercontent.com/PauloM1990/smart-nursery-digital-supply-chain/deliverables/synthetic-workbooks/Documentation/DM-INV-001_v1.2.docx) |
| Decisión OC-009 en Python | [Ejemplo e instrucciones](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/Portfolio/README.md) · [Código de la demo](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/AI_Agents/demo_publica.py) · [Prueba automática](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/AI_Agents/test_oc009.py) |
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

**Python · OC-009.** Ante un pedido de 120 L y una disponibilidad de 115,52 L, el evaluador calcula un faltante de 4,48 L. Recomienda priorizar el recuento y revisar una entrega parcial o alternativa antes de comprometer el despacho. Inventario aporta el saldo, Distribución revisa los compromisos y Compras evalúa la orden vencida. La decisión final corresponde al supervisor. [Ver los cuatro escenarios](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/AI_Agents/OC-009-decision-conjunta.md) · [Abrir la prueba pública](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/AI_Agents/test_oc009.py).

## Arquitectura y estado al 6 de diciembre de 2026

| Componente | Qué se construyó | Evidencia disponible |
|---|---|---|
| Excel y Power Query | Modelo relacional, reconstrucción de movimientos y conciliación de apertura | Tres libros públicos, con 17, 34 y 19 hojas |
| Power BI | Tablero operativo de seis páginas e informe complementario de apertura | Ambos proyectos descargables. Solo el de apertura requiere configurar rutas de Excel para actualizar en otro equipo |
| Python y SQLite | Reglas de Compras, Inventario y Distribución con revisión humana | Evaluador OC-009 y prueba públicos. Los especialistas completos y la memoria de revisión se probaron localmente |
| Valorización y n8n | Piloto local de valorización con recálculo aprobado, dos flujos manuales y prueba de recuperación | [Adenda de continuidad v2.2](Documentation/Continuidad_v2.2.docx) |

### Inventario de apertura

El informe complementario de apertura reconstruye 120 movimientos de 100 SKU y concilia 118 posiciones. [Descargar inventario de apertura (una página)](Power_BI/Inventario_de_Apertura.zip).

[![Inventario de apertura con 118 posiciones, 100 SKU y 100 lotes](Power_BI/Inventario_Apertura.png)](Power_BI/Inventario_Apertura.png)

[Ver el diagrama del modelo de datos](Data_Model/02_Entity_Relationship_Diagram.md)

La adenda v2.2 del 4 de diciembre documenta el cierre de PBI-004 y la conciliación de KPI con INV-003 v2.2. La misma adenda documenta un piloto local de valorización y dos flujos manuales de n8n. Para actualizar las consultas del informe de apertura en otro equipo hay que configurar los archivos de origen. La tabla del 2 de diciembre conserva la línea base anterior.

## Objetivo

Construir una solución técnica reproducible que demuestre cómo una arquitectura de datos y reglas operacionales bien definidas se convierten en procesos de inventario trazables, analítica y decisiones asistidas.

## Pilares del proyecto

1. **Data Architecture & Business Logic:** entidades, claves, relaciones, granularidad, catálogos, diccionario de datos y reglas de negocio.
2. **Excel Data Model:** materialización inicial del modelo relacional y sus controles en tablas estructuradas.
3. **Inventory & Valuation:** reconstrucción de movimientos, trazabilidad, saldo de apertura y evolución hacia valorización CPPM.
4. **Power BI Control Tower:** modelo semántico, medidas DAX, KPI y visualización operacional.
5. **Automation & AI Agents:** automatización y agentes especializados con permisos y supervisión humana.
6. **Engineering & Governance:** GitHub, versionamiento, pruebas, documentación y decisiones.

<details>
<summary>Línea base histórica del 2 de diciembre de 2026</summary>


| Componente | Estado | Alcance confirmado |
|---|---|---|
| Modelo de Datos v1.5 | Aprobado | 17 hojas, 100 SKU iniciales, diccionario, 15 relaciones y 23 reglas |
| DM-INV-001 v1.2 | Especificación vigente | Diseño de inventario y valorización |
| INV-002 v1.4 | Implementado y probado según registro del libro | Cuatro consultas Power Query; pruebas TC-INV-001 a TC-INV-017 registradas como cerradas. La hoja LEEME del libro conserva una referencia v1.3, discrepancia documental pendiente de corregir en el artefacto fuente |
| INV-003 v2.0 | Completado para apertura simulada | 118 posiciones consolidadas al corte 17-11-2026 23:59:59; conciliaciones de apertura OK |
| PBI-001 a PBI-003 | Completados | Modelo/relaciones y seis medidas DAX validadas |
| PBI-004 | En curso | Página INVENTORY OVERVIEW funcional en filtros e interacciones; conciliación KPI y revisión visual final pendientes |
| Motor CPPM cronológico | No implementado | Hay cinco escenarios técnicos aislados, no un motor operativo completo |
| Agentes IA | Arquitectura definida | Agentes aún no desplegados |
| n8n | Pendiente | Se incorporará tras definir contratos de ejecución de agentes |

</details>

## Data Architecture & Business Logic

El modelo de datos es uno de los activos centrales del proyecto. La línea base aprobada v1.5 define el catálogo comercial a nivel de SKU/presentación, la separación entre productos y atributos botánicos, categorías jerárquicas, unidades de medida, lotes, movimientos, estados, ubicaciones, incidencias y responsables.

El trabajo incluye claves, relaciones, granularidad, diccionario de datos, reglas de negocio, casos de prueba y revisión del modelo. Excel fue la primera materialización estructurada de esa arquitectura, no una simple planilla plana.

**Documento técnico:** [Data Architecture & Business Logic](Data_Model/01_Data_Architecture_Business_Logic.md).

## Alcance de inventario y valorización

INV-003 consolida 100 SKU, 100 lotes técnicos, 120 movimientos fuente y 118 posiciones de apertura. Las cantidades y valorizaciones corresponden exclusivamente a un escenario sintético de demostración; los importes de los tres libros publicados corresponden al caso sintético.

La apertura es una fotografía al corte indicado. No debe confundirse con reconstrucción cronológica de períodos posteriores ni con el motor CPPM completo. La política de recuperabilidad del IVA y la incorporación de costos indirectos permanecen pendientes.

## Estructura del repositorio

- `00_Master_Plan.md`: dirección, estado y próximos hitos.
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

Las carpetas que contienen únicamente un README de orientación no acreditan que el componente esté implementado.

## Principios de control

1. Distinguir diseñado, implementado, probado, validado, aprobado y desplegado.
2. Preservar líneas base aprobadas; desarrollar en ramas y revisar mediante pull request.
3. Los agentes iniciales serán de lectura, análisis y recomendación. Los cambios productivos requieren aprobación humana.
4. Los indicadores deben mostrar definición, granularidad, filtros, unidad y limitaciones.
5. No presentar datos sintéticos como resultados reales.

## Política de publicación

Este repositorio es público. Solo deben publicarse documentación técnica depurada, código sin secretos y datasets sintéticos preparados para demostración. No publicar libros maestros internos, costos unitarios, detalle CPPM, valor total de inventario, datos personales, información de proveedores/clientes, credenciales, tokens, claves API, conexiones ni evidencias que los expongan. La documentación pública debe limitarse a resultados agregados no sensibles y a datos sintéticos depurados.

Los tres libros y el proyecto de Power BI enlazados arriba cuentan con autorización específica para publicar sus datos sintéticos. Para otros archivos, la capa pública de datos debe excluir costos unitarios, CPPM y valor total de inventario. Los archivos de trabajo completos se conservan fuera del repositorio público. Antes de cada publicación se debe revisar el contenido y el historial Git; borrar un archivo en un commit posterior no elimina su exposición histórica.

## Hitos previstos en la línea base del 2 de diciembre

1. Cerrar GITHUB-001: completar revisión documental, validación técnica del PR y aprobación humana de la publicación.
2. Definir contenido definitivo de INVENTORY OVERVIEW y después completar conciliación KPI/revisión visual de PBI-004.
3. Preparar el framework multiagente y un Orchestrator mínimo + Inventory Agent ejecutable.
4. Desarrollar el motor CPPM cronológico y automatizar pruebas VAL, sin bloquear el MVP de Control Tower.
5. Incorporar n8n cuando estén definidos los contratos de ejecución de agentes.

## Licencia y uso

No se concede una licencia de reutilización específica mediante este README. Los terceros deben respetar los derechos aplicables hasta que se incorpore una licencia expresa.
