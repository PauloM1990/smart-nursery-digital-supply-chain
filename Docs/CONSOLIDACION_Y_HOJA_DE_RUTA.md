# Supply Chain Control+ — Consolidación y hoja de ruta

Corte del 7 de diciembre de 2026.

## Candidato técnico

La referencia histórica es [v1.0.0](https://github.com/PauloM1990/supply-chain-control-plus/releases/tag/v1.0.0). El [PR #10](https://github.com/PauloM1990/supply-chain-control-plus/pull/10) presenta las correcciones del Inventory Agent y su integración continua. La auditoría QA-001 identificó problemas en la ejecución documentada, la trazabilidad del manifiesto, el manejo horario y los totales con unidades mixtas. QA-002 corrige esos puntos. QA-003 añade regresiones de apertura, historial y conciliación.

- La [matriz Python](https://github.com/PauloM1990/supply-chain-control-plus/actions/runs/47894117487) pasó en Ubuntu con Python 3.10 y 3.12. La suite coteja 118 posiciones sintéticas de INV-003.
- Los [controles de publicación](https://github.com/PauloM1990/supply-chain-control-plus/actions/runs/47894117669) pasaron en la revisión del candidato.
- El lector actualizado admite históricos 1.0. El emisor 1.1 incorpora `metrics.totals_by_unit` y emite `null` en los agregados escalares cuando hay unidades mixtas. Los consumidores estrictos de 1.0 requieren migración o un adaptador versionado.
- La validación nativa en Windows, la comprobación de reglas de protección y el cierre de QA-004 quedan pendientes. La decisión sobre una nueva versión depende de la compatibilidad contractual.

## Siguiente etapa

- **SCC-PBI-005 — Control Tower.** Parametrizar fuentes, validar la actualización de Power Query y conciliar posiciones y cantidades por unidad entre la referencia sintética y el modelo semántico. Registrar versión de fuente, fecha de corte y resultado de la actualización.
- **SCC-OPS-001 — Automatización operacional.** Diseñar un piloto sintético con Python, n8n y SQLite. Verificar ejecución idempotente, registro de incidencias, aprobación humana previa al recálculo y recuperación del historial.

## Resultados del piloto local

Consulta el [piloto de cierres con Power BI y n8n](PILOTO_CIERRES_POWER_BI_N8N.md) para ver los cinco cortes verificados, el tratamiento de pedidos tardíos y la demostración reproducible.

