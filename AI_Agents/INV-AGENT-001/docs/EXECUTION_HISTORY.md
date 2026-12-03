# Execution History — INV-AGENT-001

**Estado:** persistencia local append-only opcional de reportes de ejecución en modo solo lectura.

## Diseño
- Cada reporte se guarda como un archivo JSON independiente, nombrado por `execution_id`.
- El almacenamiento se activa explícitamente con `--history-dir`; sin ese argumento, la ejecución no persiste reportes.
- La creación usa modo exclusivo. Si el identificador ya existe, se rechaza la operación y el archivo anterior permanece intacto.
- Los reportes se validan nuevamente contra el contrato `ExecutionReport` al leerlos.
- La consulta permite listar reportes o recuperar uno por `execution_id`.
- Los JSON corruptos o inválidos hacen fallar la consulta; no se ignoran silenciosamente.

## Uso
Desde `AI_Agents/INV-AGENT-001`:

```bash
RUN_ID="RUN-$(python -c 'import uuid; print(uuid.uuid4().hex)')"
python -m agents.orchestrator --input examples/opening_balance_request.json \
  --execution-id "$RUN_ID" \
  --model /ruta/Modelo_de_Datos_Aprobado_v1.5.xlsx \
  --opening /ruta/INV-003_v2.2.xlsx --history-dir ./execution_history

python -m agents.orchestrator --history-dir ./execution_history --history-list
python -m agents.orchestrator --history-dir ./execution_history --history-get "$RUN_ID"
```

`--execution-id` asigna un ID único sin editar el JSON de entrada. Si no se indica, se conserva el ID del archivo. Cada ejecución persistida debe usar un ID nuevo; un duplicado se rechaza sin sobrescribir el reporte anterior.

## Reglas de integridad
- Un `execution_id` solo puede crearse una vez por directorio.
- El identificador admite caracteres alfanuméricos, punto, guion y guion bajo, con máximo 128 caracteres.
- Los reportes conservan métricas, posiciones, alertas, fechas, versiones y hashes declarados.
- Las rutas locales de los archivos fuente no forman parte del reporte ni del historial.

## Límites y seguridad
- Persistencia local opcional; no se conecta a bases de datos ni servicios externos.
- No escribe ni modifica libros Excel, ERP, POS ni fuentes maestras.
- No implementa borrado, actualización, retención automática, cifrado ni bloqueo multiusuario.
- El directorio requiere permisos adecuados y respaldo según política del proyecto.
- El historial no convierte una ejecución en validación funcional aprobada ni en conciliación de inventario.
- El alcance sigue limitado a apertura MOV-011, solo lectura, sin valorización/IVA/CPPM.
