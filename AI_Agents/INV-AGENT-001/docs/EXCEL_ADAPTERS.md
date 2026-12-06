# Read-only Excel adapters — INV-AGENT-001

## Scope
This increment reads explicitly named sheets from the approved source workbooks. It does not save, edit, normalize back into Excel, or publish workbook contents.

## Source contracts
- Modelo de Datos v1.5: `EstadosInventario`, `Ubicaciones`, `TiposMovimiento`, `Productos`, `Responsables`.
- INV-003 v2.2: `Lotes_Apertura` and `Movimientos_Apertura`.

The adapter deliberately does not import INV-002's test movement rows as additional opening transactions. INV-002 remains a validation/reconstruction reference, not a second opening source.

## Guarantees and limitations
- Opens workbooks with openpyxl `read_only=True` and `data_only=True`.
- Requires the expected sheet and exact required-header prefix.
- Skips fully blank rows and returns records in memory.
- Computes SHA-256 before and after reading; rejects a changed source snapshot.
- Does not yet validate foreign keys, movement signs, stock balances, availability, or valuation.
- Formula cells are read using cached values; formula recalculation is not performed.
- Workbook paths are supplied by the runtime and must not be committed to this public repository.

## Example
```python
from agents.inventory_agent.excel_adapter import read_approved_sources

model, opening = read_approved_sources(
    "/secure/path/Modelo_de_Datos_Aprobado_v1.5.xlsx",
    "/secure/path/INV-003_Saldo_de_Apertura_v2.2.xlsx",
)
print(len(opening.sheets["opening_movements"].rows))
```

This is a source-ingestion layer only. No inventory result or valuation is produced.
