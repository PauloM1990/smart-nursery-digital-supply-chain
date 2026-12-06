# Diseño técnico — Backup & Recovery controlado

**ID:** INV-AGENT-001-BR-TECH-001  
**Estado:** diseño técnico propuesto; pendiente de aprobación de las decisiones de infraestructura antes de implementar.  
**Alcance:** respaldos y recuperación del almacenamiento local append-only de Execution History de INV-AGENT-001.  
**Separación:** componente administrativo externo al motor de reconstrucción. No modifica el agente ni habilita escrituras sobre reportes existentes.

## 1. Objetivo y límites

Definir un procedimiento reproducible para copiar, verificar y recuperar reportes JSON del historial de ejecuciones, preservando el directorio primario como evidencia original.

El diseño respeta la política inicial aprobada: respaldo diario y después de ejecuciones relevantes, retención de 90 días, RPO máximo de 24 horas, RTO objetivo de 4 horas hábiles, SHA-256 por archivo y manifiesto externo. El responsable titular es el usuario del proyecto; no hay suplente designado.

Este diseño no implementa todavía comandos, tareas programadas, sincronización, almacenamiento externo, cifrado ni restauración automática. La ubicación física secundaria y sus permisos requieren confirmación antes de adoptar el procedimiento como operación real.

## 2. Arquitectura propuesta

Se distinguen tres zonas:

| Zona | Función | Regla |
|---|---|---|
| Primaria | Directorio activo de Execution History | El agente crea reportes nuevos de forma append-only; no se usa como destino de backup |
| Secundaria | Copia independiente de recuperación | Debe estar en otro medio o servicio, separado del equipo/volumen primario |
| Recuperación | Directorio aislado temporal | Recibe la restauración para verificación; nunca se restaura encima del origen |

### 2.1 Recomendación para el medio secundario

**MVP recomendado:** unidad externa dedicada, cifrada a nivel de volumen y desconectada de forma segura después de verificar la copia. No debe permanecer montada con permisos de escritura permanentes.

**Evolución opcional:** una segunda copia en almacenamiento cloud o NAS administrado, con cuenta y control de acceso separados del equipo primario. Si el servicio lo permite, habilitar versionado/retención protegida contra borrado. La sincronización ordinaria de carpetas, por sí sola, no se considera backup suficiente.

No se ha seleccionado proveedor, dispositivo, ruta, cuenta ni tecnología de cifrado. Esa selección depende de los medios realmente disponibles y debe aprobarla el responsable antes de operar.

### 2.2 Reglas de independencia

- El destino no puede estar dentro del directorio de historial primario ni en el mismo volumen físico.
- El repositorio GitHub del código/documentación no será el repositorio de reportes operativos.
- No incluir credenciales, tokens ni archivos Excel fuente en este backup; el alcance es el historial JSON y sus metadatos de verificación.
- Restringir lectura/escritura al responsable titular y proteger físicamente el medio.
- Desconectar o bloquear escritura del medio secundario al terminar la verificación.
- Mantener al menos una copia secundaria conocida como válida antes de aplicar retención.

## 3. Estructura de directorios

Estructura lógica propuesta en el medio secundario:

```text
INV-AGENT-001_BACKUPS/
└── execution-history/
    └── YYYY/
        └── MM/
            └── DD/
                └── backup_YYYYMMDDTHHMMSSZ/
                    ├── reports/
                    │   ├── <execution_id>.json
                    │   └── ...
                    ├── manifest.json
                    ├── manifest.sha256
                    └── verification.json
```

- El identificador del respaldo usa UTC para evitar ambigüedad horaria.
- `reports/` conserva los nombres y bytes de los archivos originales.
- `manifest.json` describe exactamente el conjunto copiado.
- `manifest.sha256` contiene el hash del manifiesto, calculado después de escribirlo.
- `verification.json` registra la comprobación posterior de hashes y el resultado de `--history-check`.
- Los archivos de un respaldo finalizado no se editan. Una nueva copia genera un nuevo `backup_id`.

La carpeta temporal de preparación debe estar fuera de la carpeta final, en el mismo volumen secundario, por ejemplo `_staging/<backup_id>.partial/`. Solo se renombra a la ubicación definitiva cuando copia y verificaciones concluyen correctamente.

## 4. Manifiesto SHA-256

Se propone JSON UTF-8 con formato versionado. Los hashes se calculan sobre los bytes exactos de cada archivo, no sobre su contenido parseado o reserializado.

Ejemplo ilustrativo:

```json
{
  "manifest_version": 1,
  "backup_id": "backup_20261203T020000Z",
  "created_at": "2026-12-03T02:00:00Z",
  "agent_id": "INV-AGENT-001",
  "backup_scope": "execution_history_json",
  "source_label": "primary_execution_history",
  "files": [
    {
      "path": "reports/EXEC-20261202-001.json",
      "size_bytes": 4821,
      "sha256": "<64-character-hex>",
      "history_status": "VERIFIED"
    }
  ],
  "file_count": 1,
  "operator": "project_owner"
}
```

Reglas:
- `path` es relativo a la raíz del respaldo; no registrar rutas absolutas del equipo.
- Incluir todos los archivos JSON del historial, incluidos los heredados y los corruptos; nunca excluir silenciosamente evidencia.
- `history_status` refleja el resultado de `--history-check`: `VERIFIED`, `LEGACY_UNCHECKSUMMED` o `CORRUPT`.
- Ordenar `files` lexicográficamente por `path` para facilitar comparación reproducible.
- `size_bytes` y `sha256` corresponden a los bytes efectivamente copiados.
- `file_count` debe coincidir con la cantidad de entradas.
- El manifiesto no debe contener datos personales, contenido de reportes ni rutas locales innecesarias.

Después de cerrar `manifest.json`, calcular SHA-256 sobre sus bytes y guardar el valor hexadecimal en `manifest.sha256`. La verificación compara primero el manifiesto con ese archivo y luego cada archivo con su entrada.

**Límite de seguridad:** el manifiesto y su hash en el mismo medio detectan corrupción accidental, pero un actor con permisos para reemplazar ambos puede recalcularlos. Para elevar autenticidad se requeriría una firma digital o una copia del manifiesto en un canal independiente; no forma parte de esta primera implementación.

## 5. Procedimiento de respaldo

1. Confirmar que el medio secundario está disponible, identificado y con espacio suficiente.
2. Evitar ejecuciones concurrentes o cambios administrativos en el historial durante la copia.
3. Ejecutar desde el proyecto:
   `python -m agents.orchestrator --history-dir <directorio_primario> --history-check`.
4. Registrar el resultado. Si hay `CORRUPT`, preservar los archivos y la salida de verificación; el backup puede conservar evidencia, pero no debe declararse copia operativa limpia.
5. Crear el directorio temporal `_staging/<backup_id>.partial/reports/`.
6. Copiar el conjunto completo de archivos JSON preservando bytes y nombres. No mover ni borrar el origen.
7. Calcular tamaño y SHA-256 de cada archivo copiado y construir `manifest.json`.
8. Calcular y escribir `manifest.sha256`.
9. Verificar nuevamente todos los hashes desde el destino y comparar el conjunto de archivos con el manifiesto.
10. Ejecutar `--history-check` sobre la copia de `reports/` usando un directorio de historial de verificación aislado.
11. Escribir `verification.json` con fecha/hora, operador, backup_id, cantidad de archivos, resultado del manifiesto, resultado por archivo y resultado de `--history-check`.
12. Si todas las verificaciones técnicas concluyen, renombrar la carpeta temporal a `backup_<UTC timestamp>/`. Si fallan, mantenerla marcada como parcial/no válida y no sustituir un respaldo anterior.
13. Desmontar o desconectar el medio secundario de forma segura y registrar el resultado.

La verificación con el CLI debe apuntar a una copia aislada; nunca ejecutar herramientas de recuperación que escriban en el directorio primario.

## 6. Procedimiento de restauración

1. Registrar el incidente y preservar el directorio primario tal como se encontró. No corregir, borrar ni recalcular checksums sobre los originales.
2. Identificar el respaldo completo más reciente cuyo `manifest.sha256` y hashes de archivos coincidan.
3. Copiar `reports/` a una ubicación nueva y aislada, por ejemplo `recovery/<incident_id>/execution_history/`.
4. Verificar el hash del manifiesto y cada archivo restaurado contra `manifest.json`.
5. Ejecutar `--history-check` sobre el directorio restaurado.
6. Comparar la lista restaurada con el manifiesto: sin faltantes ni archivos adicionales no explicados.
7. Mantener las entradas `LEGACY_UNCHECKSUMMED` identificadas como heredadas. No convertirlas en `VERIFIED` retroactivamente.
8. Si existe corrupción, aislar los archivos afectados y conservarlos como evidencia. No regenerarlos ni sobrescribirlos.
9. No combinar automáticamente respaldos divergentes. Toda reconciliación entre copias requiere análisis y decisión explícita del responsable.
10. El responsable titular revisa la evidencia y autoriza por escrito si la ubicación restaurada puede convertirse en historial activo. Hasta entonces, es solo una copia de recuperación.

La restauración no ejecuta nuevamente reconstrucciones de inventario ni modifica fuentes Excel. Recuperar reportes no equivale a validar el inventario ni a cerrar la conciliación de apertura.

## 7. Retención, RPO y RTO

| Control | Política inicial | Criterio operativo |
|---|---|---|
| Frecuencia | Diaria y tras cada ejecución relevante | Registrar cada intento y su resultado |
| Retención | 90 días | Aplicar solo a respaldos verificados y después de confirmar que quedan copias recuperables |
| RPO | Máximo 24 horas | La última copia válida no debe quedar a más de 24 horas del punto de recuperación requerido |
| RTO | 4 horas hábiles | Objetivo desde autorización del incidente hasta validación de una copia restaurada |
| Responsable | Titular único | Sin suplente designado actualmente |

No automatizar eliminación por antigüedad en esta etapa. No eliminar el último respaldo verificado, respaldos relacionados con incidentes abiertos ni evidencia requerida para auditoría. La retención definitiva deberá contemplar esos casos antes de cualquier automatización.

## 8. Registro de control

Cada operación de backup/restore debe dejar un registro administrativo con:

- `backup_id` o `incident_id`;
- tipo de operación: BACKUP / VERIFY / RESTORE;
- fecha/hora UTC de inicio y término;
- responsable que ejecutó y aprobó;
- identificador lógico del origen y destino (sin credenciales);
- cantidad de archivos y bytes;
- resultado del manifiesto y de los hashes;
- resumen `VERIFIED` / `LEGACY_UNCHECKSUMMED` / `CORRUPT`;
- excepciones, acciones tomadas y ubicación de la evidencia;
- aprobación para designar una restauración como historial activo, cuando aplique.

## 9. Criterios de aceptación del diseño

Antes de desarrollar scripts o automatizaciones, confirmar:

1. Medio secundario real, independiente y cifrado.
2. Rutas primaria y secundaria autorizadas.
3. Acceso restringido y procedimiento de desconexión/protección.
4. Formato del manifiesto y convención UTC.
5. Prueba controlada de copia, detección de alteración y restauración en directorio aislado.
6. Evidencia de que el origen no cambió durante backup y restore.
7. Aprobación del responsable titular.

## 10. Pendientes y fuera de alcance

- Selección del dispositivo/servicio secundario y su configuración.
- Definición de cifrado, recuperación de claves y permisos efectivos.
- Desarrollo de utilidades para generar/verificar manifiestos.
- Automatización de la frecuencia diaria y de los eventos relevantes.
- Prueba de recuperación ante desastre en el medio elegido.
- Retención automática y protección inmutable.
- Firma digital o anclaje independiente del manifiesto.

El agente permanece en modo solo lectura respecto de los datos y reportes oficiales. Este diseño no modifica el motor, el contrato de ejecución, el formato de los reportes ni las fuentes aprobadas.
