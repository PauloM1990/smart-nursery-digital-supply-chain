# Deterministic opening-balance reconstruction

## Scope
Reconstructs a read-only physical inventory snapshot from INV-003 v2.2 `Movimientos_Apertura` only. It does not use `Mov_Apertura_Consolidados`, INV-002 test movements, cost sheets, valuation outputs or CPPM as transaction inputs.

## Approved rules
- RN-013: movements are the transactional source of truth.
- RN-014: quantity is positive and `EfectoStock` derives from `TiposMovimiento.Naturaleza`.
- RN-015: MOV-011 is a one-time documented opening load.
- RN-016: available stock requires `EsVendible = Sí` AND `HabilitaStockDisponible = Sí`.
- RN-023: MOV-011 requires a valid responsible.
- INV-003 LEEME: 120 MOV-011 source movements at the approved opening cut-off.

## Validations
Unique movement ID; required identifiers/reference; datetime and cut-off; MOV-011-only scope and Entrada nature/effect; positive finite quantity; SKU exists; lot exists and belongs to SKU; status, location and responsible exist; movement unit matches product inventory unit.

## Output
Positions grouped by SKU + lot + inventory status + location. Unit of measure is a consistency attribute. Physical quantity is kept separate from availability. Availability equals physical quantity only when both RN-016 flags are affirmative.

## Time interpretation
Source Excel timestamps are naive datetimes; the request cut-off must carry an explicit timezone/offset. The current implementation compares the source wall-clock value with the cut-off wall-clock value after removing the offset. Confirm the inventory-local timezone convention before operational or cross-timezone use.

## Limitations
This is an opening-balance loader, not a chronological processor for receipts, dispatches, transfers, reclassifications, shrinkage disposals or compensating movements. No inference of missing master data; no valuation, IVA or CPPM. Read-only only.
