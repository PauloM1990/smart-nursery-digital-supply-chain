# INV-AGENT-001 — Initial Technical Design

## Delivery status
Initial framework only: request contract, alert and position models, agent facade, minimal orchestrator and contract tests. This is not an operational inventory engine.

## Boundaries
- Python performs deterministic validation and later stock calculations.
- The agent explains findings and recommends; it does not approve physical facts.
- The orchestrator coordinates; it does not authorize writes.
- Initial execution is strictly read-only.
- Physical inventory and valuation are separate. CPPM/valuation are out of scope.
- Purchase orders are not proof of receipt; actual receipt requires human confirmation.
- Transfers are represented by related outbound/inbound movements.
- Reclassification as shrinkage does not itself mean physical disposal.

## Planned inventory grain
SKU + lot + inventory status + physical location. Availability will use the approved EsVendible and HabilitaStockDisponible attributes when source adapters are implemented.

## Public repository restrictions
Do not publish internal workbooks, costs, inventory values, personal data, supplier/customer data, credentials, private hashes or connection details. This initial framework uses source version labels and non-sensitive source keys only.

## Next increments
1. Read-only Excel adapters and normalization.
2. Referential and movement validation.
3. Physical balance reconstruction and availability.
4. Traceability, alerts and execution evidence.
5. New agent-specific tests; do not duplicate closed INV-002 tests.
6. Clearly labeled synthetic purchase-to-receipt demonstration.
