# Diccionario de Datos y Contrato de Predicción

**Proyecto:** Health Demand  
**Modelo de Datos:** Esquema Estrella (3 Dimensiones + 1 Tabla de Hechos + 1 Tabla Agregada + 1 Tabla de Proyección)

------

## 1. Tablas Dimensionales

### 1.1 `dim_sedes.csv` (Maestro de Centros Médicos)
* **Granularidad:** 1 fila por sede (3 registros).
* **Clave Primaria (PK):** `sede_id`

| Columna | Tipo de Dato | Obligatorio | Descripción / Valores Permitidos |
| :--- | :--- | :--- | :--- |
| `sede_id` | `STRING` (PK) | Sí | Identificador único de sede (`SED-01`, `SED-02`, `SED-03`). |
| `nombre_sede` | `STRING` | Sí | Nombre comercial (`Sede Central`, `Sede Norte`, `Sede Sur`). |
| `consultorios_activos` | `INTEGER` | Sí | Cantidad de consultorios habilitados (`12`, `8`, `6` — Total: `26`). |

------

### 1.2 `dim_especialidades.csv` (Maestro de Especialidades Médicas)
* **Granularidad:** 1 fila por especialidad (5 registros).
* **Clave Primaria (PK):** `especialidad_id`

| Columna | Tipo de Dato | Obligatorio | Descripción / Valores Permitidos |
| :--- | :--- | :--- | :--- |
| `especialidad_id` | `STRING` (PK) | Sí | Código de especialidad (`ESP-MGE`, `ESP-CAR`, `ESP-PED`, `ESP-DER`, `ESP-TRA`). |
| `nombre_especialidad` | `STRING` | Sí | `Medicina General`, `Cardiología`, `Pediatría`, `Dermatología`, `Traumatología`. |
| `duracion_promedio_min` | `INTEGER` | Sí | Duración estándar de consulta en minutos (`20`, `30`, `25`, `20`, `25`). |

---

### 1.3 `dim_profesionales.csv` (Maestro de Staff Médico)
* **Granularidad:** 1 fila por profesional (30 registros; 6 por especialidad).
* **Clave Primaria (PK):** `profesional_id`

| Columna | Tipo de Dato | Obligatorio | Descripción / Valores Permitidos |
| :--- | :--- | :--- | :--- |
| `profesional_id` | `STRING` (PK) | Sí | Identificador único de médico (`PRO-001` a `PRO-030`). |
| `especialidad_id` | `STRING` (FK) | Sí | Referencia a `dim_especialidades.especialidad_id`. |

------

## 2. Tablas de Hechos y Agregación Histórica

### 2.1 `fact_turnos_historicos.csv` (Detalle Transaccional de Citas)
* **Granularidad:** 1 fila por turno solicitado (`turno_id`).
* **Uso principal:** Análisis de cancelaciones, ausentismo (`No-Show`), reprogramaciones, tipo de atención y días de anticipación.

| Columna | Tipo de Dato | Obligatorio | Descripción / Reglas de Validación |
| :--- | :--- | :--- | :--- |
| `turno_id` | `STRING` (PK) | Sí | Identificador único del turno (ej. `TRN-0000001`). |
| `sede_id` | `STRING` (FK) | Sí | Referencia válida a `dim_sedes.sede_id`. |
| `especialidad_id` | `STRING` (FK) | Sí | Referencia válida a `dim_especialidades.especialidad_id`. |
| `profesional_id` | `STRING` (FK) | Sí | Referencia válida a `dim_profesionales.profesional_id`. |
| `fecha_solicitud` | `DATE` | Sí | Fecha de reserva (`YYYY-MM-DD`). Debe cumplir `fecha_solicitud <= fecha_turno`. |
| `fecha_turno` | `DATE` | Sí | Fecha programada de atención (`YYYY-MM-DD`). |
| `dia_semana` | `STRING` | Sí | Día de la semana en español (`Lunes` a `Domingo`). |
| `franja_horaria` | `STRING` | Sí | Bloque horario (`07:00-10:00`, `10:00-13:00`, `13:00-16:00`, `16:00-20:00`). |
| `tipo_atencion` | `STRING` | Sí | Clasificación (`Control`, `Primera vez`, `Preventivo`, `Urgencia menor`). |
| `turnos_disponibles_slot` | `INTEGER` | Sí | Capacidad habilitada en ese bloque horario (`> 0`). |
| `estado_turno` | `STRING` | Sí | Estado final (`Atendido`, `Cancelado`, `Ausente (No-Show)`, `Reprogramado`). |
| `dias_anticipacion` | `INTEGER` | Sí | Diferencia exacta en días entre `fecha_turno` y `fecha_solicitud` (`>= 0`). |

------

### 2.2 `agg_demanda_capacidad_diaria.csv` (Serie Agregada Operativa)
* **Granularidad:** Bloque operativo único por `(fecha_turno, sede_id, especialidad_id, franja_horaria)`.
* **Uso principal:** Cálculo de ocupación sin doble conteo de capacidad y entrenamiento de modelos de series temporales.

| Columna | Tipo de Dato | Obligatorio | Descripción / Reglas de Validación |
| :--- | :--- | :--- | :--- |
| `fecha_turno` | `DATE` (PK) | Sí | Fecha del bloque operativo (`YYYY-MM-DD`). |
| `sede_id` | `STRING` (PK/FK) | Sí | Referencia a `dim_sedes.sede_id`. |
| `especialidad_id` | `STRING` (PK/FK) | Sí | Referencia a `dim_especialidades.especialidad_id`. |
| `franja_horaria` | `STRING` (PK) | Sí | Bloque horario (`07:00-10:00`, `10:00-13:00`, `13:00-16:00`, `16:00-20:00`). |
| `capacidad_disponible` | `INTEGER` | Sí | Total de turnos ofertados en el bloque (`> 0`). |
| `demanda_solicitada` | `INTEGER` | Sí | Total de turnos demandados (incluye turnos sin cupo). |
| `turnos_asignados` | `INTEGER` | Sí | Turnos efectivamente agendados (hasta 120% de `capacidad_disponible`). |
| `turnos_atendidos` | `INTEGER` | Sí | Pacientes atendidos. |
| `turnos_cancelados` | `INTEGER` | Sí | Turnos cancelados previamente. |
| `turnos_ausentes` | `INTEGER` | Sí | Pacientes ausentes sin aviso (*No-Show*). |
| `turnos_reprogramados` | `INTEGER` | Sí | Turnos movidos a otra fecha/horario. |
| `tasa_ocupacion` | `FLOAT` | Sí | `turnos_asignados / capacidad_disponible` (rango `0.00` a `1.20`). |
| `tasa_cancelacion_ausencia` | `FLOAT` | Sí | `(turnos_cancelados + turnos_ausentes) / turnos_asignados` (rango `0.00` a `1.00`). |

------

## 3. Contrato de Salida del Pronóstico (`data/predictions/pred_demanda_futura.csv`)
Estructura obligatoria que deberá generar la etapa de proyección (horizonte 14 a 30 días) para alimentar el Dashboard BI:

| Columna | Tipo de Dato | Descripción / Fórmula |
| :--- | :--- | :--- |
| `fecha_proyectada` | `DATE` | Fecha futura estimada (`YYYY-MM-DD`). |
| `sede_id` | `STRING` (FK) | Referencia a `dim_sedes.sede_id`. |
| `especialidad_id` | `STRING` (FK) | Referencia a `dim_especialidades.especialidad_id`. |
| `franja_horaria` | `STRING` | Bloque horario (`07:00-10:00`, `10:00-13:00`, `13:00-16:00`, `16:00-20:00`). |
| `capacidad_disponible` | `INTEGER` | Capacidad base planificada para ese día/bloque. |
| `demanda_proyectada` | `INTEGER` | Demanda solicitada estimada por el modelo (redondeada a entero). |
| `ocupacion_esperada` | `FLOAT` | `demanda_proyectada / capacidad_disponible`. |
| `brecha_turnos` | `INTEGER` | `demanda_proyectada - capacidad_disponible`. |
| `tasa_inasistencia_est` | `FLOAT` | Factor histórico de cancelación + ausentismo aplicable al bloque. |
| `capacidad_requerida_sugerida` | `INTEGER` | `CEIL(demanda_proyectada / (1 - tasa_inasistencia_est))`. |
| `horas_medicas_requeridas` | `FLOAT` | `(capacidad_requerida_sugerida * duracion_promedio_min) / 60`. |
| `estado_alerta` | `STRING` | `Riesgo de Saturación` (`>= 0.95`), `Equilibrado` (`0.60 - 0.94`), `Baja Utilización` (`< 0.60`). |
