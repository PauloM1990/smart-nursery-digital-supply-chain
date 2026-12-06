# Supply Chain Control+ | Data Architecture, Intelligence & Automation

**[Ver el proyecto en cinco minutos: problema, demostración y guía de ejecución](Portfolio/README.md)**

Caso de logística y transformación de procesos desarrollado con apoyo de IA. Una prueba pública permite cambiar la demanda de un pedido y observar cómo cambia la recomendación de abastecimiento. Incluye casos de prueba reproducibles y criterios de supervisión humana.

**Caso demostrativo:** Smart Nursery Digital Supply Chain

Supply Chain Control+ es un proyecto de arquitectura y transformación de Supply Chain que integra modelado de datos, lógica de negocio, inventario, valorización, analítica, automatización y agentes de IA. Smart Nursery es el caso demostrativo utilizado para diseñar y probar la solución.

> **Información comercial y alcance de las pruebas.** El flujo de trabajo se basa en decisiones de la operación de Rincón Verde. Para proteger la información comercial, la versión pública utiliza identificadores de SKU y valores de ejemplo para costos, precios, ventas y compras. Las cantidades y transacciones del caso se prepararon para probar las reglas del sistema. Los resultados que se muestran corresponden a pruebas ejecutadas sobre esos datos.

## Objetivo

Construir una solución técnica reproducible que demuestre cómo una arquitectura de datos y reglas operacionales bien definidas se convierten en procesos de inventario trazables, analítica y decisiones asistidas.

## Pilares del proyecto

1. **Data Architecture & Business Logic:** entidades, claves, relaciones, granularidad, catálogos, diccionario de datos y reglas de negocio.
2. **Excel Data Model:** materialización inicial del modelo relacional y sus controles en tablas estructuradas.
3. **Inventory & Valuation:** reconstrucción de movimientos, trazabilidad, saldo de apertura y evolución hacia valorización CPPM.
4. **Power BI Control Tower:** modelo semántico, medidas DAX, KPI y visualización operacional.
5. **Automation & AI Agents:** automatización y agentes especializados con permisos y supervisión humana.
6. **Engineering & Governance:** GitHub, versionamiento, pruebas, documentación y decisiones.

## Avance verificado el 5 de diciembre de 2026

El Control Tower local incorpora seis vistas operativas. El flujo manual de n8n pasó una prueba de cuatro lecturas para detectar atrasos, evitar avisos duplicados y registrar su resolución. La prueba de decisión OC-009 contrastó cuatro escenarios de demanda web con existencias y una compra atrasada. [Resultados y alcance](AI_Agents/OC-009-decision-conjunta.md).

## Línea base histórica — 2 de diciembre de 2026

| Componente | Estado | Alcance confirmado |
|---|---|---|
| Modelo de Datos v1.5 | Aprobado | 17 hojas, 100 SKU iniciales, diccionario, 15 relaciones y 23 reglas |
| DM-INV-001 v1.2 | Especificación vigente | Diseño de inventario y valorización |
| INV-002 v1.4 | Implementado y probado según registro del libro | Cuatro consultas Power Query; pruebas TC-INV-001 a TC-INV-017 registradas como cerradas. La hoja LEEME del libro conserva una referencia v1.3, discrepancia documental pendiente de corregir en el artefacto fuente |
| INV-003 v2.0 | Completado para la apertura del caso de prueba | 118 posiciones consolidadas al corte 17-11-2026 23:59:59; conciliaciones de apertura OK |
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

INV-003 consolida 100 SKU, 100 lotes técnicos, 120 movimientos fuente y 118 posiciones de apertura. Las cantidades y valorizaciones corresponden exclusivamente a un escenario sintético de demostración; los importes detallados se mantienen fuera de este repositorio público.

La apertura es una fotografía al corte indicado. No debe confundirse con reconstrucción cronológica de períodos posteriores ni con el motor CPPM completo. La política de recuperabilidad del IVA y la incorporación de costos indirectos permanecen pendientes.

## Arquitectura y herramientas

- Excel: primera materialización estructurada del modelo.
- Power Query: reconstrucción, trazabilidad y controles de inventario.
- Power BI: modelo semántico, DAX y Control Tower.
- Python: generación, validación o análisis cuando aporte valor.
- n8n: piloto local de reportes y seguimiento de incidencias.
- Agentes IA: análisis y recomendaciones con evidencia y supervisión humana.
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

La capa pública de datos debe excluir costos unitarios, CPPM y valor total de inventario. Los archivos de trabajo completos se conservan fuera del repositorio público. Antes de cada publicación se debe revisar el contenido y el historial Git; borrar un archivo en un commit posterior no elimina su exposición histórica.

## Hitos previstos en la línea base del 2 de diciembre

1. Cerrar GITHUB-001: completar revisión documental, validación técnica del PR y aprobación humana de la publicación.
2. Definir contenido definitivo de INVENTORY OVERVIEW y después completar conciliación KPI/revisión visual de PBI-004.
3. Preparar el framework multiagente y un Orchestrator mínimo + Inventory Agent ejecutable.
4. Desarrollar el motor CPPM cronológico y automatizar pruebas VAL, sin bloquear el MVP de Control Tower.
5. Incorporar n8n cuando estén definidos los contratos de ejecución de agentes.

## Licencia y uso

No se concede una licencia de reutilización específica mediante este README. Los terceros deben respetar los derechos aplicables hasta que se incorpore una licencia expresa.
