from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "data.json"

USUARIO_ACTUAL = {
    "iniciales": "LM",
    "nombre": "Laura M.",
    "rol": "Responsable de planificación",
}

NAVEGACION = [
    {"href": "/dashboard", "label": "▦ Dashboard", "active": True},
    {"href": "/demanda", "label": "▧ Demanda proyectada", "active": False},
    {"href": "/capacidad", "label": "▥ Capacidad vs. demanda", "active": False},
    {"href": "/precision", "label": "◎ Precisión del modelo", "active": False},
    {"href": "/carga-datos", "label": "☁ Carga de datos", "active": False},
    {"href": "/reportes", "label": "◕ Reportes", "active": False},
]

BALANCE_INICIAL = [
    {
        "especialidad": "Medicina General",
        "sede": "Sur",
        "demanda": 1900,
        "capacidad": 1700,
        "balance": "-200",
        "ocupacion": "112%",
        "estado": "Saturación",
        "clase": "danger",
    },
    {
        "especialidad": "Cardiología",
        "sede": "Central",
        "demanda": 1340,
        "capacidad": 1100,
        "balance": "-240",
        "ocupacion": "122%",
        "estado": "Saturación",
        "clase": "danger",
    },
    {
        "especialidad": "Pediatría",
        "sede": "Norte",
        "demanda": 1200,
        "capacidad": 1300,
        "balance": "+100",
        "ocupacion": "92%",
        "estado": "Atención",
        "clase": "warning",
    },
    {
        "especialidad": "Dermatología",
        "sede": "Sur",
        "demanda": 590,
        "capacidad": 900,
        "balance": "+310",
        "ocupacion": "66%",
        "estado": "Atención",
        "clase": "warning",
    },
    {
        "especialidad": "Traumatología",
        "sede": "Norte",
        "demanda": 1450,
        "capacidad": 1200,
        "balance": "-250",
        "ocupacion": "121%",
        "estado": "Saturación",
        "clase": "danger",
    },
]


def formato_miles(valor: int | float) -> str:
    return f"{int(round(valor)):,}".replace(",", ".")


def cargar_data_json() -> dict[str, Any]:
    if not DATA_PATH.exists():
        return {}
    try:
        with DATA_PATH.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def construir_estado(
    sede: str = "Todas",
    especialidad: str = "Todas",
    periodo: str = "4 semanas",
) -> dict[str, Any]:
    raw = cargar_data_json()
    tiene_backtest = bool(raw.get("backtest_26w"))
    estado_backtest = "disponible" if tiene_backtest else "pendiente_backtest"

    filas = [
        item
        for item in BALANCE_INICIAL
        if (sede == "Todas" or item["sede"] == sede)
        and (especialidad == "Todas" or item["especialidad"] == especialidad)
    ]

    total_dem = sum(x["demanda"] for x in filas) if filas else 6480
    total_cap = sum(x["capacidad"] for x in filas) if filas else 6200
    ocup_pct = round((total_dem / total_cap) * 100, 1) if total_cap else 0.0
    precision_26w = (
        raw.get("kpis_pagina_1", {}).get("precision_26w_pct")
        if tiene_backtest
        else None
    )

    contrato_json = {
        "meta": {
            "as_of_date": raw.get("meta", {}).get("as_of_date", "2026-12-31"),
            "estado_fuente_backtest": estado_backtest,
            "filtros": {
                "sede": sede,
                "especialidad": especialidad,
                "periodo": periodo,
            },
        },
        "kpis_pagina_1": {
            "demanda_proyectada_7d": total_dem,
            "capacidad_disponible_7d": total_cap,
            "ocupacion_esperada_pct": ocup_pct,
            "alertas_activas_count": sum(
                1 for x in filas if x["demanda"] > x["capacidad"]
            ),
            "precision_26w_pct": precision_26w,
        },
        "historial_decisiones": raw.get("historial_decisiones", []),
    }

    return {
        "usuario": USUARIO_ACTUAL,
        "navegacion": NAVEGACION,
        "filtros": {
            "sede": sede,
            "especialidad": especialidad,
            "periodo": periodo,
        },
        "kpis": {
            "demanda_7d": formato_miles(total_dem),
            "capacidad_7d": formato_miles(total_cap),
            "ocupacion_pct": f"{ocup_pct:.0f}%",
            "alertas_activas": contrato_json["kpis_pagina_1"]["alertas_activas_count"],
            "precision_26w": "N/D" if precision_26w is None else f"{precision_26w}%",
            "precision_sub": f"Estado: {estado_backtest}",
        },
        "filas": filas,
        "contrato_json": contrato_json,
    }


@app.route("/")
@app.route("/dashboard")
def dashboard():
    sede = request.args.get("sede", "Todas")
    especialidad = request.args.get("especialidad", "Todas")
    periodo = request.args.get("periodo", "4 semanas")
    estado = construir_estado(sede, especialidad, periodo)
    return render_template("dashboard.html", **estado)


@app.route("/api/dashboard")
def api_dashboard():
    sede = request.args.get("sede", "Todas")
    especialidad = request.args.get("especialidad", "Todas")
    periodo = request.args.get("periodo", "4 semanas")
    estado = construir_estado(sede, especialidad, periodo)
    return jsonify(estado["contrato_json"])


if __name__ == "__main__":
    app.run(debug=True, port=5000)
    