# Execution History — INV-AGENT-001

**Estado:** persistencia local append-only opcional de reportes de ejecución en modo solo lectura.

## Diseño
- Cada reporte se guarda como un archivo JSON independiente, nombrado por `execution_id`.
- El almacenamiento se activa explícitamente con `--history-dir`; sin ese argumento, la ejecución no persiste reportes.
- Cada nuevo archivo usa un sobre versionado que contiene el reporte y su huella SHA-256 calculada sobre una serialización canónica.
- La lectura valida el contrato y verifica la huella; un cambio en el contenido se detecta y se rechaza.
- La creación usa modo exclusivo. Si el identificador ya existe, se rechaza la operación y el archivo anterior permanece intacto.
- `--history-check` inspecciona todas las entradas JSON sin modificarlas y reporta `VERIFIED`, `LEGACY_UNCHECKSUMMED` o `CORRUPT`.
- Los archivos antiguos en formato JSON directo siguen siendo legibles, pero se marcan como heredados y sin verificación criptográfica.
- La consulta permite listar reportes o recuperar uno por `execution_id`.

## Uso
Desde `AI_Agents/INV-AGENT-001`:

```bash
python -m agents.orchestrator --input examples/opening_balance_request.json \
  --model /ruta/Modelo_de_Datos_Aprobado_v1.5.xlsx \
  --opening /ruta/INV-003_v2.2.xlsx --history-dir ./execution_history

python -m agents.orchestrator --history-dir ./execution_history --history-list
python -m agents.orchestrator --history-dir ./execution_history --history-get SYN-RUN-001
python -m agents.orchestrator --history-dir ./execution_history --history-check
```

## Integridad y recuperación
- `VERIFIED`: el formato es reconocido, el reporte cumple el contrato y el SHA-256 coincide.
- `LEGACY_UNCHECKSUMMED`: reporte anterior al sobre versionado; el contrato se valida, pero no hay huella histórica que permita detectar modificaciones previas.
- `CORRUPT`: JSON ilegible, formato no soportado, campos inválidos, discrepancia entre nombre e ID, o huella que no coincide. `--history-check` devuelve código de salida 1 si detecta una entrada corrupta.
- La verificación es de solo lectura: no borra, reescribe, mueve ni intenta reparar archivos.
- Procedimiento recomendado ante corrupción: detener el uso del reporte afectado; conservar una copia exacta del archivo y sus metadatos; revisar el resultado de `--history-check`; recuperar una copia conocida desde el respaldo aprobado bajo control del responsable; volver a ejecutar `--history-check` y documentar la intervención. No regenerar ni sobrescribir el reporte original con el mismo ID.
- La huella SHA-256 detecta alteraciones accidentales o no coordinadas del contenido, pero no es una firma digital: un actor con permisos de escritura puede reemplazar el reporte y recalcular la huella. Para resistencia frente a administradores o manipulación deliberada se requerirá almacenamiento externo/inmutable y gestión de claves, fuera del alcance actual.

## Validación automatizada
Las pruebas cubren persistencia y duplicados, compatibilidad con reportes heredados, alteración de contenido detectada por checksum, reporte corrupto, consulta y verificación CLI sin modificar archivos. La prueba integral `tests/test_execution_history_e2e.py` genera libros Excel sintéticos temporales y verifica dos ejecuciones read-only con hashes de fuente antes/después. No abre ni modifica los archivos oficiales y no ejecuta la conciliación de apertura.

## Respaldo y recuperación

El procedimiento operativo propuesto, sus controles, responsabilidades pendientes y límites están documentados en [HISTORY_BACKUP_RECOVERY.md](HISTORY_BACKUP_RECOVERY.md). El respaldo y la restauración siguen siendo tareas administrativas manuales; no hay comandos automáticos de backup/restore. La restauración requiere aprobación humana y debe realizarse primero en una ubicación nueva, sin sobrescribir el historial original.

## Límites y seguridad
- Persistencia local opcional; no se conecta a bases de datos ni servicios externos.
- No escribe ni modifica libros Excel, ERP, POS ni fuentes maestras.
- No implementa borrado, actualización, retención automática, cifrado, firma digital ni bloqueo multiusuario.
- El directorio de historial requiere permisos adecuados y respaldo según la política del proyecto.
- El historial no convierte una ejecución en validación funcional aprobada ni en conciliación de inventario.
- No cambia el alcance del agente: saldo de apertura MOV-011, solo lectura, sin valorización/IVA/CPPM.
