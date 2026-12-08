# analisis-empresas
Análisis fundamental y técnico de empresas. Creación de lista de observación y niveles para poder operarlas. 

## Instalación

```bash
git clone --recurse-submodules <este repo> && cd analisis-empresas
./setup.sh                 # crea .venv con ai-hedge-fund (vendor/) + yfinance
nano .env                  # FINANCIAL_DATASETS_API_KEY + una clave LLM
```

## Herramientas

| Script | Qué hace | Claves |
|---|---|---|
| `scripts/niveles.py TICKER…` | Tendencia, RSI, ATR, soportes/resistencias y plan (entrada/stop/objetivos, R/B) | Ninguna (Yahoo Finance) |
| `scripts/agentes.py TICKER…` | Panel de analistas de [ai-hedge-fund](https://github.com/virattt/ai-hedge-fund): Buffett, Munger, Graham, Lynch, Druckenmiller y PEAD | Financial Datasets + LLM |
| `scripts/revisar_watchlist.py` | Compara `watchlist/watchlist.csv` con el precio actual y marca EN ZONA / STOP / OBJETIVO | Ninguna |

La app original también está disponible: `.venv/bin/aihf` (backtesting y paper trading).

## Skills de Claude Code (`.claude/skills/`)

- **analizar-empresa** — informe fundamental + técnico completo, guardado en `reportes/`.
- **niveles-tecnicos** — niveles operables de uno o varios tickers.
- **lista-observacion** — gestionar y revisar la watchlist.

Uso educativo; no es recomendación de inversión.
