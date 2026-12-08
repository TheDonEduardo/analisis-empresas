"""Análisis técnico y niveles operables con datos gratuitos de Yahoo Finance
(no necesita claves).

Calcula tendencia (SMA 20/50/200), RSI(14), ATR(14), máximos/mínimos de 52
semanas, soportes y resistencias por pivotes agrupados, y propone una zona de
entrada, stop (ATR) y objetivos con su relación riesgo/beneficio.

Uso:
    python scripts/niveles.py AAPL MSFT
    python scripts/niveles.py SAN.MC --periodo 2y --json
"""

from __future__ import annotations

import argparse
import json
import sys

import numpy as np
import pandas as pd
import yfinance as yf


def rsi(c: pd.Series, n: int = 14) -> float:
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return float(100 - 100 / (1 + up.iloc[-1] / dn.iloc[-1])) if dn.iloc[-1] else 100.0


def atr(df: pd.DataFrame, n: int = 14) -> float:
    pc = df["Close"].shift()
    tr = pd.concat([df["High"] - df["Low"], (df["High"] - pc).abs(), (df["Low"] - pc).abs()], axis=1).max(axis=1)
    return float(tr.ewm(alpha=1 / n, adjust=False).mean().iloc[-1])


def pivotes(df: pd.DataFrame, ventana: int = 5) -> list[float]:
    h, l = df["High"].values, df["Low"].values
    out = []
    for i in range(ventana, len(df) - ventana):
        if h[i] == h[i - ventana:i + ventana + 1].max():
            out.append(h[i])
        if l[i] == l[i - ventana:i + ventana + 1].min():
            out.append(l[i])
    return out


def agrupar(niveles: list[float], tol: float) -> list[tuple[float, int]]:
    """Agrupa pivotes cercanos (dentro de *tol*) → (nivel medio, toques)."""
    grupos: list[list[float]] = []
    for x in sorted(niveles):
        if grupos and x - np.mean(grupos[-1]) <= tol:
            grupos[-1].append(x)
        else:
            grupos.append([x])
    return [(float(np.mean(g)), len(g)) for g in grupos]


def analizar(ticker: str, periodo: str) -> dict:
    df = yf.Ticker(ticker).history(period=periodo, interval="1d", auto_adjust=True)
    if df.empty or len(df) < 60:
        raise ValueError(f"sin datos suficientes para {ticker}")
    c = df["Close"]
    precio = float(c.iloc[-1])
    a = atr(df)
    sma = {n: float(c.rolling(n).mean().iloc[-1]) for n in (20, 50, 200) if len(c) >= n}
    zonas = agrupar(pivotes(df.tail(260)), tol=a * 0.75)
    zonas = [(round(n, 2), k) for n, k in zonas if k >= 2] or [(round(n, 2), k) for n, k in zonas]
    soportes = sorted([z for z in zonas if z[0] < precio], key=lambda z: -z[0])[:3]
    resist = sorted([z for z in zonas if z[0] > precio], key=lambda z: z[0])[:3]

    if sma.get(50) and sma.get(200):
        tendencia = "alcista" if precio > sma[50] > sma[200] else "bajista" if precio < sma[50] < sma[200] else "lateral/mixta"
    else:
        tendencia = "indeterminada"

    entrada = soportes[0][0] if soportes else round(precio, 2)
    stop = round(entrada - 1.5 * a, 2)
    objetivos = [r[0] for r in resist[:2]] or [round(entrada + 3 * a, 2)]
    rr = [round((o - entrada) / (entrada - stop), 2) for o in objetivos] if entrada > stop else []

    return {
        "ticker": ticker.upper(),
        "fecha": str(df.index[-1].date()),
        "precio": round(precio, 2),
        "tendencia": tendencia,
        "sma": {k: round(v, 2) for k, v in sma.items()},
        "rsi14": round(rsi(c), 1),
        "atr14": round(a, 2),
        "atr_pct": round(a / precio * 100, 2),
        "max_52s": round(float(df["High"].tail(252).max()), 2),
        "min_52s": round(float(df["Low"].tail(252).min()), 2),
        "rendimiento": {k: round((precio / float(c.iloc[-n - 1]) - 1) * 100, 1) for k, n in (("1m", 21), ("3m", 63), ("6m", 126), ("12m", 252)) if len(c) > n},
        "soportes": [{"nivel": n, "toques": k} for n, k in soportes],
        "resistencias": [{"nivel": n, "toques": k} for n, k in resist],
        "plan": {"entrada": entrada, "stop": stop, "objetivos": objetivos, "riesgo_beneficio": rr},
    }


def imprimir(r: dict) -> None:
    print(f"\n=== {r['ticker']} @ {r['fecha']} — {r['precio']} ({r['tendencia']}) ===")
    print(f"SMA {r['sma']}  RSI14 {r['rsi14']}  ATR14 {r['atr14']} ({r['atr_pct']}%)")
    print(f"52s: {r['min_52s']} – {r['max_52s']}  Rend: {r['rendimiento']}")
    print("Resistencias:", ", ".join(f"{z['nivel']} (x{z['toques']})" for z in r["resistencias"]) or "—")
    print("Soportes:    ", ", ".join(f"{z['nivel']} (x{z['toques']})" for z in r["soportes"]) or "—")
    pl = r["plan"]
    print(f"Plan: entrada {pl['entrada']}  stop {pl['stop']}  objetivos {pl['objetivos']}  R/B {pl['riesgo_beneficio']}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tickers", nargs="+")
    p.add_argument("--periodo", default="2y", help="histórico a descargar (1y, 2y, 5y…)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    out, errores = [], []
    for t in a.tickers:
        try:
            r = analizar(t, a.periodo)
            out.append(r)
            if not a.json:
                imprimir(r)
        except Exception as e:  # noqa: BLE001
            errores.append(f"{t}: {e}")
    if a.json:
        json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
        print()
    for e in errores:
        print(f"ERROR {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
