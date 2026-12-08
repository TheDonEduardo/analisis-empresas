"""Ejecuta los analistas de ai-hedge-fund (Buffett, Munger, Graham, Lynch,
Druckenmiller y el modelo cuantitativo PEAD) sobre uno o varios tickers y
devuelve su veredicto: convicción de -1 (bajista) a +1 (alcista) y razonamiento.

Uso:
    python scripts/agentes.py AAPL MSFT
    python scripts/agentes.py NVDA --analistas buffett,graham --fecha 2026-11-30
    python scripts/agentes.py AAPL --modelo anthropic/claude-sonnet-4.5   # vía OpenRouter
    python scripts/agentes.py AAPL --json > reportes/aapl.json

Requiere FINANCIAL_DATASETS_API_KEY y una clave LLM en .env (ver .env.example).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ / ".env")
load_dotenv(Path.home() / ".hedge-fund" / ".env")

TODOS = ["buffett", "munger", "graham", "lynch", "druckenmiller", "pead"]


def _configurar_openrouter(modelo: str | None) -> None:
    """Un id 'proveedor/modelo' se enruta a OpenRouter con el cliente OpenAI."""
    if not modelo or "/" not in modelo:
        return
    import hedge_fund.llm.client as client

    os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"
    key = os.getenv("OPENROUTER_API_KEY")
    if key:
        os.environ["OPENAI_API_KEY"] = key
    os.environ.setdefault("OPENAI_API_KEY", "openrouter")
    client.provider_for = lambda _m: "OpenAI"


def etiqueta(v: float) -> str:
    if v >= 0.5:
        return "ALCISTA fuerte"
    if v >= 0.15:
        return "alcista"
    if v > -0.15:
        return "neutral"
    if v > -0.5:
        return "bajista"
    return "BAJISTA fuerte"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tickers", nargs="+")
    p.add_argument("--analistas", default=",".join(TODOS), help=f"lista separada por comas ({','.join(TODOS)})")
    p.add_argument("--fecha", help="fecha as-of YYYY-MM-DD (por defecto, última sesión cerrada)")
    p.add_argument("--modelo", help="id del modelo LLM (p.ej. claude-opus-5-5 o anthropic/claude-sonnet-4.5)")
    p.add_argument("--json", action="store_true", help="salida JSON")
    a = p.parse_args()

    if a.modelo:
        os.environ["HEDGE_FUND_LLM_MODEL"] = a.modelo
    _configurar_openrouter(a.modelo or os.getenv("HEDGE_FUND_LLM_MODEL"))

    from hedge_fund.data import CachedDataClient, FDClient
    from hedge_fund.data.client import has_data_credential
    from hedge_fund.data.sessions import completed_through
    from hedge_fund.signals import ALPHA_MODEL_REGISTRY

    if not has_data_credential():
        sys.exit("Falta FINANCIAL_DATASETS_API_KEY en .env (https://financialdatasets.ai).")

    nombres = [n.strip().lower() for n in a.analistas.split(",") if n.strip()]
    desconocidos = [n for n in nombres if n not in ALPHA_MODEL_REGISTRY]
    if desconocidos:
        sys.exit(f"Analistas desconocidos: {desconocidos}. Disponibles: {sorted(ALPHA_MODEL_REGISTRY)}")

    fecha = a.fecha or completed_through()
    resultados: dict[str, list[dict]] = {}
    with FDClient() as fd:
        datos = CachedDataClient(fd)
        modelos = [ALPHA_MODEL_REGISTRY[n]() for n in nombres]
        for t in [x.upper() for x in a.tickers]:
            filas = []
            for m in modelos:
                s = m.predict(t, fecha, datos)
                filas.append({
                    "analista": s.model_name,
                    "conviccion": round(s.value, 3),
                    "veredicto": "se abstiene" if s.metadata.get("abstained") else etiqueta(s.value),
                    "horizonte_dias": s.horizon_days,
                    "razonamiento": s.reasoning or s.metadata.get("reason") or "",
                })
            activos = [f["conviccion"] for f in filas if f["veredicto"] != "se abstiene"]
            consenso = sum(activos) / len(activos) if activos else 0.0
            resultados[t] = filas
            if not a.json:
                print(f"\n=== {t} @ {fecha} — consenso {consenso:+.2f} ({etiqueta(consenso)}) ===")
                for f in filas:
                    print(f"- {f['analista']:<14} {f['conviccion']:+.2f}  {f['veredicto']}")
                    if f["razonamiento"]:
                        print(f"    {f['razonamiento']}")

    if a.json:
        json.dump({"fecha": fecha, "resultados": resultados}, sys.stdout, ensure_ascii=False, indent=2)
        print()


if __name__ == "__main__":
    main()
