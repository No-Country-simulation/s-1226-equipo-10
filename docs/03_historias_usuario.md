# Backlog Funcional: Épicas e Historias de Usuario

**Proyecto:** Health Demand  
**Usuario Principal:** Responsable de Planificación Operativa de Centros Médicos  
**Responsable:** Gabriela Moran (Functional Analyst)

------

## Épica 1: Calidad e Integridad de Datos Base
### HU-01: Auditoría y consolidación de tablas limpias
* **Como** analista de datos y responsable de planificación,  
* **Quiero** disponer de las tablas dimensionales, transaccionales y agregadas auditadas sin valores nulos, duplicados ni inconsistencias de fechas,  
* **Para** garantizar que todos los indicadores históricos y proyecciones se calculen sobre una única fuente confiable.

**Criterios de Aceptación:**
* **Dado** el conjunto de archivos originales en `data/raw/`,  
* **Cuando** se ejecuten las reglas de validación de calidad,  
* **Entonces** todas las tablas en `data/clean/` deben tener `0` duplicados de clave primaria, `100%` de integridad referencial entre hechos y dimensiones, `fecha_solicitud <= fecha_turno` en todos los registros y cuadre exacto entre `turnos_asignados` y la suma de estados (`Atendido + Cancelado + Ausente + Reprogramado`).

------

## Épica 2: Análisis Histórico, Estacionalidad y Pérdida de Turnos
### HU-02: Identificación de patrones históricos y horarios pico
* **Como** responsable de planificación operativa,  
* **Quiero** visualizar la demanda histórica y la tasa de ocupación filtradas por sede, especialidad, día de la semana y franja horaria,  
* **Para** detectar qué especialidades presentan crecimiento sostenido y en qué horarios se concentran los picos recurrentes.

**Criterios de Aceptación:**
* **Dado** el historial consolidado en el tablero BI,  
* **Cuando** seleccione una sede (`SED-01`, `SED-02` o `SED-03`) y una especialidad,  
* **Entonces** el sistema debe mostrar la evolución mensual de `demanda_solicitada`, un mapa de calor por día y `franja_horaria`, y destacar la `demanda_insatisfecha` acumulada.

### HU-03: Análisis de cancelaciones, ausentismo y días de anticipación
* **Como** responsable de planificación operativa,  
* **Quiero** conocer las tasas de cancelación, ausentismo (`No-Show`) y reprogramación según el tipo de atención y los días de anticipación de la reserva,  
* **Para** definir políticas de sobreturnos controlados y recordatorios en los segmentos con mayor pérdida de capacidad.

**Criterios de Aceptación:**
* **Dado** el registro transaccional de turnos,  
* **Cuando** consulte la vista de pérdida de turnos,  
* **Entonces** el tablero debe exibir la `tasa_cancelacion_ausencia` desglosada por `tipo_atencion` (`Control`, `Primera vez`, `Preventivo`, `Urgencia menor`) y tramos de `dias_anticipacion`, exponiendo el factor de ajuste requerido para cada especialidad.

------

## Épica 3: Proyección de Demanda y Dimensionamiento de Recursos
### HU-04: Consulta de demanda proyectada a 14–30 días
* **Como** responsable de planificación operativa,  
* **Quiero** visualizar la demanda esperada de turnos para los próximos 14 a 30 días comparada contra la capacidad instalada actual,  
* **Para** anticipar desbalances antes de que se abran o saturen las agendas.

**Criterios de Aceptación:**
* **Dado** el dataset de proyección `pred_demanda_futura.csv` cargado en el modelo BI,  
* **Cuando** filtre por ventana futura (`14 días` o `30 días`), sede y especialidad,  
* **Entonces** el sistema debe mostrar la `demanda_proyectada`, la `capacidad_disponible`, la `brecha_turnos` y la `ocupacion_esperada` por cada bloque diario y franja horaria.

### HU-05: Cálculo de capacidad requerida sugerida (Turnos y Horas Médicas)
* **Como** responsable de planificación operativa,  
* **Quiero** obtener la recomendación cuantitativa de turnos a ofertar y horas médicas necesarias ajustadas por la tasa histórica de inasistencia,  
* **Para** decidir con precisión cuántos profesionales o consultorios debo agregar o redistribuir.

**Criterios de Aceptación:**
* **Dado** un bloque futuro con demanda proyectada conocida,  
* **Cuando** consulte la tabla de planificación de recursos,  
* **Entonces** el sistema debe calcular `capacidad_requerida_sugerida = REDONDEAR.MAS(demanda_proyectada / (1 - tasa_inasistencia_est))` y convertir ese volumen a `horas_medicas_requeridas` multiplicando por `duracion_promedio_min / 60`.

------

## Épica 4: Alertas Preventivas y Tablero Ejecutivo
### HU-06: Semáforo visual de riesgo de saturación y baja utilización
* **Como** responsable de planificación operativa,  
* **Quiero** identificar mediante alertas visuales inmediatas qué sedes, especialidades y horarios presentan riesgo de saturación o baja utilización,  
* **Para** priorizar mis decisiones operativas sin revisar tablas extensas manualmente.

**Criterios de Aceptación:**
* **Dado** el cálculo de `ocupacion_esperada` en el tablero,  
* **Cuando** el valor sea `>= 95%`, debe mostrarse en **Rojo (`Riesgo de Saturación`)**; cuando esté entre `60%` y `< 95%`, en **Verde (`Equilibrado`)**; y cuando sea `< 60%`, en **Amarillo (`Baja Utilización`)**, permitiendo filtrar directamente por estado de alerta.

### HU-07: Validación de usabilidad y recorrido ejecutivo (Criterio de Éxito)
* **Como** usuario de negocio en la presentación ejecutiva,  
* **Quiero** navegar entre las 4 vistas del tablero con filtros globales sincronizados y claridad visual aprobada en el prototipo UX/UI,  
* **Para** pasar de un diagnóstico histórico a una decisión concreta de reasignación de capacidad en menos de un minuto.

**Criterios de Aceptación:**
* **Dado** el tablero publicado en su versión final,  
* **Cuando** se aplique cualquier combinación de filtros globales (`Sede`, `Especialidad`, `Franja Horaria`, `Fecha`),  
* **Entonces** todos los visuales deben actualizarse sin errores de cálculo y respetar la jerarquía visual y paleta definidas en Figma.
