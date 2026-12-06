# Automatización del seguimiento de despachos

- [WEB-005 · flujo manual de n8n, acuse de atención y cierre con evidencia](WEB-005-ciclo-de-despacho.md)
- [Piloto de valorización y recuperación · adenda v2.2](../Documentation/Continuidad_v2.2.docx)

## Piloto local de apertura y valorización

| Hito | Alcance verificado |
|---|---|
| N8N-001 | Validación de la apertura, ejecución de valorización y resumen de costos pendientes. Reutilización del resultado al repetir el identificador con las mismas entradas. |
| N8N-002 y N8N-003 | Decisión de revisión vinculada a la huella del resultado. El recálculo crea una versión con trazabilidad hacia el original y la aprobación. |
| N8N-004 y N8N-005 | Los dos flujos se ejecutaron en una base compartida. El recálculo queda bloqueado hasta registrar la aprobación. El reintento conserva una sola revisión. |
| N8N-006 | Respaldo y restauración local del historial sintético y verificación de los flujos exportados. La base restaurada conservó los vínculos y permitió reutilizar la revisión existente. |
El piloto usa cálculo determinista y SQLite local. La revisión humana se simuló para la prueba. El despliegue operativo queda sujeto a validar identidad del revisor, permisos, política de valorización y criterios de aceptación.

El código del piloto, las exportaciones de flujos y los respaldos se conservan como artefactos locales. Esta carpeta registra su estado y alcance.
