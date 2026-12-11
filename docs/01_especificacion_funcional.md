# Especificación Funcional, Reglas de Negocio y Catálogo de KPIs

**Proyecto:** Health Demand — Sistema de Predicción y Gestión de Demanda de Turnos  
**Versión:** 1.0  
**Responsable:** Gabriela Moran (Functional Analyst)

------

## 1. Alcance Funcional del MVP
El sistema está orientado al **Responsable de Planificación Operativa** de la red de centros médicos. Para maximizar el impacto analítico en el horizonte de 5 semanas, el MVP contempla:
* **Incluido:** Consolidación histórica auditada (3 sedes, 5 especialidades, 30 profesionales, 4 franjas horarias), análisis de patrones y ausentismo, proyección de demanda futura (14 a 30 días), cálculo automático de capacidad requerida, alertas preventivas por bloque operativo y tablero interactivo de decisión.
* **Excluido:** Desarrollo de portal web transaccional de reserva de pacientes, autenticación de usuarios finales e integración con historias clínicas electrónicas.

------

## 2. Reglas de Negocio Obligatorias
Todo procesamiento en Python y toda medida calculada en el tablero BI deben respetar estas 5 definiciones:

1. **Variable objetivo del pronóstico (`demanda_solicitada`):**  
   El modelo predictivo debe proyectar **`demanda_solicitada`** (total de pacientes que requieren turno) y **no** `turnos_asignados`. En el 27,8% de los registros históricos la demanda solicitada supera los turnos asignados; proyectar solo lo asignado ocultaría la demanda insatisfecha.
2. **Gestión de sobreturnos (Ocupación > 100%):**  
   La operación admite hasta un **20% de sobreturnos** sobre la capacidad base habilitada (`tasa_ocupacion` máxima registrada = `1.20` o `120%`). Todo bloque igual o superior al 95% (incluyendo valores > 100%) se clasifica como **Riesgo de Saturación**.
3. **Tratamiento de reprogramaciones en la tasa de pérdida:**  
   Para el cálculo de inasistencia histórica (`tasa_cancelacion_ausencia`), se consideran únicamente los turnos con estado `Cancelado` y `Ausente (No-Show)` sobre el total de `turnos_asignados`. Los turnos `Reprogramado` se monitorean como indicador complementario de fricción operativa sin duplicar la pérdida.
4. **Cobertura diferenciada los días domingo:**  
   La `Sede Norte (SED-02)` y `Sede Sur (SED-03)` no operan los domingos. Únicamente `Sede Central (SED-01)` registra actividad dominical en `Medicina General` y `Pediatría` en las primeras tres franjas (`07:00-10:00`, `10:00-13:00`, `13:00-16:00`), sin atención en la franja `16:00-20:00`.
5. **Asignación dinámica de profesionales:**  
   Los 30 profesionales (`PRO-001` a `PRO-030`, 6 por especialidad) rotan entre las 3 sedes según la programación de turnos, por lo que la capacidad física instalada se mide por los **26 consultorios activos** (`12` en Sede Central, `8` en Sede Norte, `6` en Sede Sur) y las duraciones estándar por especialidad.

------

## 3. Catálogo Estándar de KPIs y Fórmulas Operativas

| Indicador (KPI) | Fórmula Matemática Exacta | Unidad | Propósito de Negocio |
| :--- | :--- | :--- | :--- |
| **Demanda Histórica** | $\sum \text{demanda\_solicitada}$ | Turnos | Cuantificar el volumen total de solicitudes recibidas por período. |
| **Demanda Insatisfecha** | $\max(0,\; \text{demanda\_solicitada} - \text{turnos\_asignados})$ | Turnos | Medir pacientes que solicitaron atención y no obtuvieron cupo. |
| **Tasa de Ocupación** | $\frac{\text{turnos\_asignados}}{\text{capacidad\_disponible}} \times 100$ | % | Evaluar el nivel de aprovechamiento de la agenda habilitada. |
| **Tasa de Cancelación y Ausentismo** | $\frac{\text{turnos\_cancelados} + \text{turnos\_ausentes}}{\text{turnos\_asignados}} \times 100$ | % | Medir la pérdida efectiva de capacidad por bajas previas o *no-shows*. |
| **Demanda Proyectada** | $\hat{Y}_{t+h}$ (estimación del modelo por sede, especialidad y franja) | Turnos | Anticipar el volumen esperado de pacientes a 14–30 días. |
| **Ocupación Esperada** | $\frac{\text{demanda\_proyectada}}{\text{capacidad\_disponible}} \times 100$ | % | Detectar desbalances futuros antes de abrir o cerrar agendas. |
| **Brecha de Capacidad Proyectada** | $\text{demanda\_proyectada} - \text{capacidad\_disponible}$ | Turnos | Identificar déficit positivo (faltan turnos) o exceso negativo (sobran turnos). |
| **Capacidad Requerida Sugerida** | $\text{REDONDEAR.MAS}\left(\frac{\text{demanda\_proyectada}}{1 - \text{tasa\_cancelacion\_ausencia}}\right)$ | Turnos | Dimensionar la oferta real de turnos necesaria compensando la inasistencia esperada. |
| **Horas Médicas Requeridas** | $\frac{\text{capacidad\_requerida\_sugerida} \times \text{duracion\_promedio\_min}}{60}$ | Horas | Traducir la demanda proyectada en necesidad de horas de consultorio/profesional. |

------

## 4. Semáforo de Alertas Operativas

| Estado de Alerta | Condición (sobre Ocupación Esperada / Histórica) | Color Sugerido | Acción Operativa Recomendada al Planificador |
| :--- | :--- | :--- | :--- |
| **Riesgo de Saturación** *(Subnivel Crítico > 100%)* | $\ge 95\%$ | Rojo (`#DC2626`) | Habilitar sobreturnos controlados según tasa de *No-Show*, reforzar franja con profesionales adicionales o derivar demanda a otra sede. |
| **Equilibrado** | $\ge 60\%$ y $< 95\%$ | Verde (`#16A34A`) | Mantener programación actual; monitorear evolución semanal. |
| **Baja Utilización** | $< 60\%$ | Amarillo / Ámbar (`#D97706`) | Consolidar agendas, reasignar consultorios hacia especialidades con alta demanda o reducir oferta ociosa. |

------

## 5. Brief Funcional para Diseño UX/UI (Prototipo en Figma)

### Estructura de Navegación (4 Vistas del Tablero)
1. **Página 1 — Resumen Ejecutivo y Alertas Preventivas:** Tarjetas KPI superiores (Demanda Proyectada, Capacidad Disponible, Brecha Neta, Tasa de Ocupación Esperada, Tasa de Inasistencia), tabla priorizada de bloques en **Riesgo de Saturación** y **Baja Utilización**, y recomendaciones automáticas de ajuste.
2. **Página 2 — Demanda Histórica y Estacionalidad:** Evolución temporal mensual/semanal, mapa de calor por día de la semana y franja horaria, y ranking de especialidades con mayor crecimiento.
3. **Página 3 — Cancelaciones, Ausentismo y Anticipación:** Desglose de estados (`Atendido`, `Cancelado`, `Ausente`, `Reprogramado`), impacto de los `dias_anticipacion` y `tipo_atencion` sobre el *No-Show*, y efecto sobre la ocupación efectiva.
4. **Página 4 — Simulador / Planificación de Capacidad Futura (14–30 días):** Comparativa visual entre `demanda_proyectada`, `capacidad_disponible` y `capacidad_requerida_sugerida` (en turnos y horas médicas) por sede y especialidad.

### Filtros Globales Obligatorios (en todas las vistas)
* **Sede:** Todas | Sede Central (`SED-01`) | Sede Norte (`SED-02`) | Sede Sur (`SED-03`).
* **Especialidad:** Todas | Medicina General | Cardiología | Pediatría | Dermatología | Traumatología.
* **Franja Horaria:** Todas | `07:00-10:00` | `10:00-13:00` | `13:00-16:00` | `16:00-20:00`.
* **Rango de Fechas / Horizonte de Proyección:** Selector de fechas históricas y ventana futura (`Próximos 14 días` / `Próximos 30 días`).
* **Tipo de Atención** *(en vistas transaccionales)*: Todos | `Control` | `Primera vez` | `Preventivo` | `Urgencia menor`.
