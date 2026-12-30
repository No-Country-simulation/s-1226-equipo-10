# Design — Wireframes, guía de estilos y prototipo en Figma (Andrea Barrera y Azucena Rodriguez)
# PulseGo: documentación UX/UI en Figma

PulseGo (antes HealthDemand) predice la demanda de turnos médicos y la compara con la capacidad, para planificar antes de la saturación.

**Archivo:** [Figma del proyecto](https://www.figma.com/design/yWSLKIaGsfUQjW9MTrF9NT)

## 1. Investigación (UX)

### 01 Benchmark
Comparación con fuentes públicas: LeanTaaS iQueue, Luma Health, Meditab IMS, DrChrono y H2O.ai.
**Oportunidad (hipótesis):** mostrar demanda proyectada contra capacidad por especialidad, sede y franja.

### 02 Análisis de datos
Datos del 01/06/2025 al 30/11/2026: 260.260 turnos, 3 sedes, 5 especialidades y 30 profesionales.

- El 6,9 % de la demanda queda sin turno asignado.
- El lunes (111 % de ocupación) y la franja de 10 a 13 h concentran la presión.
- Cardiología y Traumatología se saturan a media mañana.
- La estacionalidad cambia según la especialidad.

### 03 Contexto operativo
Actores (recepción, médicos, pacientes, administración y dirección), entidades, flujo de agendamiento y módulos propuestos. Son supuestos a validar.

### 04 Guía de entrevistas
Entrevistas semiestructuradas de 45 minutos, de 5 a 8 personas y 6 perfiles, con hipótesis y bloques de preguntas.

### 05 Flujo
- **Sistema:** datos históricos → patrones → predicción → comparación con capacidad → alertas → planificación.
- **Usuario:** ingresa → filtra → ve la demanda → detecta desbalances → revisa la alerta → evalúa → decide → da seguimiento.

### 06 User journey
Proto-persona: responsable de planificación. Etapas: anticipar, consultar, analizar, decidir, ejecutar y evaluar.

### 07 Customer journey
Cliente: red de centros médicos. Etapas: descubrimiento, evaluación, piloto, implementación, uso y expansión.

### 08 Funcionalidades MVP
Priorización MoSCoW: 6 Must, 4 Should, 4 Could y 7 fuera de alcance.
Entre las principales: carga de datos, histórico con filtros, predicción, capacidad contra demanda, alertas y precisión del modelo.

## 2. Fundamentos visuales (UI)

| Uso | Color |
|---|---|
| Violeta base | `#6D28D9` |
| Violetas secundarios | `#A78BFA`, `#C4B5FD`, `#EDE9FE` |
| Texto oscuro | `#2E1065` |
| Saturación (100 % o más) | `#DC2626` |
| Atención (90 a 99 %) o baja utilización (menos de 70 %) | `#F59E0B` |
| Equilibrio (70 a 89 %) | `#16A34A` |

El color de estado siempre va con una etiqueta o un valor. Los umbrales son provisorios.

## 3. Wireframes (baja fidelidad)

Escritorio, 1440 px: L0 Login, S0 Carga de datos, S1 Dashboard, S2 Demanda, S3 Capacidad, S4 Detalle de alerta, S5 Precisión y L1 Usuarios y roles.

## 4. Alta fidelidad

| Pantalla | Contenido |
|---|---|
| L0 Login | Logo, propuesta de valor e inicio de sesión |
| S0 Carga de datos | Subida y validación de archivos CSV |
| S1 Dashboard | Indicadores, calendario, alertas y balance por sede |
| S2 Demanda proyectada | Histórico contra proyección |
| S3 Capacidad vs. demanda | Ocupación por día, especialidad y franja |
| S4 Detalle de alerta | Causas y acciones sugeridas |
| S5 Precisión del modelo | Error, proyectado contra real y decisiones |
| S6 Reportes | Espacio reservado para Power BI |
| L1 Usuarios y roles | Usuarios y permisos |

Hay además una variante del Dashboard armada con componentes.

## 5. Sistema de diseño (diseño atómico)

- **Átomos:** íconos de Dashboard, Demanda, Capacidad, Precisión, Carga, Usuarios, Notificación, Check y Reportes. Los seis primeros son de Phosphor.
- **Moléculas:** ítem de menú con estados activo e inactivo.
- **Organismo:** menú lateral.
- **Otros componentes:** pastilla de estado, etiqueta, botón, filtro, campo de texto, tarjeta KPI, alerta, día y mes de calendario, encabezado y fila de tabla.

## 6. Prototipo

Flujo **Prototipo PulseGo**: conecta el menú y los botones principales con efecto de disolución.

## 7. Cambios aplicados

- Nombre HealthDemand reemplazado por PulseGo.
- Logo provisorio en el login, los menús y los fundamentos.
- Barra superior con campana, foto, nombre y rol de Laura M. (retrato generado con IA).
- Laura M. figura como Responsable de planificación.
- El rol Administrador tiene acceso total.
- Corregidas las superposiciones en “Alertas activas” y en la leyenda de Capacidad.

## 8. Pendientes

- Reemplazar el logo provisorio por el original.
- Probar el prototipo completo.
- Validar permisos y umbrales con el cliente.
- Ocultar “Usuarios y roles” a quien no sea administrador.
- Actualizar la variante del Dashboard con componentes (menú y conectores).
- Actualizar los wireframes con los cambios de menú y roles.
- Diseñar recuperación de contraseña, solicitud de acceso y estados de error o vacíos.
- Insertar el informe real de Power BI en la aplicación.
