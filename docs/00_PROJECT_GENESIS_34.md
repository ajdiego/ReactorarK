# PROJECT GENESIS 34: documento maestro

**Promotor:** Diego Aluisa · **Edad inicial:** 34 años · **Horizonte:** 2026–2031
**Versión:** 1.1 (incorpora la evaluación crítica de diciembre de 2026)
**Estado:** en ejecución, Fase 1, Mes 1
**Principio rector:** evidencia científica, experimentación, medición y mejora continua.

> La versión 1.0 completa (el documento original) sigue siendo la referencia de la visión.
> Esta versión 1.1 define **cómo se ejecuta**. Ver la evaluación en `01_evaluacion_critica.md`.

---

## 1. Propósito
Reducir la distancia entre lo que soy capaz de imaginar y lo que soy capaz de construir.

**Indicador de éxito a 5 años:** puedo diseñar, programar, validar y explicar un sistema de análisis financiero sin ayuda, y cobro por hacerlo.

**Perfil profesional de referencia:** *Financial Technology & AI Solutions Architect* (orientación profesional, no título).

## 2. Principios no negociables (sin cambios respecto a la v1.0)
- Priorizar evidencia verificable; diferenciar hechos, hipótesis y opiniones.
- Fundamentos primero; no construir sistemas que no entiendo ni puedo mantener.
- Validar antes de usar dinero real.
- Proteger el capital y la estabilidad familiar.
- Medir, documentar y mejorar de forma continua.
- La IA es tutor, colaboradora y auditora, no sustituta de mi razonamiento.

### Principios añadidos en la v1.1
- **Puertas de dominio:** se avanza por dominio demostrado, no por fecha.
- **Proyectos como vehículo:** cada concepto se aplica a datos financieros.
- **Primero sin IA:** intento propio antes de pedir ayuda; pido pistas, no soluciones (Bastani et al., 2025, *PNAS*).
- **Sueño y familia son restricciones duras**, no variables de ajuste.
- **Por cada hora de planificación, 10 horas de práctica.**
- **Congelación de herramientas:** durante la Fase 1 no se añaden herramientas nuevas fuera del stack definido.

## 3. Arquitectura: 4 capas más gobierno

| Capa | Contiene (programas v1.0) | Cuándo |
|---|---|---|
| **Gobierno** | Métricas, revisión semanal y trimestral, registro de decisiones, política de riesgo, presupuesto | Desde el día 1 |
| **1 · Núcleo** | PG02 Cognitive Engineering + PG03 Personal University (+ PG01 como módulo de lectura) | Desde el día 1 (prioridad) |
| **2 · Laboratorio** | PG05 Financial Engineering + PG06 Innovation Lab (+ PG04 como apoyo) | Desde el día 1, como proyectos de aprendizaje |
| **3 · Ingresos** | PG07 Consulting | Desde el mes 9–12 aprox. (servicios técnicos) |
| **4 · Patrimonio y legado** | PG08 Legacy + finanzas personales | Desde el día 1 (fondo de emergencia, inversión pasiva) |

**PG01 Mind of Genius:** módulo de lectura, 1 biografía por trimestre, máximo 1 h por semana, con una ficha de lecciones aplicables.
**PG04 Augmented Intelligence:** etapa 1 = **Obsidian** como memoria externa y base de conocimiento (ver `05_obsidian.md`). Los agentes y el "Jarvis" vendrán a partir del año 3, sobre esa misma base.

## 4. Orden de los motores financieros

| Orden | Motor | Cuándo | Por qué |
|---|---|---|---|
| 1 | **GQ04-lite** (Portfolio & Risk) | Meses 1–6 | Matemáticas más simples; sirve para todo |
| 2 | **GQ-MVP Sector Momentum** (11 ETFs sectoriales + SPY) | Meses 4–9 | Sin sesgo de supervivencia, datos gratuitos, se entiende al 100% |
| 3 | **GQ01** (acciones, multifactor) | Año 2 | Requiere estadística y datos *point-in-time* de pago. Las revisiones de analistas, más adelante |
| 4 | **GQ02** (opciones) | Año 2, después de probabilidad y cálculo | Alta exigencia matemática; evidencia desfavorable para minoristas |
| 5 | **GQ03** (regímenes macro) | Año 2–3 | Complementa GQ01 |

**Benchmark obligatorio:** si un sistema no supera, neto de costos, a un ETF o una combinación de ETFs equivalente, se usa el ETF.

## 5. Secuencia de aprendizaje

| Etapa | Contenido |
|---|---|
| **Meses 1–6** | Inglés · aritmética → álgebra → funciones, exponenciales y logaritmos → probabilidad y estadística descriptiva · Python → pandas · finanzas fundamentales |
| **Meses 7–12** | Probabilidad, estadística inferencial, regresión · pandas avanzado, DuckDB · contabilidad · literatura de factores · Bloomberg Market Concepts |
| **Año 2** | Cálculo, álgebra lineal, econometría básica, SQL · opciones · GQ01 |
| **Año 3** | Machine learning → IA aplicada · automatización |
| **Años 4–5** | Integración, productos, consultoría, consolidación patrimonial |

## 6. Stack tecnológico por etapas

| Etapa | Herramientas |
|---|---|
| Meses 1–6 | Python, VS Code, Git y GitHub, pandas, numpy, matplotlib, CSV · **Anki** (memoria) · **Obsidian** (conocimiento) |
| Meses 7–12 | + scipy, statsmodels, DuckDB, pytest, Jupyter |
| Año 2 | + scikit-learn, Streamlit, API de bróker (paper trading) |
| Año 3 o más | PostgreSQL, FastAPI, cloud, agentes y RAG, solo si hace falta |

## 7. Distribución del tiempo (20 h por semana, de lunes a viernes, 13:00–17:00)

| Área | % |
|---|---|
| Python (con proyectos financieros) | 30% |
| Matemáticas | 25% |
| Inglés | 23–25% |
| Finanzas aplicadas | 10% |
| Recuperación, repaso y gobierno | 10–12% |

Horario detallado en `02_horario_y_reglas.md`.

## 8. Política de capital
Ver `04_capital_y_riesgo.md`. Resumen: completar el fondo de emergencia primero, núcleo pasivo diversificado, capital experimental **bloqueado** hasta superar la puerta de paper trading.

## 9. Restricciones conocidas
- **Empleador:** permite operar cuentas propias y de clientes externos; los trabajos externos requieren solicitud y aprobación previas (pedirlas **por escrito**).
- **Regulación (Ecuador):** la Supercias regula el mercado de valores; verificar los requisitos para asesorar o gestionar dinero de terceros. Las rentas del exterior se declaran ante el SRI.
- **Sueño:** objetivo de 7 h (de 22:00 a 05:00).

## 10. Información pendiente
- [x] Gastos mensuales: 600 USD → fondo de emergencia de 6 meses = 3.600 USD (faltan 2.400).
- [ ] Línea base de matemáticas (semana 1).
- [ ] Línea base de inglés (semana 1).
- [ ] Presupuesto mensual para formación y datos.
- [ ] Equipo informático disponible.
- [ ] Situación regulatoria ante la Supercias para la gestión de cuentas de terceros.
- [ ] ¿La empresa financia formación o certificaciones?

---
**Aprender. Comprender. Construir. Validar. Generar valor. Trascender.**
