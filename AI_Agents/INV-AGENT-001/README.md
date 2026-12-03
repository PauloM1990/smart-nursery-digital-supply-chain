# INV-AGENT-001 — Inventory Agent

**Estado:** motor determinista de saldo de apertura implementado en modo solo lectura. **Versión:** 0.4.0. **Alcance:** apertura MOV-011.

## Capacidades
- Contrato Pydantic estricto y adaptadores Excel de solo lectura.
- Validación de claves maestras y trazabilidad básica de apertura.
- Reconstrucción física por SKU + lote + estado + ubicación + unidad.
- Cálculo separado de stock disponible conforme a RN-016.
- Ejecución CLI opcional sobre los libros aprobados, sin modificarlos.
- Reporte estructurado con métricas, hashes, alertas y posiciones.
- Historial local append-only opcional: un JSON por ejecución, sin sobrescritura.
- Pruebas unitarias del motor, fachada, reporte, historial, CLI y CI.

## Ejecución local
Desde `AI_Agents/INV-AGENT-001`:

```bash
python -m pip install -e '.[dev]'
pytest -q
python -m agents.orchestrator --input examples/opening_balance_request.json
```

Para ejecutar la reconstrucción y guardar el reporte con un ID único:

```bash
RUN_ID="RUN-$(python -c 'import uuid; print(uuid.uuid4().hex)')"
python -m agents.orchestrator --input examples/opening_balance_request.json \
  --execution-id "$RUN_ID" --model /ruta/Modelo_de_Datos_Aprobado_v1.5.xlsx \
  --opening /ruta/INV-003_v2.2.xlsx --history-dir ./execution_history
```

Consultar historial:

```bash
python -m agents.orchestrator --history-dir ./execution_history --history-list
python -m agents.orchestrator --history-dir ./execution_history --history-get "$RUN_ID"
```

Sin `--model` y `--opening`, el comando valida únicamente el contrato. Los dos argumentos deben suministrarse juntos. Sin `--history-dir`, los reportes no se persisten. Cada reporte persistido debe tener un ID nuevo.

## Límites
- No escribe en Excel, ERP, POS, bases de datos ni APIs.
- No modifica fuentes oficiales ni publica datos de inventario, costos o hashes privados.
- El historial local no actualiza ni elimina reportes; rechaza identificadores duplicados.
- Solo procesa MOV-011; aún no procesa movimientos cronológicos posteriores.
- No calcula valorización, IVA ni CPPM.
- No suma la hoja consolidada ni incorpora movimientos de prueba INV-002.
- La conciliación contra la referencia consolidada de INV-003 queda pendiente de ejecución independiente.
- Los datos de apertura son sintéticos.

Ver `docs/RECONSTRUCTION_ENGINE.md`, `docs/ALERT_CATALOG.md`, `docs/EXECUTION_REPORT.md` y `docs/EXECUTION_HISTORY.md`.
