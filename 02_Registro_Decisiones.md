
# 02 — Registro de Decisiones

**Proyecto:** Smart Nursery – Digital Supply Chain  
**Versión:** 1.0  
**Estado:** Vigente

Este documento registra las decisiones relevantes del proyecto, sus motivos y su impacto. Se actualizará cuando se adopte, modifique o descarte una decisión.

## Registro inicial

### DEC-001 — Excel como fuente inicial de datos

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Utilizar Excel como primera fuente de datos operacionales.
- **Justificación:** Permite construir y validar el modelo inicial sin incorporar infraestructura adicional.
- **Impacto:** El modelo de datos y las primeras tablas se diseñarán para Excel.
- **Revisión futura:** Evaluar Airtable o SQL si aparece una necesidad técnica concreta.

### DEC-002 — Automatización como objetivo funcional principal

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Priorizar la automatización de procesos mediante reglas, flujos y agentes IA.
- **Justificación:** La Control Tower entregará visibilidad y control, mientras que la automatización constituirá el foco funcional central.
- **Impacto:** Los casos de uso de n8n y agentes se priorizarán según su valor operacional.

### DEC-003 — Uso de datos ficticios

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Utilizar datos simulados, coherentes y trazables.
- **Justificación:** Permite construir un prototipo demostrable sin utilizar información privada de empresas reales.
- **Impacto:** Los datasets, indicadores y recomendaciones deberán identificarse como simulados.

### DEC-004 — Supervisión humana de agentes IA

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Los agentes iniciales serán de lectura y recomendación.
- **Justificación:** Mantener control sobre las decisiones operacionales y evitar acciones irreversibles no autorizadas.
- **Impacto:** No podrán autorizar compras ni modificar inventario sin aprobación humana.

### DEC-005 — Desarrollo incremental y verificable

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Construir el proyecto mediante entregables pequeños, pruebas y evidencias.
- **Justificación:** Evitar avanzar sobre componentes que todavía no han sido validados.
- **Impacto:** Cada etapa tendrá criterios de finalización verificables.

### DEC-006 — GitHub como repositorio oficial

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Utilizar un repositorio GitHub independiente para Smart Nursery.
- **Justificación:** Mantener documentación, versiones, código, evidencias y entregables en un espacio propio.
- **Impacto:** GitHub será la memoria técnica oficial del proyecto.

### DEC-007 — Separación de proyectos

- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Mantener Smart Nursery independiente de Personal Operating System.
- **Justificación:** Evitar mezclar información, documentación y recursos de proyectos con objetivos diferentes.
- **Impacto:** La coordinación de agenda y seguimiento personal permanecerá separada del desarrollo técnico.

## Formato para nuevas decisiones

Cada nueva decisión deberá registrar:

- ID consecutivo.
- Fecha.
- Estado: propuesta, aprobada, descartada o reemplazada.
- Decisión adoptada.
- Justificación.
- Alternativas consideradas.
- Impacto en arquitectura, procesos o entregables.
- Referencia a decisiones anteriores, cuando corresponda.
