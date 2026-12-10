# analisis-empresas

Análisis fundamental y técnico de empresas, lista de observación y niveles para operarlas.

## Ahorro de límite: skill `enrutador`

Las tareas de este repositorio suelen ser pesadas. Por defecto, antes de empezar una tarea que lea mucho material o que requiera mucho análisis, aplica la skill `enrutador` (`.claude/skills/enrutador/SKILL.md`): reparte el trabajo entre Haiku, Sonnet y Opus para gastar menos sin perder calidad.

- Las tareas cortas o sencillas, hazlas directamente, sin ayudantes (camino A del enrutador).
- Si una skill ya dice qué modelo usar para sus agentes (por ejemplo, `inversores-legendarios` lanza sus 5 agentes con `sonnet`), sigue lo que dice esa skill y no la envuelvas otra vez con el enrutador. Aplícalo solo a lo que la skill no decide: el material extra, los resúmenes o las tareas que no la usan.
- Cualquier skill que se añada en el futuro sigue la misma regla.

## Skills del repositorio

- `inversores-legendarios`: analiza una acción con los métodos de 13 inversores y genera un informe PDF. Uso: `/inversores-legendarios Inditex` o `/inversores-legendarios Santander vs BBVA`.
- `criba-inversores`: repasa un índice (IBEX 35, Euro Stoxx 50, S&P 500) o una lista con los umbrales numéricos de los 13 inversores, sin rebajarlos, y saca las candidatas que merecen el test completo. Uso: `/criba-inversores ibex35`. Usa los scripts de `inversores-legendarios`: si se cambian, cambian las dos.
- `enrutador`: reparto de tareas entre modelos. Se aplica solo según lo de arriba, o a mano con `/enrutador <tarea>`.
