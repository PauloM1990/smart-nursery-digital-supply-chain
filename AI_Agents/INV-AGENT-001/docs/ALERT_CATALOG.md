# Catálogo de alertas — INV-AGENT-001

**Estado:** propuesta técnica inicial; catálogo declarativo, no conectado al motor de reconstrucción.  
**Alcance:** alertas de validación y control para ejecuciones de solo lectura.

## Principios
1. **Severidad y bloqueo son dimensiones distintas.** `severity` comunica impacto; `blocking` indica si una regla impide continuar una ejecución concreta.
2. **No inferir hechos físicos.** Una alerta que requiere confirmación queda pendiente de revisión humana.
3. **Evidencia.** Registrar identificadores de fuente/movimiento, campo afectado y valores observados cuando estén disponibles. No incluir costos ni datos personales en logs públicos.
4. **Trazabilidad.** Asociar la alerta con `execution_id`, `detected_at` y `source_reference` cuando existan.
5. **Ciclo de vida.** `OPEN`, `ACKNOWLEDGED`, `RESOLVED`, `DISMISSED`. Resolver o descartar requiere responsable y justificación en una futura capa de auditoría.

## Severidad
| Nivel | Uso |
|---|---|
| INFO | Información sin acción inmediata |
| WARNING | Requiere atención, pero no necesariamente detiene la ejecución |
| ERROR | Incumplimiento de validación; el bloqueo se define por regla |
| CRITICAL | Riesgo alto y revisión prioritaria; no implica bloqueo automático |

## Categorías
- `SOURCE_VALIDATION`: disponibilidad, integridad y versión de fuentes.
- `MASTER_DATA`: referencias a maestros aprobados.
- `MOVEMENT_VALIDATION`: estructura, naturaleza, cantidad y trazabilidad.
- `INVENTORY_CONTROL`: condiciones y excepciones de inventario.
- `EXECUTION`: parámetros, corte temporal y ejecución.

## Catálogo inicial
| Rule ID | Categoría | Severidad | Bloquea | Revisión humana | Descripción |
|---|---|---:|---:|---:|---|
| SRC-001 | SOURCE_VALIDATION | ERROR | Sí | Sí | Fuente aprobada ausente o ilegible |
| MD-001 | MASTER_DATA | ERROR | Sí | Sí | Referencia maestra inexistente |
| MOV-001 | MOVEMENT_VALIDATION | ERROR | Sí | Sí | Movimiento inválido o incompleto |
| INV-001 | INVENTORY_CONTROL | WARNING | No | Sí | Condición de inventario que requiere revisión |
| EXEC-001 | EXECUTION | WARNING | No | Sí | Convención temporal o parámetro operativo pendiente |

Los identificadores y reglas son una propuesta inicial. Su activación operacional y cambios de severidad/bloqueo requieren revisión y aprobación del responsable del proceso.

## Contrato `InventoryAlert`
Incluye `alert_id`, `rule_id`, `severity`, `category`, `description`, `evidence`, `recommendation`, `status`, `blocking`, `requires_human_review`, `execution_id`, `detected_at`, `source_reference` y referencias opcionales a SKU/lote.

## Fuera de alcance
- No se generan alertas automáticamente desde `reconstruction.py`.
- No se altera la lógica MOV-011 ni se ejecuta conciliación.
- No hay persistencia, notificación, asignación ni cierre automático.
- No se repiten pruebas cerradas de INV-002.
