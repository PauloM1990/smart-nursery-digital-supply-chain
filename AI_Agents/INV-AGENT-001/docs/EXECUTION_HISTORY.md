# Execution History — INV-AGENT-001

**Estado:** persistencia local append-only opcional de reportes de ejecución en modo solo lectura.

## Diseño
- Cada reporte se guarda como un archivo JSON independiente, nombrado por `execution_id`.
- El almacenamiento se activa explícitamente con `--history-dir`; sin ese argumento, la ejecución no persiste reportes.
- La creación usa modo exclusivo. Si el identificador ya existe, se rechaza la operación y el archivo anterior permanece intacto.
- Los reportes se validan nuevamente contra el contrato `ExecutionReport` al leerlos.
- La consulta permite listar reportes o recuperar uno por `execution_id`.
- Los archivos de historial son artefactos de auditoría local; no se editan ni eliminan desde la interfaz del agente.

## Uso
Desde `AI_Agents/INV-AGENT-001`:

```bash
python -m agents.orchestrator --input examples/opening_balance_request.json \
  --model /ruta/Modelo_de_Datos_Aprobado_v1.5.xlsx \
  --opening /ruta/INV-003_v2.2.xlsx --history-dir ./execution_history

python -m agents.orchestrator --history-dir ./execution_history --history-list
python -m agents.orchestrator --history-dir ./execution_history --history-get SYN-RUN-001
```

## Reglas de integridad
- Un `execution_id` solo puede crearse una vez dentro del mismo directorio.
- Un duplicado produce error; no se actualiza ni reemplaza el reporte existente.
- Cada ejecución nueva debe usar un nuevo `execution_id`.
- El identificador admite caracteres alfanuméricos, punto, guion y guion bajo, con máximo 128 caracteres.
- Los reportes conservan contenido completo: métricas, posiciones, alertas, fechas, versiones y hashes declarados.
- Las rutas locales de los archivos fuente no forman parte del reporte ni del historial.

## Límites y seguridad
- Persistencia local opcional; no se conecta a bases de datos ni servicios externos.
- No escribe ni modifica libros Excel, ERP, POS ni fuentes maestras.
- No implementa borrado, actualización, retención automática, cifrado ni bloqueo multiusuario.
- El directorio de historial requiere permisos adecuados y respaldo según la política del proyecto.
- El historial no convierte una ejecución en validación funcional aprobada ni en conciliación de inventario.
- No cambia el alcance del agente: saldo de apertura MOV-011, solo lectura, sin valorización/IVA/CPPM.
