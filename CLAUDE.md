# analisis-empresas

Análisis fundamental y técnico de empresas, lista de observación y niveles para operarlas.

## Reparto entre modelos: skill `enrutador`
- Tareas pesadas (mucho material o mucho análisis): aplica `enrutador` (`.claude/skills/enrutador/SKILL.md`). Las cortas, directas y sin ayudantes.
- Si una skill ya fija el modelo de sus agentes (`inversores-legendarios`: 5 agentes con `sonnet`), no la envuelvas con el enrutador; aplícalo solo a lo que la skill no decide. Vale también para skills futuras.

## Contexto y gasto
- A los agentes se les pasan **rutas** (ficha, `.json`, `referencias/`), no el contenido: que lo lean ellos y devuelvan solo su bloque JSON.
- De los scripts y los `.json`, saca a la conversación solo las líneas que hagan falta (resúmenes, `head`, campos concretos), nunca volcados enteros.
- No cambies de modelo ni de esfuerzo a mitad de sesión sin motivo (rompe la caché).
- Si un resultado falla por falta de conocimiento, sube el modelo; si es por poco esfuerzo, sube el esfuerzo.
- Cada empresa es una tarea independiente: entre análisis conviene `/clear`, o `/compact` si el contexto crece.

## Convenciones de `analisis/TICKER/`
- `empresa-`, `ajustes-`, `metricas-` y `ficha-TICKER.md`, `datos.json` e `informe-inversores-TICKER.pdf/.html`.
- Antes de cada commit, borra `.claude/skills/inversores-legendarios/scripts/__pycache__` (lo crea importar `metricas.py`).
