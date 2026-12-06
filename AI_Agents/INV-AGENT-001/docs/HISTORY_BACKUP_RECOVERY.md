# Backup and Recovery — Execution History

**Estado:** política inicial aprobada para el proyecto; la implementación de respaldos continúa siendo manual hasta su desarrollo y aprobación.  
**Alcance:** archivos locales JSON de Execution History de INV-AGENT-001.  
**Modo del agente:** solo lectura respecto de fuentes de inventario; este procedimiento es una tarea administrativa externa y no habilita al agente a modificar reportes existentes.

## 1. Objetivos y principios

- Evitar pérdida de reportes de ejecución y conservar evidencia ante corrupción.
- Mantener el historial original append-only: nunca reparar, reemplazar ni sobrescribir un reporte en su ubicación original.
- Distinguir respaldo (copia de recuperación) de verificación de integridad (comprobación del contenido).
- Conservar reportes válidos, heredados no verificados y archivos corruptos como evidencia; no descartar automáticamente ninguna entrada.
- Toda restauración debe ser ejecutada y aprobada por una persona responsable, fuera de una ejecución normal del agente.

## 2. Responsabilidades y política inicial aprobada

El responsable titular es el único responsable designado actualmente. No existe suplente designado; esta condición deberá revisarse si se incorpora otra persona a la operación.

| Rol | Asignación actual |
|---|---|
| Responsable titular | Usuario responsable del proyecto |
| Suplente | No designado; pendiente si se incorpora otro responsable |
| Aprobación de respaldos | Responsable titular |
| Autorización de restauraciones | Responsable titular |
| Ejecución de recuperación | Responsable titular |

Los siguientes parámetros quedan aprobados como política inicial del proyecto:

| Parámetro | Política inicial |
|---|---|
| Ubicación primaria | Directorio autorizado del historial del agente; ruta exacta, propietario y permisos por definir |
| Ubicación secundaria | Almacenamiento separado del equipo/directorio primario; medio y ubicación exactos por definir |
| Frecuencia de respaldo | Diaria y después de cada ejecución relevante |
| Retención | 90 días |
| RPO | Máximo 24 horas de historial |
| RTO | 4 horas hábiles |
| Integridad | SHA-256 por archivo y manifiesto externo |
| Responsable titular | Usuario responsable del proyecto |
| Suplente | No designado por la estructura actual |
| Cifrado y acceso | Acceso restringido; mecanismo de cifrado y permisos concretos por definir |
| Evidencia | Registro de fecha/hora, operador, origen, destino, resultado y excepciones |

La política fija objetivos iniciales. La selección del medio secundario, las rutas exactas, los permisos, el cifrado y el mecanismo para acreditar cada respaldo deben definirse antes de considerar implementado el proceso.

## 3. Procedimiento operativo

El procedimiento técnico detallado de arquitectura, estructura de directorios, manifiesto SHA-256, copia, verificación, retención y restauración aislada se encuentra en [HISTORY_BACKUP_TECHNICAL_DESIGN.md](HISTORY_BACKUP_TECHNICAL_DESIGN.md).

Hasta que se apruebe el medio secundario y se implementen las utilidades, el respaldo y la restauración siguen siendo tareas administrativas manuales.

## 4. Principios mínimos de respaldo

1. Ejecutar `--history-check` y registrar el resultado antes de copiar.
2. Si hay entradas `CORRUPT`, no borrarlas ni modificarlas; preservar evidencia y escalar al responsable.
3. Copiar el directorio completo a un destino secundario separado, preservando nombres y bytes.
4. Crear un manifiesto externo con ruta relativa, tamaño y SHA-256 de cada archivo.
5. Verificar los hashes en destino y registrar el resultado.
6. Mantener respaldos separados de credenciales y limitar el acceso.

## 5. Recuperación ante incidentes

1. Preservar el directorio original, los archivos afectados y la salida completa de `--history-check`.
2. No editar manualmente, recalcular checksums ni guardar otro reporte con el mismo `execution_id`.
3. Comparar con respaldos conocidos y verificados.
4. Restaurar en una ubicación nueva y aislada, nunca encima de la ubicación original.
5. Verificar el manifiesto, los hashes y ejecutar `--history-check` sobre la copia restaurada.
6. Obtener aprobación humana antes de designar la ubicación restaurada como historial activo.

## 6. Límites de la versión actual

- No hay comandos automáticos de backup/restore ni manifiesto generado por el agente.
- No se ha seleccionado o configurado el medio secundario.
- No existe almacenamiento externo/inmutable ni recuperación de desastre probada en infraestructura productiva.
- SHA-256 detecta cambios no coordinados, pero no prueba autenticidad frente a quien puede reemplazar el reporte y recalcular el hash.
- El agente no escribe ni modifica reportes ya almacenados.
- La recuperación del historial no valida los datos de inventario ni cierra la conciliación pendiente.
