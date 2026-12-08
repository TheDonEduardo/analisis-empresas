"""Revisa la lista de observación (watchlist/watchlist.csv) contra el último
precio de Yahoo Finance y marca los valores en zona de entrada, en stop o en
objetivo.

Uso:
    python scripts/revisar_watchlist.py [--margen 2]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import yfinance as yf

CSV = Path(__file__).resolve().parent.parent / "watchlist" / "watchlist.csv"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--margen", type=float, default=2.0, help="%% de distancia a la entrada para marcar EN ZONA")
    a = p.parse_args()
    wl = pd.read_csv(CSV)
    wl = wl[wl["estado"].fillna("vigilando") != "descartado"]
    if wl.empty:
        print("La lista de observación está vacía.")
        return
    precios = yf.download(list(wl["ticker"]), period="5d", interval="1d", auto_adjust=True, progress=False)["Close"]
    if isinstance(precios, pd.Series):
        precios = precios.to_frame(wl["ticker"].iloc[0])
    filas = []
    for _, r in wl.iterrows():
        serie = precios.get(r["ticker"])
        px = float(serie.dropna().iloc[-1]) if serie is not None and serie.notna().any() else float("nan")
        dist = lambda x: (px / float(x) - 1) * 100 if pd.notna(x) and float(x) else float("nan")  # noqa: E731
        alerta = ""
        if pd.notna(r["stop"]) and px <= float(r["stop"]):
            alerta = "STOP"
        elif pd.notna(r["objetivo1"]) and px >= float(r["objetivo1"]):
            alerta = "OBJETIVO"
        elif pd.notna(r["entrada"]) and abs(dist(r["entrada"])) <= a.margen:
            alerta = "EN ZONA"
        filas.append({"ticker": r["ticker"], "precio": round(px, 2), "entrada": r["entrada"],
                      "dist_entrada_%": round(dist(r["entrada"]), 1), "stop": r["stop"],
                      "objetivo1": r["objetivo1"], "estado": r["estado"], "alerta": alerta})
    print(pd.DataFrame(filas).sort_values("alerta", ascending=False).to_string(index=False))


if __name__ == "__main__":
    main()
