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
Desde la raíz del repositorio:

```bash
python -m pip install -e AI_Agents/INV-AGENT-001[dev]
pytest AI_Agents/INV-AGENT-001/tests
python AI_Agents/INV-AGENT-001/agents/orchestrator.py --input AI_Agents/INV-AGENT-001/examples/opening_balance_request.json
```

Esta versión solo valida el contrato; aún no lee libros ni reconstruye saldos.
