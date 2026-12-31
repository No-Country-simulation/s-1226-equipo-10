import json
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "data.json"


class PulseGoHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/dashboard":
            params = parse_qs(parsed.query)
            sede = params.get("sede", ["Todas"])[0]
            especialidad = params.get("especialidad", ["Todas"])[0]
            periodo = params.get("periodo", ["4 semanas"])[0]

            raw = {}
            if DATA_PATH.exists():
                try:
                    raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
                except json.JSONDecodeError:
                    raw = {}

            tiene_backtest = bool(raw.get("backtest_26w"))
            payload = {
                "meta": {
                    "as_of_date": raw.get("meta", {}).get("as_of_date", "2026-12-31"),
                    "estado_fuente_backtest": "disponible" if tiene_backtest else "pendiente_backtest",
                    "filtros": {"sede": sede, "especialidad": especialidad, "periodo": periodo},
                },
                "kpis_pagina_1": {
                    "demanda_proyectada_7d": raw.get("kpis_pagina_1", {}).get("demanda_proyectada_7d", 6480),
                    "capacidad_disponible_7d": raw.get("kpis_pagina_1", {}).get("capacidad_disponible_7d", 6200),
                    "ocupacion_esperada_pct": raw.get("kpis_pagina_1", {}).get("ocupacion_esperada_pct", 104.5),
                    "alertas_activas_count": raw.get("kpis_pagina_1", {}).get("alertas_activas_count", 5),
                    "precision_26w_pct": raw.get("kpis_pagina_1", {}).get("precision_26w_pct") if tiene_backtest else None,
                },
                "historial_decisiones": raw.get("historial_decisiones", []),
            }

            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if parsed.path in ("/", "/dashboard"):
            self.path = "/dashboard.html"

        return super().do_GET()


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 5000), PulseGoHandler)
    print("PulseGo corriendo en http://127.0.0.1:5000/dashboard")
    print("API en http://127.0.0.1:5000/api/dashboard")
    server.serve_forever()