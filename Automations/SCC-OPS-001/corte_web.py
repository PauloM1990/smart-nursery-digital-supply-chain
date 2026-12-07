"""Demostración reproducible del cierre web con entradas sintéticas."""
import argparse
from contextlib import closing
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import sqlite3
from pathlib import Path
from zoneinfo import ZoneInfo

SANTIAGO = ZoneInfo("America/Santiago")


def instant(value):
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("La hora de origen y de sincronización debe incluir un offset")
    return parsed.astimezone(timezone.utc)

def cutoff(day, rows, observed_at, previous=None):
    start = datetime.combine(day, time.min, SANTIAGO)
    end = datetime.combine(day + timedelta(days=1), time.min, SANTIAGO)
    observed = instant(observed_at)
    if previous is not None and (
        previous["date"] != day.isoformat() or observed < instant(previous["observed_at"])
    ):
        raise ValueError("La revisión debe corresponder al mismo día y a una observación posterior")
    first_run = datetime.combine(end.date(), time(0, 30), SANTIAGO)
    if observed < first_run:
        raise ValueError("Todavía no corresponde ejecutar el cierre de este día")
    visible = {}
    for row in rows:
        order_id = row["order_id"]
        if not isinstance(order_id, str) or not order_id.strip():
            raise ValueError("Se requiere un identificador de pedido")
        sold, synced = instant(row["ordered_at"]), instant(row["synced_at"])
        if synced < sold:
            raise ValueError("La sincronización no puede ser anterior a la venta")
        if synced > observed or not start <= sold < end:
            continue
        if order_id in visible and visible[order_id] != sold:
            raise ValueError("El mismo pedido tiene dos horas de origen")
        visible[order_id] = sold
    orders = sorted(visible)
    prior = set(previous["orders"]) if previous else set()
    if prior - visible.keys():
        raise ValueError("La revisión debe conservar los pedidos del cierre anterior")
    if previous and prior == visible.keys():
        return {**previous, "reused": True}
    facts = {"date": day.isoformat(), "orders": orders}
    digest = sha256(json.dumps(facts, separators=(",", ":"), sort_keys=True).encode()).hexdigest()
    return {
        **facts, "observed_at": observed_at, "revision": previous["revision"] + 1 if previous else 1,
        "result_sha256": digest, "previous_sha256": previous["result_sha256"] if previous else None,
        "late_orders": sorted(visible.keys() - prior) if previous else [],
        "stock_movements": 0, "reused": False,
    }

def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def record_cutoff(database, day, rows, observed_at):
    result = cutoff(day, rows, observed_at)
    visible_ids = set(result["orders"])
    observed = instant(observed_at)
    lines = {
        json_text(row) for row in rows
        if row["order_id"] in visible_ids and instant(row["synced_at"]) <= observed
    }
    result["order_lines"] = [json.loads(line) for line in sorted(lines)]
    facts = {key: result[key] for key in ("date", "orders", "order_lines")}
    result["result_sha256"] = sha256(json_text(facts).encode()).hexdigest()
    with closing(sqlite3.connect(database, timeout=10)) as connection, connection:
        connection.execute("BEGIN IMMEDIATE")
        connection.execute("""
            CREATE TABLE IF NOT EXISTS web_close_history (
                close_date TEXT NOT NULL,
                revision INTEGER NOT NULL,
                payload_json TEXT NOT NULL,
                PRIMARY KEY (close_date, revision)
            )
        """)
        stored = connection.execute(
            "SELECT payload_json FROM web_close_history WHERE close_date = ? ORDER BY revision DESC LIMIT 1",
            (day.isoformat(),),
        ).fetchone()
        if stored is not None:
            previous = json.loads(stored[0])
            if observed < instant(previous["observed_at"]):
                raise ValueError("Ya existe una observación posterior para este día")
            prior_ids = set(previous["orders"])
            if prior_ids - visible_ids:
                raise ValueError("La revisión debe conservar los pedidos anteriores. Usa el estado Cancelado cuando corresponda")
            if result["result_sha256"] == previous["result_sha256"]:
                return {**previous, "reused": True}
            result.update(revision=previous["revision"] + 1, previous_sha256=previous["result_sha256"],
                          late_orders=sorted(visible_ids - prior_ids))
        connection.execute("INSERT INTO web_close_history VALUES (?, ?, ?)",
                           (day.isoformat(), result["revision"], json_text(result)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, required=True, help="SQLite de demostración")
    parser.add_argument("--observed-at", default="2026-12-08T00:30:00-03:00")
    parser.add_argument("--serve", action="store_true", help="Atender al workflow local en el puerto 8768")
    args = parser.parse_args()
    fixture = Path(__file__).with_name("pedidos-sinteticos.json")
    if args.database.resolve() == fixture.resolve():
        parser.error("La base de demostración debe ser un archivo distinto del ejemplo JSON")
    rows = json.loads(fixture.read_text(encoding="utf-8"))
    day = date(2026, 12, 7)

    def execute():
        return record_cutoff(args.database, day, rows, args.observed_at)

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != "/v1/corte-web-piloto":
                self.send_error(404)
                return
            try:
                body = json_text(execute()).encode()
            except ValueError as error:
                self.send_error(422, explain=str(error))
                return
            except sqlite3.Error:
                self.send_error(503, explain="No se pudo abrir el historial de prueba")
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    if args.serve:
        with ThreadingHTTPServer(("127.0.0.1", 8768), Handler) as server:
            print("Corte sintético disponible en http://127.0.0.1:8768/v1/corte-web-piloto", flush=True)
            server.serve_forever()
    else:
        print(json.dumps(execute(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
