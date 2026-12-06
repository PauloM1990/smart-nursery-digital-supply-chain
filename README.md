# Supply Chain Control+ | Gestión, analítica e inteligencia de Supply Chain

Supply Chain Control+ es un prototipo técnico de apoyo a decisiones de compras, inventario, ventas y distribución, inspirado en la experiencia operacional de Vivero Rincón Verde. Su propósito es conectar datos, procesos y reglas de negocio con indicadores trazables, recomendaciones fundamentadas y revisión humana.

La primera demostración pública de inventario reconstruye **120 movimientos de 100 SKU** y concilia **118 posiciones de apertura**. El desarrollo local amplía el análisis a compras, pedidos, reservas, despachos, ventas y conteos. Los datos e importes publicados son sintéticos o de ejemplo; no representan resultados de una implementación productiva.

## Explorar el proyecto

- **[Descargar el Control Tower de apertura](Power_BI/Control_Tower_Power_BI.zip)** · [Instrucciones de apertura](Power_BI/README.md).
- **[Arquitectura y modelo de datos](Data_Model/01_Data_Architecture_Business_Logic.md)** · [Diagrama de relaciones](Data_Model/02_Entity_Relationship_Diagram.md).
- **[Demostración de decisión supervisada en Python](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/Portfolio/README.md)** · [Escenarios OC-009](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/AI_Agents/OC-009-decision-conjunta.md) · [Prueba unitaria](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/AI_Agents/test_oc009.py).
- **[Prueba de despacho WEB-005](https://github.com/PauloM1990/smart-nursery-digital-supply-chain/blob/avance/control-tower-decision-oc009/Testing/WEB-005-ciclo-de-despacho.md)**: evidencia local del flujo de atención y cierre.

Los enlaces a OC-009 y WEB-005 apuntan a la rama pública de avances `avance/control-tower-decision-oc009` (PR #3); los libros y el tablero de apertura están en la rama de entregables (PR #4). No se presenta la demostración de apertura como el tablero completo de seis vistas.

## Avances documentados al 6 de diciembre de 2026

| Componente | Alcance |
|---|---|
| Modelo de datos, Excel y Power Query | Libros sintéticos publicados; reconstrucción, trazabilidad y controles de apertura. |
| Power BI | Tablero de apertura descargable; seis vistas operativas documentadas en pruebas locales. La actualización en otro equipo requiere configurar y validar las fuentes. |
| Python e IA | Tres especialidades (Compras, Inventario y Distribución) implementadas mediante reglas deterministas con apoyo de IA; la prueba pública OC-009 permite explorar cuatro escenarios de demanda. No implica agentes autónomos ni conexión a un servicio de IA. |
| n8n y SQLite | Pilotos locales manuales de valorización con revisión aprobada, recuperación de historial y seguimiento de incidencias sin avisos duplicados. No se acredita despliegue productivo. |
| Despacho WEB-005 | Prueba local: una fecha por sí sola no cerró el caso; la guía, salida física y liberación de reserva permitieron confirmar el despacho. El indicador pasó de cuatro a tres pendientes entre dos cortes. |

## Inventario de apertura

[![Tablero de inventario de apertura con 118 posiciones, 100 SKU y 100 lotes con stock](Power_BI/Inventario_Apertura.png)](Power_BI/Inventario_Apertura.png)

**[Descargar el tablero de Power BI](Power_BI/Control_Tower_Power_BI.zip)** · [Cómo abrirlo](Power_BI/README.md) · [Ver el diagrama del modelo de datos](Data_Model/02_Entity_Relationship_Diagram.md)

## Archivos del caso demostrativo

Los tres libros contienen datos sintéticos. Los importes ilustran el funcionamiento del modelo. Descarga los archivos desde sus enlaces en GitHub.

- [Descargar Control Tower para Power BI Desktop (ZIP)](Power_BI/Control_Tower_Power_BI.zip) · [Instrucciones de apertura](Power_BI/README.md)
- [Modelo de datos aprobado v1.5](Excel/Modelo_de_Datos_Aprobado_v1.5.xlsx)
- [INV-002 · Reconstrucción de inventario v1.7](Excel/Supply_Chain_Control_Plus_INV-002_Reconstruccion_Inventario_v1.7.xlsx)
- [INV-003 · Saldo de apertura v2.2](Excel/Supply_Chain_Control_Plus_INV-003_Saldo_de_Apertura_v2.2_ACTUALIZADO.xlsx)
- [DM-INV-001 · Especificación de inventario y valorización v1.2](Documentation/DM-INV-001_v1.2.docx)
- [Plan Maestro v2.0](Documentation/Plan_Maestro_v2.0.docx)
- [Adenda de continuidad v2.1](Documentation/Continuidad_v2.1.docx)
- [Adenda de continuidad v2.2](Documentation/Continuidad_v2.2.docx)
- [Framework de agentes de IA v0.1](AI_Agents/Framework_v0.1.docx)
- [Registro de transición de identidad v1.0](Documentation/Registro_Transicion_v1.0.docx)

La adenda v2.2 del 4 de diciembre documenta el cierre de PBI-004 y la conciliación de KPI con INV-003 v2.2. La misma adenda documenta un piloto local de valorización y dos flujos manuales de n8n. Para actualizar las consultas del tablero en otro equipo hay que configurar los archivos de origen. La tabla del 2 de diciembre conserva la línea base anterior.

## Objetivo

Construir una solución técnica reproducible que demuestre cómo una arquitectura de datos y reglas operacionales bien definidas se convierten en procesos de inventario trazables, analítica y decisiones asistidas.

## Pilares del proyecto

1. **Data Architecture & Business Logic:** entidades, claves, relaciones, granularidad, catálogos, diccionario de datos y reglas de negocio.
2. **Excel Data Model:** materialización inicial del modelo relacional y sus controles en tablas estructuradas.
3. **Inventory & Valuation:** reconstrucción de movimientos, trazabilidad, saldo de apertura y evolución hacia valorización CPPM.
4. **Power BI Control Tower:** modelo semántico, medidas DAX, KPI y visualización operacional.
5. **Automation & AI Agents:** automatización y agentes especializados con permisos y supervisión humana.
6. **Engineering & Governance:** GitHub, versionamiento, pruebas, documentación y decisiones.

## Línea base histórica — 2 de diciembre de 2026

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

## Data Architecture & Business Logic

El modelo de datos es uno de los activos centrales del proyecto. La línea base aprobada v1.5 define el catálogo comercial a nivel de SKU/presentación, la separación entre productos y atributos botánicos, categorías jerárquicas, unidades de medida, lotes, movimientos, estados, ubicaciones, incidencias y responsables.

El trabajo incluye claves, relaciones, granularidad, diccionario de datos, reglas de negocio, casos de prueba y revisión del modelo. Excel fue la primera materialización estructurada de esa arquitectura, no una simple planilla plana.

**Documento técnico:** [Data Architecture & Business Logic](Data_Model/01_Data_Architecture_Business_Logic.md).

## Alcance de inventario y valorización

INV-003 consolida 100 SKU, 100 lotes técnicos, 120 movimientos fuente y 118 posiciones de apertura. Las cantidades y valorizaciones corresponden exclusivamente a un escenario sintético de demostración; los importes de los tres libros publicados corresponden al caso sintético.

La apertura es una fotografía al corte indicado. No debe confundirse con reconstrucción cronológica de períodos posteriores ni con el motor CPPM completo. La política de recuperabilidad del IVA y la incorporación de costos indirectos permanecen pendientes.

## Arquitectura y herramientas

- Excel: primera materialización estructurada del modelo.
- Power Query: reconstrucción, trazabilidad y controles de inventario.
- Power BI: modelo semántico, DAX y Control Tower.
- Python: generación, validación o análisis cuando aporte valor.
- n8n: pilotos locales de automatización y seguimiento; despliegue productivo pendiente.
- Especialistas Python desarrollados con apoyo de IA: análisis por reglas deterministas, recomendaciones con evidencia y supervisión humana.
- GitHub: documentación, versionamiento, pruebas y cambios revisables.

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
