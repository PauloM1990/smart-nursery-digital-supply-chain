
# 00_Master_Plan — Smart Nursery | Digital Supply Chain

- **Versión:** 1.0
- **Fecha de inicio:** noviembre de 2026
- **Horizonte inicial:** noviembre de 2026
- **Estado:** Diseño y construcción del prototipo

## 1. Propósito

Construir un prototipo funcional y replicable de una Control Tower logística para un vivero y negocio de jardinería, utilizando datos ficticios pero coherentes, Excel, Power BI, Python cuando aporte valor, n8n y agentes de IA.

El proyecto debe demostrar capacidades de diseño de procesos, Supply Chain, análisis de datos, visualización, automatización y toma de decisiones asistida por IA. Debe poder compartirse públicamente con documentación y recursos que permitan a otra persona reproducirlo.

**Transparencia:** todos los datos iniciales serán simulados. Las métricas y recomendaciones demostrarán el funcionamiento del prototipo; no deben presentarse como resultados de una empresa real.

## 2. Alcance del negocio simulado

Vivero y tienda de jardinería con ventas de:

- Plantas ornamentales y de interior.
- Árboles y arbustos.
- Tierra, sustratos y compost.
- Fertilizantes y semillas.
- Maceteros y accesorios.

### Procesos considerados

1. Gestión de catálogo y productos.
2. Recepción de compras y abastecimiento.
3. Almacenamiento y movimientos de inventario.
4. Recepción y gestión de pedidos.
5. Preparación, picking y despacho.
6. Transporte y entrega de última milla.
7. Atención de clientes, reclamos y devoluciones.
8. Control de costos y desempeño.

No se presupone la existencia de ERP o WMS. La primera fuente de datos será una planilla Excel diseñada para el proyecto.

## 3. Arquitectura objetivo

1. **Fuente:** Excel con tablas estructuradas y relaciones definidas.
2. **Preparación:** Power Query; Python para generación, validación o análisis cuando sea conveniente.
3. **Modelo analítico:** modelo relacional en Power BI.
4. **Visualización:** Power BI Desktop y medidas DAX.
5. **Automatización:** n8n para flujos, alertas e integración.
6. **IA:** modelos vía API cuando se requiera ejecución automatizada. ChatGPT se utilizará para diseño, desarrollo, pruebas y documentación.
7. **Versionamiento y publicación:** GitHub con README, datos de ejemplo, diccionario y recursos reproducibles.

No contratar licencias ni servicios pagados antes de validar que son necesarios. La suscripción de ChatGPT no incluye automáticamente créditos de API. La publicación y colaboración en Power BI pueden requerir licencias específicas.

## 4. Modelo de datos: diseño antes de poblar

El modelo debe evitar datos mezclados en una misma celda y permitir rastrear cada transacción.

### Entidades y tablas iniciales propuestas

- **Productos:** SKU, nombre, categoría, unidad, costo, precio, proveedor principal y atributos relevantes.
- **Categorías.**
- **Clientes.**
- **Pedidos:** identificador único, cliente, fecha/hora, canal, dirección/comuna, promesa de entrega y estado actual.
- **DetallePedido:** pedido, SKU, cantidad, precio y descuento.
- **Proveedores.**
- **Compras.**
- **DetalleCompra.**
- **MovimientosInventario:** SKU, tipo de movimiento, cantidad, fecha/hora, documento de referencia y ubicación.
- **Lotes:** SKU, lote, fecha de recepción, cantidad inicial y saldo, cuando aplique.
- **Despachos:** pedido, transportista, fechas, costo, distancia y resultado.
- **EventosPedido o timestamps por etapa:** pedido recibido, validado, picking iniciado/completado, preparado, despachado y entregado.
- **ReclamosDevoluciones.**
- **Costos:** categorías y componentes de costo.
- **Dimensiones:** fecha, canal, ubicación, transportista y estado cuando corresponda.

### Reglas de modelamiento

Relaciones, granularidad, claves y reglas de negocio se deben documentar antes de generar el dataset.

- Un pedido puede tener varias líneas.
- Una línea corresponde a un SKU.
- Los movimientos de inventario deben permitir reconstruir el stock, no limitarse a una columna de stock actual.
- Para medir antigüedad real, usar lotes o fechas de recepción.

## 5. Control Tower: seis vistas

### 5.1 Resumen ejecutivo

Ventas, pedidos, ticket promedio, margen bruto, pedidos pendientes, OTIF, stock disponible, quiebres, costo logístico y reclamos.

### 5.2 Pedidos y operaciones

Ciclo: venta recibida → revisión operacional → picking → preparación → despacho → entrega.

Considerar también bloqueado y cancelado. Medir tiempos por etapa, aging, pedidos detenidos, promesas en riesgo y atrasos.

### 5.3 Inventario y almacenamiento

Stock inicial, entradas, salidas, ajustes, disponible, comprometido, stock de seguridad, punto de reposición, quiebres, rotación, aging, valorización, capital inmovilizado y vencimientos cuando aplique.

### 5.4 Compras y abastecimiento

Rotación, cobertura, lead time y variabilidad de proveedores, mínimos de compra y recomendaciones de reposición.

**Fórmulas base:**

- Rotación = costo de ventas / inventario promedio.
- Cobertura (días) = stock disponible / demanda diaria promedio.
- Punto de reposición = demanda durante lead time + stock de seguridad.

### 5.5 Costos y última milla

Costo por pedido, unidad, comuna, transportista, kilómetro y entrega exitosa; sobrecostos, devoluciones y comparación de proveedores.

### 5.6 Clientes y servicio

Entregas pendientes o atrasadas, pedidos incompletos, reclamos, devoluciones, fallas, OTIF, satisfacción y causas recurrentes.

**Regla de control:** definir formalmente numerador, denominador, filtros y exclusiones de cada KPI. No calcular indicadores sin datos suficientes ni ocultar limitaciones.

## 6. Agentes IA propuestos

1. **Procurement Agent:** analiza rotación, cobertura, quiebres, demanda y lead times; recomienda qué, cuándo y cuánto reponer.
2. **Order Management Agent:** detecta pedidos detenidos, atrasos, tiempos anómalos y entregas pendientes.
3. **Customer Experience Agent:** agrupa reclamos, identifica causas y determina clientes/pedidos afectados.
4. **Cost & Logistics Agent:** detecta sobrecostos, desviaciones y diferencias de desempeño entre transportistas.
5. **Supply Chain Analyst Agent:** realiza diagnóstico transversal y explica relaciones entre abastecimiento, inventario, operación, costo y servicio.

### Arquitectura de decisión

Reglas y alertas → diagnóstico asistido por IA → recomendación → revisión humana.

Inicialmente los agentes serán de solo lectura y recomendación. No deben autorizar compras, modificar inventario ni ejecutar acciones irreversibles.

Las recomendaciones deben ser trazables y mostrar datos que las sustentan: SKU/pedido, stock, demanda, cobertura, lead time, riesgo, impacto y acción sugerida.

Los agentes no aprenden solos: necesitan instrucciones, fuentes controladas, historial, reglas y evaluación.

## 7. Entregables públicos esperados

- Archivo Excel con tablas de ejemplo.
- Dataset de demostración exportable (CSV).
- Diccionario de datos y reglas de negocio.
- Modelo Power BI (.pbix) y documentación de medidas.
- Scripts Python, si se utilizan.
- Flujos n8n exportables, si se implementan.
- Diagrama de arquitectura.
- README con instrucciones reproducibles.
- Capturas o demostración del prototipo.

No publicar credenciales, claves API, datos personales ni secretos de conexión.

## 8. Plan inicial de noviembre

### 10–15 noviembre: modelo y datos

- Definir granularidad, entidades, claves y relaciones.
- Crear diccionario de datos.
- Construir las tablas Excel.
- Generar datos ficticios con reglas coherentes.
- Validar integridad y consistencia.

### 16–22 noviembre: Control Tower

- Cargar y transformar datos.
- Construir modelo Power BI.
- Crear medidas DAX y seis vistas.
- Validar KPI y casos de prueba.
- Preparar publicación técnica de LinkedIn prevista para el 21–23 de noviembre, solo si existe una demostración suficientemente funcional.

### 23–29 noviembre: agentes y automatización

- Priorizar uno o dos casos de uso.
- Diseñar reglas y alertas.
- Probar agentes con datos ficticios.
- Documentar flujos y limitaciones.
- Preparar repositorio reproducible.

### 30 noviembre: revisión

- Revisar entregables, documentación y aprendizajes.
- Definir siguiente iteración.

## 9. Criterios de calidad y control

- Cada tabla tiene granularidad y clave definidas.
- No existen identificadores duplicados donde se exige unicidad.
- Las relaciones no generan duplicaciones indebidas.
- Los movimientos concilian con el inventario calculado.
- Los estados y timestamps siguen un flujo operacional posible.
- Los KPI tienen fórmula, definición, unidad y limitaciones documentadas.
- Los datos simulados se identifican claramente.
- Las recomendaciones de IA citan evidencia disponible y explicitan incertidumbre.
- Las acciones automatizadas requieren aprobación humana en esta etapa.

## 10. Forma de trabajo

Trabajar por entregables pequeños y verificables. No avanzar a visualizaciones ni agentes antes de validar la fuente de datos.

Registrar decisiones, cambios de alcance, problemas y próximos pasos en este documento o en el registro de decisiones del repositorio.

**Primer entregable inmediato:** modelo relacional inicial, diccionario de datos y estructura Excel.

**Próxima decisión técnica:** confirmar granularidad y campos de cada tabla antes de generar registros ficticios.
