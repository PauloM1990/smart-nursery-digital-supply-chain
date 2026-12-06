# 02 — Registro de Decisiones

**Proyecto:** Supply Chain Control+  
**Caso demostrativo:** Smart Nursery Digital Supply Chain  
**Versión:** 1.3  
**Estado:** Vigente

Este documento registra decisiones relevantes, sus motivos e impacto. Las decisiones originales DEC-001 a DEC-007 se conservan.

## Registro inicial

### DEC-001 — Excel como primera materialización estructurada
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Utilizar Excel como primera materialización estructurada del modelo y de los datos simulados del caso demostrativo.
- **Justificación:** Permite construir y validar el modelo inicial sin infraestructura adicional.
- **Impacto:** El modelo y las primeras tablas se diseñan para Excel. Esto no convierte al libro en la fuente transaccional definitiva; los movimientos son la base para reconstruir los saldos.
- **Revisión futura:** Evaluar Airtable o SQL si aparece una necesidad técnica concreta.

### DEC-002 — Automatización como objetivo funcional principal
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Priorizar automatización mediante reglas, flujos y agentes IA.
- **Justificación:** La Control Tower entrega visibilidad y control; la automatización constituye el foco funcional.
- **Impacto:** Los casos n8n/agentes se priorizan por valor operacional.

### DEC-003 — Uso de datos ficticios
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Utilizar datos simulados, coherentes y trazables.
- **Justificación:** Permite un prototipo demostrable sin información privada de empresas reales.
- **Impacto:** Datasets, indicadores y recomendaciones deben identificarse como simulados.

### DEC-004 — Supervisión humana de agentes IA
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Los agentes iniciales serán de lectura y recomendación.
- **Justificación:** Mantener control sobre decisiones operacionales.
- **Impacto:** No autorizar compras ni modificar inventario sin aprobación humana.

### DEC-005 — Desarrollo incremental y verificable
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Construir mediante entregables pequeños, pruebas y evidencias.
- **Justificación:** Evitar avanzar sobre componentes no validados.
- **Impacto:** Cada etapa tendrá criterios de finalización verificables.

### DEC-006 — GitHub como repositorio oficial
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Utilizar un repositorio GitHub independiente para el proyecto.
- **Justificación:** Mantener documentación, versiones, código, evidencias y entregables.
- **Impacto:** GitHub será la memoria técnica oficial.

### DEC-007 — Separación de proyectos
- **Fecha:** 13-11-2026
- **Estado:** Aprobada
- **Decisión:** Mantener el proyecto técnico Supply Chain Control+ y su caso demostrativo Smart Nursery independientes de Personal Operating System.
- **Justificación:** Evitar mezclar información y recursos de proyectos diferentes.
- **Impacto:** La coordinación personal permanece separada del desarrollo técnico.

### DEC-008 — Repositorio público con política de publicación restringida
- **Fecha:** 01-12-2026
- **Estado:** Aprobada como criterio de trabajo; aplicación en revisión
- **Decisión:** Mantener público el repositorio de código/documentación depurada, pero excluir archivos maestros internos y datos económicos detallados.
- **Justificación:** Permitir colaboración y reproducibilidad sin exponer información sensible o resultados económicos detallados del escenario.
- **Alternativas consideradas:** Mantener todo privado; publicar una capa técnica depurada y sintética. Se adopta la segunda.
- **Impacto:** Publicar solo documentación técnica depurada, código sin secretos y datasets sintéticos preparados. La capa pública de datos excluye costos unitarios, CPPM y valor total de inventario. Revisar también historial Git, no solo el estado actual de los archivos.
- **Relación:** DEC-003 y DEC-006.

### DEC-009 — Identidad y posicionamiento del proyecto
- **Fecha:** 01-12-2026
- **Estado:** Aprobada
- **Decisión:** Adoptar **Supply Chain Control+** como nombre principal y **Smart Nursery Digital Supply Chain** como caso demostrativo.
- **Justificación:** El nombre principal representa una iniciativa de arquitectura y transformación de Supply Chain reutilizable; Smart Nursery identifica el contexto concreto donde se diseña y valida la solución.
- **Impacto:** Actualizar README, Master Plan y documentación técnica para presentar Data Architecture & Business Logic, Excel Data Model, Inventory & Valuation, Power BI Control Tower, Automation & AI Agents y Engineering & Governance como pilares explícitos.
- **Relación:** DEC-001, DEC-003, DEC-006 y DEC-008.

### DEC-010 — Idempotencia preventiva diferida
- **Fecha:** 04-12-2026
- **Estado:** Aprobada por el responsable del proyecto.
- **Decisión:** Para el MVP aceptar detección y exclusión analítica de duplicados; implementar prevención en la futura ingesta.
- **Justificación e impacto:** Escenario sintético controlado; no elimina el requisito productivo. Alternativa diferida: prevención transaccional inmediata. Relación: DEC-005.

### DEC-011 — Bloqueo transaccional diferido
- **Fecha:** 04-12-2026
- **Estado:** Aprobada por el responsable del proyecto.
- **Decisión:** Aceptar validación analítica en MVP; implementar bloqueo en futura captura operacional.
- **Justificación e impacto:** Separar demostración y operación productiva. Alternativa diferida: bloqueo inmediato. Relación: DEC-004 y DEC-005.

## Formato para nuevas decisiones

Cada nueva decisión registra ID consecutivo, fecha, estado, decisión, justificación, alternativas, impacto y referencias a decisiones anteriores.
