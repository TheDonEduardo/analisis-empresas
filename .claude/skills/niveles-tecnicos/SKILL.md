---
name: niveles-tecnicos
description: Calcula niveles técnicos operables (soportes, resistencias, tendencia, RSI, ATR, entrada, stop y objetivos con riesgo/beneficio) de uno o varios tickers con datos gratuitos de Yahoo Finance. Úsala cuando el usuario pida niveles, soportes/resistencias, dónde entrar o poner el stop.
---

# Niveles técnicos

```bash
[ -d .venv ] || ./setup.sh
.venv/bin/python scripts/niveles.py TICKER1 TICKER2 [--periodo 2y] [--json]
```

Cómo leer el resultado:
- **Soportes/resistencias**: pivotes de 5 velas del último año agrupados a 0,75×ATR; `xN` = número de toques (más toques, nivel más fiable).
- **Tendencia**: alcista si precio > SMA50 > SMA200; bajista si al revés; si no, lateral.
- **Plan**: entrada en el soporte más cercano, stop a 1,5×ATR por debajo, objetivos en las dos resistencias siguientes. Si R/B < 1,5, dilo y sugiere esperar mejor precio.
- RSI > 70 sobrecompra, < 30 sobreventa.

Presenta una tabla por ticker y comenta si el precio está cerca de una zona de entrada. Revisa los niveles a ojo: el algoritmo es orientativo. No es recomendación de inversión.
