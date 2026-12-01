
# Smart Nursery – Digital Supply Chain

## Descripción

Smart Nursery es un proyecto de diseño y construcción de un prototipo funcional y replicable de control de la cadena de suministro para el vivero Rincón Verde. Este con las particularidades propias de un vivero y el manejo de activos como plantas e insumos. 

El proyecto busca integrar modelamiento de datos, análisis operacional, visualización, automatización de procesos y agentes de inteligencia artificial. 

Su objetivo principal es demostrar cómo se pueden mejorar la visibilidad, el control y la toma de decisiones de una operación logística mediante el uso de herramientas digitales.

## Objetivos

- Diseñar un modelo de datos operacional y relacional.
- Construir una fuente de datos estructurada en Excel.
- Desarrollar una Control Tower en Power BI.
- Automatizar procesos mediante n8n.
- Diseñar agentes IA para análisis y recomendaciones operacionales.
- Documentar la arquitectura, las decisiones y las pruebas.
- Crear un proyecto reproducible y demostrable como caso profesional.

## Alcance del negocio simulado

El escenario considera un vivero con las siguientes categorías:

- Plantas ornamentales y de interior.
- Árboles y arbustos.
- Tierra, sustratos y compost.
- Fertilizantes y semillas.
- Maceteros y accesorios.

Los procesos contemplados incluyen abastecimiento, inventario, pedidos, preparación, despacho, última milla, atención al cliente y control de costos.

## Arquitectura prevista

1. Excel: fuente inicial de datos.
2. Power Query y Python: preparación y validación de información.
3. Power BI: modelo analítico y Control Tower.
4. n8n: automatización y orquestación de procesos.
5. Agentes IA: análisis y recomendaciones trazables.
6. GitHub: documentación y control de versiones.

## Principios del proyecto

- Los datos utilizados serán ficticios y coherentes.
- Las reglas generales de Supply Chain se distinguirán de las adaptaciones del vivero.
- Las decisiones dependientes de sistemas o políticas de empresas reales se documentarán como tales.
- Los agentes iniciales operarán bajo supervisión humana.
- Se priorizarán herramientas gratuitas o de libre acceso.
- No se contratarán servicios pagados sin una necesidad técnica justificada.

## Estado actual

**Etapa 0 – Preparación y gobierno del proyecto.**

Repositorio creado y estructura documental inicial en preparación.

Los componentes funcionales se desarrollarán y validarán progresivamente. La existencia de una carpeta no implica que su componente esté implementado.

## Estructura del repositorio

- `Documentation/`: documentación general.
- `Data_Model/`: modelo de datos y diccionario.
- `Data/`: datasets de demostración.
- `Excel/`: archivos fuente.
- `Power_BI/`: modelo y Control Tower.
- `AI_Agents/`: diseño y evaluación de agentes.
- `Automations/`: flujos e integraciones n8n.
- `Testing/`: pruebas y validaciones.
- `Releases/`: versiones y entregas.
- `Evidence/`: evidencias del desarrollo.

## Transparencia

Este repositorio documentará el diseño, desarrollo, pruebas y limitaciones del prototipo. Los resultados simulados no representan indicadores ni resultados de una empresa real.
