"""Demostración pública con datos sintéticos. Ejecutar desde AI_Agents/."""
import argparse
from datetime import date, datetime, timedelta
from decimal import Decimal
import json

from oc009_decision import compras


def cantidad(valor):
    resultado = Decimal(valor)
    if not resultado.is_finite() or resultado < 0:
        raise argparse.ArgumentTypeError("La cantidad debe ser finita y no negativa")
    return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disponible", type=cantidad, default=Decimal("115.52"))
    parser.add_argument("--seguridad", type=cantidad, default=Decimal("15"))
    parser.add_argument("--pedido", type=cantidad, default=Decimal("120"))
    args = parser.parse_args()
    corte = date(2026, 11, 30)
    resultado = compras(
        {"disponible": args.disponible, "seguridad": args.seguridad},
        {"pedidos_activos": []},
        args.pedido,
        (corte + timedelta(days=1)).isoformat(),
        {"Fecha prometida vigente": datetime(2026, 11, 24)},
        corte,
    )
    print(json.dumps(resultado, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
