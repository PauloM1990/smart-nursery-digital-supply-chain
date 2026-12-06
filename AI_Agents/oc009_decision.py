"""Prueba de decisión de OC-009 al corte de noviembre, con escenarios en memoria."""
import argparse
from datetime import date, timedelta
from decimal import Decimal
import json
from pathlib import Path
from openpyxl import load_workbook

D = lambda value: Decimal(str(value))

def records(book, sheet):
    rows = book[sheet].iter_rows(min_row=4, min_col=2, values_only=True)
    headers = next(rows)
    return [dict(zip(headers, row)) for row in rows if row[0] is not None]

def inventario(book, sku, unit):
    positions = [r for r in records(book, 'Inventario') if r['SKU'] == sku]
    if not positions or any(r['Unidad'] != unit for r in positions):
        raise ValueError('Revisar posiciones y unidades del SKU')
    available = sum(D(r['Disponible final']) for r in positions)
    counts = [r['Fecha'].date() for r in records(book, 'Conteos físicos') if r['SKU'] == sku]
    safety, = [D(r['Stock seguridad']) for r in records(book,'Maestro SKU') if r['SKU'] == sku]
    return {'disponible':available,'seguridad':safety,'ubicaciones':[r['Ubicación ID'] for r in positions],
            'ultimo_conteo':max(counts).isoformat() if counts else None}

def distribucion(book, sku):
    active = [r for r in records(book,'Pedidos web') if r['SKU']==sku and r['Estado pedido']=='Pendiente de despacho']
    return {'pedidos_activos':[r['Pedido único'] for r in active],
            'cantidad_ya_reservada':sum((D(r['Reserva activa']) for r in active),Decimal(0))}

def compras(stock, pedidos, demanda_adicional, compromiso, oc, corte):
    libre = stock['disponible'] - demanda_adicional
    # El disponible del inventario ya descuenta las reservas de los pedidos existentes.
    if libre < 0:
        action = 'Priorizar recuento y confirmar entrega parcial o alternativa antes de comprometer el despacho'
    elif libre <= stock['seguridad']:
        action = 'Verificar saldo y pedir fecha firme al proveedor antes de llegar al mínimo'
    else:
        action = 'Solicitar nueva fecha al proveedor en el seguimiento ordinario'
    return {'demanda_adicional':demanda_adicional,'compromiso_adicional':compromiso,
            'pedidos_existentes':pedidos['pedidos_activos'],'saldo_proyectado':libre,'faltante':max(-libre,0),
            'dias_atraso':(corte-oc['Fecha prometida vigente'].date()).days,'accion_supervisada':action}

def main(path):
    book=load_workbook(path,read_only=True,data_only=True)
    try:
        corte=max(r['Fecha'].date() for r in records(book,'Resumen diario'))
        oc,=[r for r in records(book,'Órdenes de compra') if r['OC']=='OC-009']
        assert corte==date(2026,11,30) and oc['Pendiente activo']>0 and oc['Fecha prometida vigente'].date()<corte
        stock=inventario(book,oc['SKU'],oc['Unidad'])
        web=distribucion(book,oc['SKU'])
        scenarios=[compras(stock,web,q,(corte+timedelta(days=1)).isoformat() if q else None,oc,corte)
                   for q in map(D,[0,1,110,120])]
        assert stock['disponible']==D('115.52') and stock['seguridad']==15 and not web['pedidos_activos']
        assert scenarios[0]['accion_supervisada']==scenarios[1]['accion_supervisada']
        assert len({s['accion_supervisada'] for s in scenarios})==3 and scenarios[-1]['faltante']==D('4.48')
        return {'resultado':'PASS','corte':str(corte),'orden':oc['OC'],'sku':oc['SKU'],'unidad':oc['Unidad'],
                'pendiente_oc':oc['Pendiente activo'],'inventario':stock,'distribucion':web,'escenarios':scenarios}
    finally:
        book.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('libro',type=Path)
    args=parser.parse_args()
    print(json.dumps(main(args.libro),ensure_ascii=False,indent=2,default=str))
