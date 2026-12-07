from datetime import datetime, timezone
from decimal import Decimal
import pytest
from agents.inventory_agent.excel_adapter import SheetData, WorkbookSnapshot
from agents.inventory_agent.reconstruction import ReconstructionError, reconstruct_opening_balance
# 23:59:59 on November 17 in Santiago is 02:59:59 UTC the next day.
AS_OF = datetime(2026, 11, 18, 2, 59, 59, tzinfo=timezone.utc)
def snapshot(name, data):
    return WorkbookSnapshot(name, "same", "same", {key: SheetData(key,key,tuple(rows[0].keys()) if rows else (),tuple(rows)) for key,rows in data.items()})
def sources():
    model=snapshot("model",{"products":[{"SKU":"SKU-1","UnidadMedidaID":"UM-UN"}],"inventory_statuses":[{"EstadoInventarioID":"EST-001","EsVendible":"Sí"},{"EstadoInventarioID":"EST-004","EsVendible":"No"}],"locations":[{"UbicacionID":"UBI-002","HabilitaStockDisponible":"Sí"},{"UbicacionID":"UBI-006","HabilitaStockDisponible":"No"}],"movement_types":[{"TipoMovimientoID":"MOV-011","Naturaleza":"Entrada"}],"responsibles":[{"ResponsableID":"RESP-001"}]})
    opening=snapshot("opening",{"opening_lots":[{"LoteID":"LOT-1","SKU":"SKU-1"}],"opening_movements":[
    {"MovimientoID":"M-1","FechaHora":datetime(2026,11,17,23,59,59),"TipoMovimientoID":"MOV-011","SKU":"SKU-1","LoteID":"LOT-1","EstadoInventarioID":"EST-001","UbicacionID":"UBI-002","Cantidad":7,"EfectoStock":"Entrada","ReferenciaID":"ACTA-1","ResponsableID":"RESP-001","UnidadMedidaID":"UM-UN"},
    {"MovimientoID":"M-2","FechaHora":datetime(2026,11,17,23,59,59),"TipoMovimientoID":"MOV-011","SKU":"SKU-1","LoteID":"LOT-1","EstadoInventarioID":"EST-004","UbicacionID":"UBI-006","Cantidad":3,"EfectoStock":"Entrada","ReferenciaID":"ACTA-1","ResponsableID":"RESP-001","UnidadMedidaID":"UM-UN"}]})
    return model,opening
def test_reconstructs_physical_and_available_separately():
    model,opening=sources(); result=reconstruct_opening_balance(model,opening,AS_OF)
    assert (result.movement_count,result.position_count)==(2,2)
    assert result.physical_quantity_total==Decimal("10") and result.available_quantity_total==Decimal("7")
    assert result.positions[1].available_quantity==Decimal("0")
def test_rejects_duplicate_movement_id():
    model,opening=sources(); rows=list(opening.sheets["opening_movements"].rows); rows.append(rows[0])
    opening.sheets["opening_movements"]=SheetData("opening_movements","opening_movements",(),tuple(rows))
    with pytest.raises(ReconstructionError,match="Duplicate MovimientoID"): reconstruct_opening_balance(model,opening,AS_OF)
def test_rejects_lot_sku_mismatch():
    model,opening=sources(); opening.sheets["opening_lots"]=SheetData("opening_lots","opening_lots",(),({"LoteID":"LOT-1","SKU":"SKU-OTHER"},))
    with pytest.raises(ReconstructionError,match="belongs to another SKU"): reconstruct_opening_balance(model,opening,AS_OF)
def test_rejects_non_positive_quantity():
    model,opening=sources(); rows=list(opening.sheets["opening_movements"].rows); rows[0]={**rows[0],"Cantidad":0}
    opening.sheets["opening_movements"]=SheetData("opening_movements","opening_movements",(),tuple(rows))
    with pytest.raises(ReconstructionError,match="greater than zero"): reconstruct_opening_balance(model,opening,AS_OF)
def test_rejects_wrong_stock_effect():
    model,opening=sources(); rows=list(opening.sheets["opening_movements"].rows); rows[0]={**rows[0],"EfectoStock":"Salida"}
    opening.sheets["opening_movements"]=SheetData("opening_movements","opening_movements",(),tuple(rows))
    with pytest.raises(ReconstructionError,match="EfectoStock"): reconstruct_opening_balance(model,opening,AS_OF)
