# Independent reconciliation of opening positions

## Purpose
Provide an independent control comparing the reconstructed opening positions with the consolidated reference sheet from INV-003 v2.2.

## Separation of responsibilities
1. The reconstruction engine reads only `Movimientos_Apertura` and approved master sheets.
2. `Mov_Apertura_Consolidados` is supplied only to `reconcile_positions` after reconstruction is complete.
3. The consolidated sheet is never added to movement inputs, never summed into the reconstructed result, and never used to repair or override it.

## Comparison grain
The comparison key is SKU + LoteID + EstadoInventarioID + UbicacionID. Unit of measure is checked as a consistency attribute. Quantities are compared using Decimal arithmetic.

## Reported outcomes
- Missing reference positions: reconstructed keys absent from the reference.
- Unexpected reference positions: reference keys absent from the reconstruction.
- Quantity differences: common keys whose physical quantities differ.
- Unit mismatch or malformed/duplicate reference keys: hard validation errors.

A reconciliation is successful only when both key sets are identical and every position quantity matches exactly.

## Scope boundaries
This control does not validate costs, valuation, IVA or CPPM. It does not process chronological receipts, dispatches, transfers, reclassifications, shrinkage disposals or compensating movements. It does not repeat INV-002 acceptance cases.

## Tests
The tests use isolated synthetic fixtures to cover exact match, missing/unexpected keys, quantity differences, duplicate reference keys, unit mismatch and invalid quantities. Project source workbooks and operational rows are not committed to this repository.
