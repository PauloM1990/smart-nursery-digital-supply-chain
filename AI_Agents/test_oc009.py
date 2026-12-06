"""Ejecutar con Python y openpyxl: python AI_Agents/test_oc009.py"""
from datetime import date, datetime
from decimal import Decimal
import unittest
from oc009_decision import compras


class PruebaDecision(unittest.TestCase):
    def test_cobertura_y_seguridad(self):
        stock = {"disponible": Decimal("115.52"), "seguridad": Decimal("15")}
        web = {"pedidos_activos": []}
        oc = {"Fecha prometida vigente": datetime(2026, 11, 24)}
        casos = [
            compras(stock, web, Decimal(q), "2026-12-01", oc, date(2026, 11, 30))
            for q in ("0", "1", "110", "120")
        ]
        self.assertEqual(casos[0]["accion_supervisada"], casos[1]["accion_supervisada"])
        self.assertEqual(len({c["accion_supervisada"] for c in casos}), 3)
        self.assertEqual(casos[2]["saldo_proyectado"], Decimal("5.52"))
        self.assertEqual(casos[3]["faltante"], Decimal("4.48"))
        self.assertEqual(casos[0]["dias_atraso"], 6)


if __name__ == "__main__":
    unittest.main()
