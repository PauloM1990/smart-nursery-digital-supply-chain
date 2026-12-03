# INV-AGENT-001 — Inventory Agent

**Estado:** framework inicial con contratos y adaptadores Excel de solo lectura. **Versión:** 0.2.0. **Modo:** solo lectura.

## Alcance
- Contrato de solicitud Pydantic estricto.
- Modelos iniciales de alertas y posiciones.
- Orchestrator mínimo.
- Adaptadores Excel con contratos explícitos de hojas/encabezados.
- Pruebas de contratos y adaptadores.

## Límites
- No escribe en Excel, ERP, POS, bases de datos ni APIs.
- No modifica fuentes oficiales ni incluye datos internos, costos o hashes privados.
- No calcula saldos, disponibilidad, valorización ni CPPM.
- INV-003 es la fuente diferenciada de movimientos de apertura; no se agregan movimientos de prueba de INV-002.
- Los datos de apertura del proyecto son sintéticos.

## Ejecución local
```bash
cd AI_Agents/INV-AGENT-001
python -m pip install -e '.[dev]'
pytest -q
python -m agents.orchestrator --input examples/opening_balance_request.json
```

Los adaptadores reciben rutas de archivos en tiempo de ejecución. Nunca se versionan libros fuente ni datos de inventario.
