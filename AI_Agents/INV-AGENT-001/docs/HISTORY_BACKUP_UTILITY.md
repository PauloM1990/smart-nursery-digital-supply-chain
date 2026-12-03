# Utilidad administrativa de Backup — Execution History

**Estado:** primera implementación técnica en rama feature; pendiente de validación CI y revisión operativa.  
**Separación:** utilidad administrativa independiente. No se integra al orquestador ni al motor del agente.

## Alcance

El módulo `agents/history_backup.py` permite crear y verificar copias locales del directorio de Execution History:

- Copia byte a byte de los archivos `*.json` del nivel superior del historial.
- Incluye archivos legacy y corruptos; registra su estado lógico en el manifiesto.
- Genera `manifest.json` versionado y `manifest.sha256`.
- Verifica el hash del manifiesto, conjunto exacto de archivos, tamaños y SHA-256.
- Prepara el backup en `_staging/<backup_id>.partial/` y lo renombra a la estructura final solo después de verificarlo.
- Comprueba que el origen no haya cambiado durante la lectura de cada archivo.
- Rechaza enlaces simbólicos y ubicaciones de origen/destino anidadas.
- Ante un error conserva el staging como evidencia; no lo elimina automáticamente.

Un backup con hashes correctos que contiene reportes corruptos se etiqueta `VERIFIED_WITH_CORRUPT_HISTORY`. Esto significa que la copia preserva fielmente la evidencia, no que los reportes sean utilizables para operación.

## Uso

Ejecutar desde `AI_Agents/INV-AGENT-001/`:

```bash
python -m agents.history_backup create --source-dir <history_dir> --backup-root <backup_root> --operator <responsable>
python -m agents.history_backup verify --backup-dir <backup_completo>
```

Estructura final:

```text
<backup_root>/
├── _staging/
└── YYYY/MM/DD/backup_YYYYMMDDTHHMMSSZ/
    ├── reports/
    ├── manifest.json
    ├── manifest.sha256
    └── verification.json
```

La hora del identificador se normaliza a UTC. Si ya existe un backup con el mismo identificador, la utilidad rechaza la operación y no sobrescribe.

## Límites y controles pendientes

- Solo considera archivos JSON regulares en el nivel superior; no recorre subdirectorios ni incluye otros formatos.
- No implementa restauración, sincronización Dropbox/cloud, programación, retención ni eliminación.
- No garantiza consistencia transaccional ante escritores concurrentes; detecta cambios observables por bytes, tamaño y mtime, pero la operación debe ejecutarse con el historial en reposo.
- El hash del manifiesto se almacena junto al propio manifiesto; no aporta autenticidad frente a un actor capaz de reemplazar ambos.
- La utilidad no modifica el historial de origen, no escribe en Excel/ERP/POS y no altera el modo solo lectura del agente.
- Las pruebas deben usar exclusivamente fixtures sintéticos. No ejecutar sobre el historial operativo ni sobre fuentes reales como parte de CI.

La conexión con Dropbox y la prueba de recuperación quedan fuera de este incremento y requieren revisión del resultado de CI y aprobación posterior.
