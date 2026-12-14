# Notebooks — Auditoría de calidad de datos, EDA y modelo de pronóstico
# HealthDemand — Validación, Limpieza, EDA y Modelado Predictivo

## 1. Propósito del Proyecto
**HealthDemand** busca apoyar la planificación de capacidad y recursos médicos mediante el análisis histórico de demanda, ocupación y comportamiento de turnos (atenciones, cancelaciones, ausencias y reprogramaciones) a lo largo del período operativo comprendido entre el **1 de junio de 2025 y el 30 de noviembre de 2026** (548 días).

Este repositorio documenta el flujo de trabajo para garantizar que todo el equipo parta de una base de datos íntegra, estandarizada y reconciliada antes de avanzar en el Análisis Exploratorio de Datos (EDA) y el modelado predictivo.

---

## 2. Cobertura y Estructura de los Datos
El modelo de datos contempla catálogos dimensionales, una tabla transaccional de turnos históricos y una tabla agregada diaria:

* **Dimensiones:**
  * `dim_sedes_clean.csv`: 3 sedes (`SED-01` a `SED-03`, 26 consultorios en total).
  * `dim_especialidades_clean.csv`: 5 especialidades (`ESP-CAR`, `ESP-DER`, `ESP-MGE`, `ESP-PED`, `ESP-TRA`).
  * `dim_profesionales_clean.csv`: 30 profesionales (`PRO-001` a `PRO-030`).
* **Tablas de hechos y agregación:**
  * `fact_turnos_historicos_clean.csv`: 260,260 registros a nivel de turno individual (`turno_id`).
  * `agg_demanda_capacidad_diaria_clean.csv`: 28,614 registros diarios agregados por fecha, sede, especialidad y franja horaria (incluye la columna auxiliar `es_sobreturno` para marcar casos donde `tasa_ocupacion > 1.0`).

---

## 3. Validaciones de Calidad y Reconciliación Realizadas
Antes de pasar a análisis y modelado, se verificaron los siguientes puntos:

* **Nulos y duplicados:** 0 valores nulos y 0 duplicados exactos en las tablas validades.
* **Integridad y coherencia temporal:** llaves consistentes entre tablas y cobertura de 548 días (`2025-06-01` a `2026-11-30`).
* **Reconciliación `fact_turnos_historicos` vs. `agg_demanda_capacidad_diaria`:**
  * 0 filas con discrepancia entre la suma de estados (`Atendido`, `Cancelado`, `Ausente`, `Reprogramado`) y `turnos_asignados` en la tabla diaria.
  * 0 diferencia máxima en el desglose por estado entre la tabla detallada y la agregada.
  * Diferencia máxima de `0.000045` entre `tasa_ocupacion` y `turnos_asignados / capacidad_disponible`, atribuible a redondeo decimal.
* **Sobreturnos operativos:** los registros con `tasa_ocupacion > 1.0` se conservan como parte de la operación real y se identifican mediante `es_sobreturno`.

---

## 4. Criterio de Trabajo para el Equipo
* **Fuente de trabajo:** se recomienda utilizar los archivos limpios (`*_clean.csv`) y revisar el *notebook* de validación y limpieza subido a este repositorio para mantener criterios homogéneos en el cálculo de métricas y tasas.
* **Orden temporal:** las tablas de hechos se ordenan cronológicamente por fecha para evitar filtración de información futura (*data leakage*) en etapas posteriores.

---
