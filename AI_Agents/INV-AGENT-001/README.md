# INV-AGENT-001 — Inventory Agent

**Estado:** framework inicial (contratos + esqueleto), no motor operativo. **Versión:** 0.1.0. **Modo:** solo lectura.

## Alcance
- Contrato de solicitud Pydantic estricto.
- Modelos iniciales de alertas y posiciones.
- Fachada del Inventory Agent y Orchestrator mínimo.
- Pruebas del contrato.

## Límites
- No escribe en Excel, ERP, POS, bases de datos ni APIs.
- No modifica fuentes oficiales ni incluye datos internos, costos o hashes privados.
- No calcula valorización ni CPPM.
- Los datos de apertura son sintéticos.

## Ejecución local
```bash
cd AI_Agents/INV-AGENT-001
python -m pip install -e '.[dev]'
pytest
python -m agents.orchestrator --input examples/opening_balance_request.json
```

Esta versión solo valida el contrato; aún no lee libros ni reconstruye saldos.
