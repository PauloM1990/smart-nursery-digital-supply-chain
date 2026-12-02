# Modelo entidad-relación (ERD) — Modelo de Datos v1.5

**Proyecto:** Supply Chain Control+  
**Caso demostrativo:** Smart Nursery Digital Supply Chain  
**Fuente:** `Modelo_de_Datos_Aprobado_v1.5.xlsx`, hoja `Relaciones` y diccionario de datos  
**Estado:** Representación documental de la línea base aprobada; no modifica el modelo físico.

## Propósito

Este diagrama hace visible la arquitectura de entidades y las relaciones utilizadas para construir el modelo estructurado en Excel. Es una vista de lectura para comprender claves, dependencias y el flujo lógico del inventario.

## Diagrama ERD

```mermaid
erDiagram
    CATEGORIAS ||--o{ CATEGORIAS : "padre de"
    CATEGORIAS ||--o{ PRODUCTOS : clasifica
    UNIDADES_MEDIDA ||--o{ PRODUCTOS : unidad_base
    PRODUCTOS_PLANTAS o|--o{ PRODUCTOS : "atributo botanico opcional"
    PRODUCTOS ||--o{ LOTES : identifica
    PRODUCTOS ||--o{ MOVIMIENTOS_INVENTARIO : afecta
    UNIDADES_MEDIDA ||--o{ MOVIMIENTOS_INVENTARIO : interpreta
    ESTADOS_INVENTARIO ||--o{ MOVIMIENTOS_INVENTARIO : clasifica
    UBICACIONES ||--o{ MOVIMIENTOS_INVENTARIO : localiza
    TIPOS_MOVIMIENTO ||--o{ MOVIMIENTOS_INVENTARIO : determina_efecto
    LOTES ||--o{ MOVIMIENTOS_INVENTARIO : agrupa
    RESPONSABLES o|--o{ MOVIMIENTOS_INVENTARIO : registra
    RESPONSABLES o|--o{ INCIDENCIAS_INVENTARIO : atiende
    PROVEEDORES o|--o{ LOTES : referencia_externa
    DETALLE_RECEPCION_COMPRA ||--o| MOVIMIENTOS_INVENTARIO : "origen MOV-001"

    CATEGORIAS {
      string CategoriaID PK
      string CategoriaPadreID FK
    }
    PRODUCTOS {
      string ProductoID PK
      string SKU UK
      string CategoriaID FK
      string UnidadMedidaID FK
      string ProductoPlantaID FK
      string PresentacionComercial
    }
    PRODUCTOS_PLANTAS {
      string ProductoPlantaID PK
      string NombreCientifico
      string NombreComun
      string VariedadCultivar
    }
    UNIDADES_MEDIDA {
      string UnidadMedidaID PK
      string Unidad
      string Dimension
    }
    LOTES {
      string LoteID PK
      string SKU FK
      string ProveedorID FK
      string ReferenciaDetalleRecepcionID
      string ReferenciaRecepcionID
      string LoteProveedor
      date FechaRecepcion
    }
    MOVIMIENTOS_INVENTARIO {
      string MovimientoID PK
      datetime FechaHora
      string TipoMovimientoID FK
      string SKU FK
      string LoteID FK
      string EstadoInventarioID FK
      string UbicacionID FK
      string UnidadMedidaID FK
      string ResponsableID FK
      string MovimientoRelacionadoID FK
      string ReferenciaID
      string EfectoStock
      decimal Cantidad
      string Observaciones
    }
    TIPOS_MOVIMIENTO {
      string TipoMovimientoID PK
      string Naturaleza
    }
    ESTADOS_INVENTARIO {
      string EstadoInventarioID PK
      string NombreEstado
    }
    UBICACIONES {
      string UbicacionID PK
      string NombreUbicacion
      boolean HabilitaStockDisponible
    }
    RESPONSABLES {
      string ResponsableID PK
      string NombreCompleto
      boolean Activo
    }
    INCIDENCIAS_INVENTARIO {
      string IncidenciaID PK
      string ResponsableID FK
    }
    PROVEEDORES {
      string ProveedorID PK
    }
    DETALLE_RECEPCION_COMPRA {
      string DetalleRecepcionID PK
    }
```

## Cómo leer el diagrama

- **Productos** es el maestro comercial. Cada fila representa una presentación vendible y tiene un SKU único.
- **ProductosPlantas** mantiene atributos botánicos separados de la ficha comercial. El vínculo es opcional para productos no vegetales y permite que una planta se relacione con varios SKU.
- **Categorias** tiene una relación autorreferente para representar familias y subcategorías.
- **Lotes** identifica las partidas asociadas a un SKU y conserva referencias de recepción y, cuando corresponde, del lote del proveedor.
- **MovimientosInventario** registra eventos de inventario. El saldo se reconstruye a partir de movimientos; no se mantiene como un saldo acumulado editable.
- **TiposMovimiento** determina la naturaleza y el efecto físico del movimiento. La cantidad se registra positiva.
- **EstadosInventario** y **Ubicaciones** permiten distinguir stock físico de stock disponible.
- **Responsables** normaliza la referencia al actor que ejecuta o autoriza operaciones.
- **DetalleRecepcionCompra** y **Proveedores** se muestran como referencias de integración externa mencionadas en la hoja Relaciones; no se presentan como tablas maestras desarrolladas dentro de este libro.

## Relaciones documentadas en la hoja Relaciones

La hoja `Relaciones` contiene estas relaciones explícitas:

| Origen | Destino | Cardinalidad / regla resumida |
|---|---|---|
| Categorias.CategoriaID | Categorias.CategoriaPadreID | 1:N autorreferente |
| Categorias.CategoriaID | Productos.CategoriaID | 1:N |
| UnidadesMedida.UnidadMedidaID | Productos.UnidadMedidaID | 1:N |
| ProductosPlantas.ProductoPlantaID | Productos.ProductoPlantaID | 1:N opcional |
| Productos.SKU | Lotes.SKU | 1:N |
| Productos.SKU | MovimientosInventario.SKU | 1:N |
| UnidadesMedida.UnidadMedidaID | MovimientosInventario.UnidadMedidaID | 1:N |
| EstadosInventario.EstadoInventarioID | MovimientosInventario.EstadoInventarioID | 1:N |
| Ubicaciones.UbicacionID | MovimientosInventario.UbicacionID | 1:N |
| TiposMovimiento.TipoMovimientoID | MovimientosInventario.TipoMovimientoID | 1:N |
| Lotes.LoteID | MovimientosInventario.LoteID | 1:N |
| DetalleRecepcionCompra.DetalleRecepcionID | MovimientosInventario.ReferenciaID | 1:1 por tipo/origen; referencia idempotente para MOV-001 |
| Proveedores.ProveedorID | Lotes.ProveedorID | 1:N externo |
| Responsables.ResponsableID | MovimientosInventario.ResponsableID | 1:N opcional; obligatorio para MOV-011 |
| Responsables.ResponsableID | IncidenciasInventario.ResponsableID | 1:N opcional |

La hoja contiene 15 filas de relación explícita. El modelo también contempla campos de autorreferencia en movimientos pareados (por ejemplo, transferencias y reclasificaciones); esa regla se documenta en el diccionario y las reglas de negocio, pero no aparece como fila independiente en esta hoja de relaciones. El diagrama representa esa referencia como atributo `MovimientoRelacionadoID`, sin inventar una cardinalidad adicional.

## Reglas estructurales importantes

1. SKU único por presentación comercial.
2. Claves foráneas deben apuntar a registros existentes.
3. Unidad de movimiento coherente con la unidad de inventario del SKU.
4. Cantidades positivas; el sentido se deriva del tipo de movimiento.
5. Transferencias y reclasificaciones usan movimientos relacionados y deben conservar el efecto físico neto.
6. La disponibilidad depende de la combinación de estado y ubicación.
7. Los saldos se reconstruyen desde el libro de movimientos y una fecha de corte.

## Límites de esta representación

- El ERD es una representación visual del diseño documentado, no un diagrama exportado desde un motor SQL.
- Proveedores y DetalleRecepcionCompra son referencias externas de integración descritas en el modelo; no se afirma que sus tablas estén implementadas en este libro.
- No incorpora entidades propuestas posteriormente para costos/valorización si no forman parte de las relaciones aprobadas de v1.5.
- Las cardinalidades se han mantenido según la hoja Relaciones. El diagrama no sustituye el diccionario de datos ni las reglas completas.

## Fuente y control de cambios

Derivado de `Modelo_de_Datos_Aprobado_v1.5.xlsx`, especialmente las hojas `Relaciones`, `DiccionarioDatos`, `ReglasNegocio` y `CasosPrueba`. Toda modificación debe gestionarse como nueva versión controlada del modelo.
