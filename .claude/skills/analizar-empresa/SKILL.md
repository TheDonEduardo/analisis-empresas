---
name: analizar-empresa
description: Análisis fundamental y técnico completo de una empresa cotizada (ticker) combinando los analistas de ai-hedge-fund (Buffett, Munger, Graham, Lynch, Druckenmiller, PEAD) con niveles técnicos. Úsala cuando el usuario pida analizar, valorar o dar opinión sobre una acción o empresa.
---

# Analizar empresa

Produce un informe en español sobre uno o varios tickers. Trabaja desde la raíz del repo.

## 0. Entorno
Si no existe `.venv/`, ejecuta `./setup.sh`. Usa siempre `.venv/bin/python`.

## 1. Técnico (siempre, sin claves)
```bash
.venv/bin/python scripts/niveles.py TICKER --json
```
Tickers no-USA con sufijo Yahoo: `SAN.MC`, `ITX.MC`, `ASML.AS`, `MC.PA`, `SAP.DE`.

## 2. Panel de analistas ai-hedge-fund (si hay claves)
```bash
.venv/bin/python scripts/agentes.py TICKER --json
```
- Necesita `FINANCIAL_DATASETS_API_KEY` y una clave LLM en `.env`. Si el script dice que falta, NO te inventes los veredictos: indícalo y sigue con el paso 3.
- `--analistas buffett,graham` limita el panel (cada analista LLM es una llamada de pago).
- `--modelo proveedor/modelo` usa OpenRouter.
- Solo cubre empresas de EE. UU. (Financial Datasets).

## 3. Fundamental complementario
Si el panel no está disponible o la empresa no es de EE. UU., obtén con búsqueda web los datos clave: crecimiento de ingresos y BPA (3-5 años), márgenes, ROE/ROIC, deuda neta/EBITDA, FCF, PER/EV-EBITDA frente a su histórico y sector, próximos resultados. Cita fuentes y fecha de los datos.

## 4. Informe
Estructura:
1. **Resumen** (3 líneas): tesis, veredicto (Comprar en zona / Vigilar / Evitar) y convicción.
2. **Panel de analistas**: tabla analista · convicción · veredicto · motivo en una línea; consenso medio.
3. **Fundamentales**: calidad, crecimiento, balance, valoración.
4. **Técnico**: tendencia, RSI, soportes/resistencias, plan (entrada, stop, objetivos, R/B).
5. **Riesgos y catalizadores**.
6. Aviso: análisis educativo, no es recomendación de inversión.

Guarda el informe en `reportes/TICKER-AAAA-MM-DD.md` y ofrece añadir el valor a la lista de observación (skill `lista-observacion`).
