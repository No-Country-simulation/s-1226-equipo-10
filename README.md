# Health Demand — Sistema de Predicción y Gestión de Demanda de Turnos Médicos

**Simulación Laboral No Country | Cohorte S-1226 — Equipo 10 | Vertical: Healthtech & Data Analytics**

## Descripción del Proyecto
**Health Demand** es una solución analítica y predictiva diseñada para redes de centros médicos con múltiples sedes, especialidades, profesionales y franjas horarias. Su objetivo es transformar el historial operativo de turnos en una herramienta de planificación preventiva que permita anticipar picos de demanda y períodos de subutilización antes de que ocurran desbalances de capacidad.

### Problema que resuelve
La planificación tradicional basada únicamente en históricos simples y estimaciones manuales genera una gestión reactiva:
* **Sobrecarga operativa:** Agendas saturadas, demoras en la atención y demanda insatisfecha cuando la demanda supera la capacidad instalada.
* **Subutilización de recursos:** Consultorios vacíos, profesionales con baja ocupación y sobrecostos operativos cuando se sobreestima la demanda.

### Criterio de Éxito
El sistema cumple su objetivo cuando un responsable de planificación puede consultar el tablero ejecutivo y responder en segundos:
> *"¿Cuántos pacientes esperamos recibir en los próximos 14 a 30 días, en qué sedes, especialidades y franjas horarias se concentrará la demanda, y qué capacidad operativa (turnos, horas médicas y consultorios) debemos ajustar con anticipación?"*

------

## Arquitectura Analítica y Flujo de Datos
Dado el perfil multidisciplinario del equipo (Análisis Funcional, Diseño UX/UI y Analítica de Datos), el producto implementa un flujo analítico de extremo a extremo bajo un **modelo dimensional (esquema estrella)**:

```text
Datasets Históricos (CSV) ──▶ Auditoría & Limpieza (*_clean.csv) ──▶ EDA & Pronóstico (14-30 días) ──▶ Diseño UX/UI (Figma) ──▶ Dashboard Interactivo BI
```

---

## Estructura del Repositorio

```text
s-1226-equipo-10/
├── README.md                          # Documentación general del proyecto
├── docs/                              # Especificación funcional, diccionario de datos, HU y QA
│   ├── 01_especificacion_funcional.md # Reglas de negocio, KPIs, umbrales y brief UX/UI
│   ├── 02_diccionario_datos.md        # Esquema estrella (5 tablas) y contrato de proyección
│   └── 03_historias_usuario.md        # Épicas, historias de usuario y criterios de aceptación
├── design/                            # Wireframes, prototipo en Figma y guía visual del tablero
├── data/                              # Datasets originales (raw), depurados (clean) y proyecciones
├── notebooks/                         # Scripts y notebooks de calidad de datos, EDA y pronóstico
└── dashboard/                         # Archivos del tablero BI y capturas ejecutivas
```

------

## Equipo de Trabajo — S-1226-Equipo 10

| Integrante | Rol | Responsabilidades Principales |
| :--- | :--- | :--- |
| **Gabriela Moran** | Functional Analyst | Definición funcional, reglas de negocio, KPIs, historias de usuario y QA funcional |
| **Joel Serrato** | Data Analyst | Limpieza y calidad de datos (`*_clean.csv`), EDA y modelado predictivo |
| **Alexander Sandoval** | Data Analyst | Análisis exploratorio de datos (EDA), estacionalidad y métricas de demanda |
| **Josué Mayoral** | Data Analyst | Análisis de estados de turno, cancelaciones/ausentismo y validación de datos |
| **Alejandro Peppo** | Analista de BI | Modelado de datos en BI, construcción del Dashboard interactivo (4 vistas) y conexión con pronósticos |
| **Andrea Barrera** | UX/UI Designer | Arquitectura de información, wireframes y prototipo interactivo en Figma |
| **Azucena Beatriz Rodríguez** | UX/UI Designer | Sistema visual, semáforo de alertas y diseño de interfaz en Figma |

---

## 🗓️ Hoja de Ruta (Etapas del Proyecto)
* **Etapa 1:** Definición Funcional, Reglas de Negocio y Contrato de Datos.
* **Etapa 2:** Auditoría de Calidad de Datos (`*_clean.csv`) y Diseño UI en Figma.
* **Etapa 3:** Análisis Exploratorio (EDA) y Proyección de Demanda (14–30 días).
* **Etapa 4:** Dashboard Interactivo de Planificación, QA Funcional y Demo Day (8 de enero).
