# Obsidian en PROJECT GENESIS 34

## Qué papel cumple
Obsidian es la **memoria externa y base de conocimiento** del proyecto (PG04, etapa 1).

| Herramienta | Función | Principio científico |
|---|---|---|
| **Anki** | Recordar (repaso espaciado y recuperación) | Cepeda et al. 2006; Roediger & Karpicke 2006 **[E]** |
| **Obsidian** | Comprender y conectar (explicar con mis palabras, enlazar ideas) | Autoexplicación (Chi et al. 1994) e interrogación elaborativa (Dunlosky et al. 2013) **[E]** |
| **VS Code y GitHub** | Construir (código y proyectos) | Aprendizaje basado en proyectos |

**Aclaración [H]:** Obsidian es una herramienta, no un método. Métodos como el Zettelkasten o el "segundo cerebro" no tienen evidencia experimental directa. Lo que sí tiene evidencia es **lo que haces dentro**: explicar con tus palabras, generar ejemplos propios y conectar ideas. Copiar y pegar textos en Obsidian **no** produce aprendizaje (es como subrayar).

## Riesgo principal: "jugar a organizar"
Configurar plugins, temas y carpetas da sensación de productividad sin producir aprendizaje.
**Reglas:**
1. Máximo **10 minutos por semana** de configuración.
2. Sin plugins de la comunidad durante el **mes 1**. Solo los integrados: Notas diarias, Plantillas y Vista de grafo.
3. Una nota solo se crea si la escribes **con tus palabras**.

## Estructura de la bóveda (vault)
```
GENESIS/
├── 00_Bandeja        ← ideas rápidas sin procesar (vaciar los viernes)
├── 10_Matematicas
├── 11_Python
├── 12_Ingles
├── 13_Finanzas
├── 14_Cognicion
├── 20_Papers         ← fichas de investigaciones
├── 30_Diario         ← una nota por día de estudio
├── 40_Decisiones     ← registro de decisiones del proyecto
├── 50_Proyectos      ← GQ04-lite, GQ-MVP, ideas de negocio
└── 90_Plantillas     ← copiar aquí los archivos de la carpeta plantillas/ del repositorio
```

## Plantillas (en `plantillas/` de este repositorio)
- `nota_diaria.md`: registro del día y recuperación (se usa de 16:30 a 17:00).
- `nota_concepto.md`: un concepto explicado con la técnica Feynman, con nivel de dominio de 1 a 4.
- `ficha_paper.md`: resumen crítico de una investigación.
- `decision.md`: registro de decisiones (qué, por qué, qué me haría cambiar de opinión).

## Integración en la rutina
- **16:30–17:00 (recuperación):** abrir la nota diaria y escribir lo aprendido **sin mirar**. Si un concepto es importante, crear su nota de concepto.
- **Viernes:** vaciar la bandeja, revisar las notas de la semana y subir o bajar su nivel de dominio.
- **Fin de mes:** revisar la vista de grafo: ¿qué temas están aislados o sin conexiones?

## Evolución prevista
| Cuándo | Paso |
|---|---|
| Mes 1 | Bóveda local, solo funciones integradas |
| Mes 2–3 | Aprender Git y sincronizar la bóveda con GitHub (plugin Obsidian Git o GitHub Desktop) |
| Mes 6 o más | Valorar Dataview (paneles de progreso) |
| Año 3 | La bóveda se convierte en la base de conocimiento del asistente de IA (RAG) del PG04 |
