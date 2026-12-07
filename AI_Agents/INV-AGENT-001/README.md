# INV-AGENT-001 — Inventory Agent

**Estado:** motor determinista de saldo de apertura implementado en modo solo lectura. **Versión:** 0.4.0. **Alcance:** apertura MOV-011.

## Capacidades
- Contrato Pydantic estricto y adaptadores Excel de solo lectura.
- Validación de claves maestras y trazabilidad básica de apertura.
- Reconstrucción física por SKU + lote + estado + ubicación + unidad.
- Cálculo separado de stock disponible conforme a RN-016.
- Ejecución CLI opcional sobre los libros aprobados, sin modificarlos.
- Reporte estructurado con métricas, hashes, alertas y posiciones.
- Historial local append-only opcional con huella SHA-256, verificación de integridad y consulta de reportes heredados.
- Pruebas unitarias y pruebas integrales sintéticas, además de CI.

## Ejecución local
Desde `AI_Agents/INV-AGENT-001`:

```bash
python -m pip install -e '.[dev]'
pytest -q
python -m agents.orchestrator --input examples/opening_balance_request.json
```

Para ejecutar la reconstrucción y guardar el reporte:

```bash
python -m agents.orchestrator --input examples/opening_balance_request.json \
  --model /ruta/Modelo_de_Datos_Aprobado_v1.5.xlsx \
  --opening /ruta/INV-003_v2.2.xlsx --history-dir ./execution_history
```

Consultar y verificar historial:

```bash
python -m agents.orchestrator --history-dir ./execution_history --history-list
python -m agents.orchestrator --history-dir ./execution_history --history-get SYN-RUN-001
python -m agents.orchestrator --history-dir ./execution_history --history-check
```

Sin `--model` y `--opening`, el comando valida únicamente el contrato. Los dos argumentos deben suministrarse juntos. Sin `--history-dir`, los reportes no se persisten.

## Límites
- No escribe en Excel, ERP, POS, bases de datos ni APIs.
- No modifica fuentes oficiales ni publica datos de inventario, costos o hashes privados.
- El historial rechaza IDs duplicados y detecta alteraciones mediante SHA-256; la verificación no repara archivos.
- Los reportes históricos sin checksum siguen siendo legibles y se identifican como heredados no verificados.
- Solo procesa MOV-011; aún no procesa movimientos cronológicos posteriores.
- No calcula valorización, IVA ni CPPM.
- No suma la hoja consolidada ni incorpora movimientos de prueba INV-002.
- La suite contrasta las 118 posiciones contra la referencia consolidada de INV-003 v2.2. La conciliación contra INV-004 requiere ese artefacto.
- La prueba integral del historial crea fixtures sintéticos aislados.

Ver `docs/HISTORY_BACKUP_TECHNICAL_DESIGN.md`, `docs/RECONSTRUCTION_ENGINE.md`, `docs/ALERT_CATALOG.md`, `docs/EXECUTION_REPORT.md`, `docs/EXECUTION_HISTORY.md` y `docs/HISTORY_BACKUP_RECOVERY.md`.
