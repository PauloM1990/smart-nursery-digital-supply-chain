# INV-AGENT-001 — Inventory Agent

**Estado:** motor determinista de saldo de apertura y conciliación independiente implementados en modo solo lectura. **Versión:** 0.4.0. **Alcance:** apertura MOV-011.

## Capacidades
- Contrato Pydantic estricto y adaptadores Excel de solo lectura.
- Validación de claves maestras y trazabilidad básica de apertura.
- Reconstrucción física por SKU + lote + estado + ubicación.
- Cálculo separado de stock disponible conforme a RN-016.
- Conciliación independiente contra una referencia consolidada, sin usarla como fuente de movimientos.
- Pruebas unitarias y CI.

## Límites
- No escribe en Excel, ERP, POS, bases de datos ni APIs.
- No modifica fuentes oficiales ni publica datos de inventario, costos o hashes privados.
- Solo procesa MOV-011; aún no procesa movimientos cronológicos posteriores.
- No calcula valorización, IVA ni CPPM.
- La hoja consolidada se usa exclusivamente como control posterior a la reconstrucción.
- No incorpora movimientos de prueba INV-002.
- Los datos de apertura son sintéticos.

## Ejecución local
\`\`\`bash
cd AI_Agents/INV-AGENT-001
python -m pip install -e '.[dev]'
pytest -q
python -m agents.orchestrator --input examples/opening_balance_request.json
\`\`\`

Ver `docs/RECONSTRUCTION_ENGINE.md` y `docs/RECONCILIATION.md`.
