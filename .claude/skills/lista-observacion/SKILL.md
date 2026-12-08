---
name: lista-observacion
description: Gestiona la lista de observación (watchlist) del repo en watchlist/watchlist.csv: añadir o quitar valores con su tesis y niveles, y revisar cuáles están cerca de su zona de entrada o stop. Úsala cuando el usuario hable de su watchlist, lista de seguimiento o de revisar alertas.
---

# Lista de observación

Archivo: `watchlist/watchlist.csv` con columnas
`ticker,nombre,sector,tesis,entrada,stop,objetivo1,objetivo2,estado,actualizado`
(`estado`: vigilando | en_zona | en_cartera | descartado).

## Añadir / actualizar
1. Calcula niveles con `.venv/bin/python scripts/niveles.py TICKER --json` (o usa los de un informe de `analizar-empresa`).
2. Escribe/actualiza la fila (una por ticker) con tesis en una frase y fecha de hoy.

## Revisar
```bash
.venv/bin/python scripts/revisar_watchlist.py
```
Muestra precio actual, distancia a entrada/stop/objetivo y marca `EN ZONA` (≤ 2 % de la entrada), `STOP` o `OBJETIVO`. Resume qué valores requieren acción y propone actualizar `estado` en el CSV.
