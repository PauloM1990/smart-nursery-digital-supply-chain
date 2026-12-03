# Execution Report — INV-AGENT-001

**Estado:** primera versión del contrato y constructor para ejecuciones de saldo de apertura en solo lectura.  
**No es:** un registro persistente, una auditoría externa ni una conciliación de inventario.

## Contenido
- Identidad del agente, versión, identificador de ejecución y escenario.
- Estado de ejecución, fecha de corte y fecha de generación con zona horaria explícita.
- Manifiesto de fuentes: nombre, versión, clave y huellas SHA-256 antes/después de la lectura.
- Indicador de verificación de lectura sin cambios cuando las huellas coinciden.
- Métricas disponibles: movimientos procesados, posiciones reconstruidas, total físico y total disponible.
- Alertas estructuradas asociadas a la ejecución.
- Notas de alcance y limitaciones.

## Estados
| Estado | Significado |
|---|---|
| COMPLETED | Ejecución completada sin alertas de advertencia/bloqueo |
| COMPLETED_WITH_WARNINGS | Completada con alertas no bloqueantes |
| BLOCKED | Existe al menos una alerta marcada como bloqueante |
| FAILED | Reservado para una futura capa de orquestación que capture fallos |

El constructor actual produce reportes de ejecuciones completadas; los errores que interrumpen el motor siguen propagándose como excepciones. No se debe interpretar FAILED como ya implementado en el CLI.

## Límites explícitos
- Constructor inicial exclusivo para `OPENING_BALANCE`.
- No agrega cantidades de distintas unidades como una medida homogénea; los totales son métricas heredadas del motor y deben interpretarse junto con UnidadMedidaID.
- No calcula valorización, IVA ni CPPM.
- No genera alertas automáticamente ni modifica las reglas del catálogo.
- No guarda reportes en archivos, bases de datos ni servicios externos.
- No registra duración ni número de validaciones porque esos datos aún no son medidos por el motor.
- Las rutas locales de los archivos fuente no se incluyen en el reporte; se registran sus huellas y metadatos declarados.
