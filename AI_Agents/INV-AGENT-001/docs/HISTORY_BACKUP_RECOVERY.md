# Backup and Recovery — Execution History

**Estado:** procedimiento operativo propuesto; requiere aprobación del responsable antes de adoptarse como política productiva.  
**Alcance:** archivos locales JSON de Execution History de INV-AGENT-001.  
**Modo del agente:** solo lectura respecto de fuentes de inventario; este procedimiento es una tarea administrativa externa y no habilita al agente a modificar reportes existentes.

## 1. Objetivos y principios

- Evitar pérdida de reportes de ejecución y conservar evidencia ante corrupción.
- Mantener el historial original append-only: nunca reparar, reemplazar ni sobrescribir un reporte en su ubicación original.
- Distinguir respaldo (copia de recuperación) de verificación de integridad (comprobación del contenido).
- Conservar reportes válidos, heredados no verificados y archivos corruptos como evidencia; no descartar automáticamente ninguna entrada.
- Toda restauración debe ser ejecutada y aprobada por una persona responsable, fuera de una ejecución normal del agente.

## 2. Responsabilidades y parámetros pendientes

Antes de usarlo en operación, el responsable debe aprobar y documentar:

| Parámetro | Decisión requerida |
|---|---|
| Ubicación primaria | Directorio autorizado, propietario y permisos |
| Ubicación secundaria | Medio o repositorio separado del equipo/directorio primario |
| Frecuencia de respaldo | Definir según volumen y tolerancia a pérdida |
| Retención | Plazo y responsable de eliminación conforme a política |
| RPO | Pérdida máxima de historial aceptable |
| RTO | Tiempo objetivo de recuperación |
| Responsable titular/suplente | Personas autorizadas para respaldar y restaurar |
| Cifrado y acceso | Controles para datos en reposo y transporte |
| Evidencia | Registro de fecha, operador, origen, destino y resultado |

No se fijan valores por defecto para frecuencia, retención, RPO o RTO: deben definirse según la operación y política de la organización.

## 3. Procedimiento de respaldo

1. Identificar el directorio de historial autorizado y detener cualquier proceso administrativo concurrente sobre ese directorio.
2. Ejecutar `python -m agents.orchestrator --history-dir <directorio> --history-check`.
3. Registrar fecha/hora, operador, ruta origen, resultado y cantidad de entradas por estado (`VERIFIED`, `LEGACY_UNCHECKSUMMED`, `CORRUPT`).
4. Si hay entradas `CORRUPT`, no eliminarlas ni modificarlas. Crear una copia de evidencia y escalar al responsable antes de declarar el respaldo apto para recuperación operativa.
5. Copiar el directorio completo a un destino secundario autorizado, preservando nombres y bytes de los archivos. No guardar el único respaldo dentro del mismo directorio o volumen primario.
6. Generar un manifiesto externo con ruta relativa, tamaño en bytes y SHA-256 de cada archivo respaldado; proteger el manifiesto junto con el respaldo.
7. Verificar el manifiesto contra el respaldo y registrar el resultado. Mantener los respaldos separados de las credenciales y limitar el acceso.
8. Registrar el identificador del respaldo, fecha, operador, ubicación, resultado de verificación y cualquier excepción.

El paso de copia y la generación/verificación del manifiesto son tareas administrativas manuales en esta versión. INV-AGENT-001 no crea respaldos automáticamente.

## 4. Evaluación ante incidente

### Corrupción detectada

1. Detener el uso del reporte afectado para análisis o decisiones.
2. No ejecutar ediciones manuales, recalcular el checksum ni guardar otro reporte con el mismo `execution_id`.
3. Preservar el archivo original, sus metadatos y la salida completa de `--history-check`.
4. Respaldar la evidencia tal como se encontró, aunque contenga archivos corruptos.
5. Comparar con respaldos conocidos y verificados. Identificar la copia anterior más reciente cuyo manifiesto coincida.
6. La persona responsable autoriza o rechaza la restauración y deja constancia de la decisión.

### Pérdida del directorio o del equipo

1. Confirmar el alcance de la pérdida y preservar cualquier medio recuperable.
2. Identificar el respaldo secundario más reciente con manifiesto verificado.
3. No reconstruir reportes faltantes a partir de memoria, hojas consolidadas ni datos no aprobados.
4. Restaurar en una ubicación nueva y aislada, nunca encima de la ubicación original ni de un directorio que contenga reportes.
5. Verificar los hashes del manifiesto y ejecutar `--history-check` sobre la copia restaurada.
6. Comparar el inventario de archivos restaurados con el manifiesto; documentar archivos ausentes, adicionales, heredados o corruptos.
7. Solicitar aprobación humana antes de designar la ubicación restaurada como historial activo.

## 5. Restauración controlada

- Restaurar primero en un directorio nuevo, con acceso restringido.
- Verificar SHA-256 contra el manifiesto externo antes de consultar reportes.
- Ejecutar `--history-check`; los reportes heredados deben permanecer identificados como `LEGACY_UNCHECKSUMMED`.
- Si el respaldo contiene corrupción, conservarla y aislarla; no convertirla en un reporte válido ni modificar el checksum.
- No combinar automáticamente dos respaldos divergentes. Comparar sus manifiestos y obtener una decisión humana sobre cuál copia se acepta.
- Conservar la ubicación original y la evidencia del incidente en modo no operativo hasta el cierre documentado.
- Registrar quién autorizó, quién ejecutó, origen/destino, fecha/hora, resultados de hash y de `--history-check`, diferencias y decisión final.

## 6. Criterios de aceptación de una recuperación

Una recuperación puede proponerse para aprobación cuando:
- el manifiesto del respaldo coincide con todos los archivos restaurados;
- no hay archivos inesperados o faltantes sin explicación;
- `--history-check` no informa corrupción no resuelta;
- los reportes heredados están identificados explícitamente y no se presentan como checksum-verified;
- la ubicación restaurada tiene permisos y respaldo secundario definidos;
- existe registro de la intervención y aprobación del responsable.

La aceptación de la recuperación del historial no equivale a validar los datos de inventario ni a aprobar una conciliación.

## 7. Límites de la versión actual

- No existe comando de backup, restore, reparación, replicación ni retención automática.
- No existe manifiesto generado por el agente ni almacenamiento externo/inmutable.
- SHA-256 en el sobre del reporte detecta cambios no coordinados, pero no prueba autenticidad frente a quien puede reemplazar el reporte y recalcular el hash.
- No se ha probado recuperación ante desastre en infraestructura productiva.
- No se habilita escritura del agente sobre los reportes ya almacenados.
- El alcance del motor sigue limitado a saldo de apertura MOV-011; no calcula valorización, IVA ni CPPM y no ejecuta la conciliación pendiente.
