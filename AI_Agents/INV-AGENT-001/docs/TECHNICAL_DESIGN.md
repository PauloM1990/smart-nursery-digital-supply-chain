# INV-AGENT-001 — Technical Design

## Delivery status
Read-only opening-balance execution is implemented for the approved INV-003 v2.2 MOV-011 source, using the approved Modelo de Datos v1.5 master data. The request contract, Excel adapters, deterministic reconstruction engine, CLI entry point and automated tests are present. Independent comparison with the consolidated reference remains a separate pending activity and is not part of execution acceptance yet.

## Architecture
- **Orchestrator:** validates the request and selects the opening-balance execution path. It does not authorize writes.
- **Inventory Agent:** validates the request, loads contracted source sheets and invokes deterministic reconstruction.
- **Excel adapter:** reads only contracted sheets in read-only mode, verifies required headers and checks that source files did not change during the read.
- **Reconstruction engine:** accepts MOV-011 only and groups physical quantities by SKU, lot, inventory status, location and unit of measure.
- **CLI:** supports contract-only validation or execution when both approved workbook paths are supplied.

## Boundaries and approved operating rules
- Initial execution is strictly read-only. No source workbook, ERP, POS, database or external API is modified.
- The agent prepares analysis; the user remains responsible for confirming physical facts and approving operational actions.
- Physical inventory and valuation are separate. Valuation, IVA and CPPM are out of scope.
- A purchase order is not proof of receipt; actual receipt requires human confirmation.
- Transfers are represented by related outbound/inbound movements.
- Reclassification as shrinkage does not itself mean physical disposal.
- INV-002 closed test movements are not loaded as opening transactions.
- `Mov_Apertura_Consolidados` is not used as a transaction input to reconstruction.

## Inventory grain
SKU + lot + inventory status + physical location + unit of measure. Availability is calculated separately and requires both `EsVendible` and `HabilitaStockDisponible` to be affirmative.

## Time handling
Source `FechaHora` values are read from Excel as naive datetimes, while the request cut-off requires an explicit timezone/offset. The current implementation compares the source wall-clock value with the cut-off wall-clock value after removing the offset. The inventory-local timezone convention must be explicitly confirmed before using this engine for operational, cross-timezone data.

## Pending work
1. Independently reconcile reconstructed positions against the INV-003 consolidated reference after the next data review.
2. Define and test the inventory-local timezone convention.
3. Add chronological processing for receipts, dispatches, transfers, reclassifications, shrinkage disposal and returns.
4. Add traceability alerts and persistent execution evidence.
5. Build the clearly labeled synthetic purchase-to-receipt demonstration.
6. Keep valuation/CPPM in a separate future module.

## Public repository restrictions
Do not publish internal workbooks, costs, detailed inventory values, personal data, supplier/customer data, credentials, private hashes or connection details. Use only non-sensitive source version labels and synthetic test fixtures.
