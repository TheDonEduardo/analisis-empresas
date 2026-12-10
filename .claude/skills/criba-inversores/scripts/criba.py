#!/usr/bin/env python3
"""Criba previa para la skill inversores-legendarios: busca qué acciones tienen opciones de pasar su test.

Uso:
  python3 criba.py ibex35 [eurostoxx50] [sp500] [--tickers ITX.MC,ASML.AS] [--archivo lista.txt]
                   [--salida carpeta] [--hilos 3] [--descuento 9]

Para cada acción baja los datos y calcula las métricas con los MISMOS scripts de inversores-legendarios
(datos.py y metricas.py) y aplica a cada uno de los 13 inversores sus umbrales numéricos de
referencias/inversores.md, sin rebajarlos. Escribe en la carpeta de salida (por defecto ./criba):
  criba-AAAA-MM-DD.md    tabla ordenada por cuántos inversores aprueban los números
  criba-AAAA-MM-DD.json  el detalle de cada filtro, con el motivo
  datos/                 empresa-TICKER.json y metricas-TICKER.json (sirven luego para el análisis completo)

Es una criba numérica: la parte cualitativa (foso, dirección, noticias) la juzga el consejo completo.
No es asesoramiento financiero.
"""
import json, re, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
INV = SKILL.parent / "inversores-legendarios" / "scripts"
LISTAS = SKILL / "listas"

INVERSORES = ["Graham", "Buffett", "Munger", "Burry", "Pabrai", "Paramés", "Lynch", "Fisher",
              "Wood", "Druckenmiller", "Ackman", "Taleb", "Damodaran"]


def arg(nombre, defecto=None):
    if nombre in sys.argv:
        i = sys.argv.index(nombre)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return defecto


def leer_lista(ruta):
    return [l.split("#")[0].strip() for l in Path(ruta).read_text(encoding="utf-8").splitlines() if l.split("#")[0].strip()]


def sp500():
    req = urllib.request.Request("https://en.wikipedia.org/wiki/List_of_S%26P_500_companies",
                                 headers={"User-Agent": "criba-inversores/1.0"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    tabla = html.split('id="constituents"', 1)[1].split("</table>", 1)[0]
    tickers = []
    for fila in tabla.split("<tr")[1:]:
        if "<td" not in fila:
            continue
        celda = fila.split("<td", 1)[1].split("</td>", 1)[0]
        texto = re.sub(r"<[^>]+>", "", "<" + celda.split(">", 1)[-1] if ">" in celda else celda).strip()
        if re.fullmatch(r"[A-Z][A-Z.\-]{0,6}", texto):
            tickers.append(texto.replace(".", "-"))
    if len(tickers) < 400:
        raise SystemExit("No he podido leer la lista del S&P 500 de Wikipedia. Usa --archivo con tu lista de tickers.")
    return tickers


def universo():
    tickers = []
    for nombre in [a for a in sys.argv[1:] if not a.startswith("--") and sys.argv[sys.argv.index(a) - 1] not in
                   ("--tickers", "--archivo", "--salida", "--hilos", "--descuento")]:
        if nombre.lower() == "sp500":
            tickers += sp500()
        elif (LISTAS / f"{nombre.lower()}.txt").exists():
            tickers += leer_lista(LISTAS / f"{nombre.lower()}.txt")
        else:
            raise SystemExit(f"No conozco la lista «{nombre}». Hay: sp500, " +
                             ", ".join(p.stem for p in LISTAS.glob("*.txt")) + ". O usa --tickers / --archivo.")
    if arg("--tickers"):
        tickers += [t.strip().upper() for t in arg("--tickers").split(",") if t.strip()]
    if arg("--archivo"):
        tickers += leer_lista(arg("--archivo"))
    vistos = []
    for t in tickers:
        if t not in vistos:
            vistos.append(t)
    if not vistos:
        raise SystemExit(__doc__)
    return vistos


def ejecutar(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        raise RuntimeError((r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else "error")


def obtener(ticker, carpeta, descuento):
    nombre = ticker.replace("/", "_")
    emp = carpeta / f"empresa-{nombre}.json"
    ejecutar([sys.executable, "-I", str(INV / "datos.py"), ticker, str(carpeta)])
    d = json.loads(emp.read_text(encoding="utf-8"))
    banco = any("Sin activo corriente" in a for a in d.get("avisos", []))
    cmd = [sys.executable, "-I", str(INV / "metricas.py"), str(emp), "--descuento", str(descuento)]
    if banco:
        cmd.append("--banco")
    ejecutar(cmd)
    return json.loads((carpeta / f"metricas-{nombre}.json").read_text(encoding="utf-8"))


# ---------- los filtros: los umbrales numéricos de referencias/inversores.md ----------

def num(x):
    return isinstance(x, (int, float))


def todos(lista, cond):
    vals = [v for v in (lista or []) if num(v)]
    return (all(cond(v) for v in vals), vals) if vals else (None, vals)


def media(lista):
    vals = [v for v in (lista or []) if num(v)]
    return sum(vals) / len(vals) if vals else None


def poca_deuda(m, tope):
    """Deuda neta negativa (más caja que deuda) o deuda neta/EBITDA por debajo del tope."""
    if num(m.get("deuda_neta")) and m["deuda_neta"] <= 0:
        return True, "más caja que deuda"
    if num(m.get("deuda_neta_ebitda")):
        return m["deuda_neta_ebitda"] < tope, f"deuda neta/EBITDA {m['deuda_neta_ebitda']} (pide < {tope})"
    return None, "sin dato de deuda"


def juntar(*partes):
    """Cada parte es (ok, motivo). Pasa si todas pasan; sin dato si alguna no tiene dato y ninguna falla."""
    oks = [p[0] for p in partes]
    motivos = "; ".join(p[1] for p in partes)
    if any(o is False for o in oks):
        return False, motivos
    if any(o is None for o in oks):
        return None, motivos
    return True, motivos


def c(ok_cond, valor, texto):
    """Una condición: None si falta el valor."""
    if valor is None or (not isinstance(valor, (list, dict)) and not num(valor)):
        return None, f"{texto}: sin dato"
    return bool(ok_cond), f"{texto}"


def anos_beneficio(m):
    s = m.get("anos_con_beneficio") or ""
    a, _, b = s.partition(" de ")
    if a.isdigit() and b.isdigit() and int(b) > 0:
        return int(a) == int(b), f"beneficio {s} años"
    return None, "años con beneficio: sin dato"


def margen_op(m):
    s = [v for v in (m.get("margen_operativo_pct") or []) if num(v)]
    return s


def filtros(m):
    banco = m.get("banco")
    ms = m.get("margen_seguridad_pct")
    val = m.get("valor_por_accion") or {}
    precio = m.get("precio")
    roe_ok, roes = todos(m.get("roe_historico_pct"), lambda v: v >= 15)
    fcf_ben = media(m.get("fcf_sobre_beneficio_pct"))
    mo = margen_op(m)
    cv = m.get("crec_ventas_anual_pct")
    impl = m.get("crecimiento_que_descuenta_el_precio_pct")
    c5 = m.get("cotizacion_5a") or {}
    na = (None, "no aplica a bancos (sin flujo de caja libre ni deuda/EBITDA)")
    f = {}

    f["Graham"] = juntar(anos_beneficio(m),
                         c(num(m.get("margen_graham_pct")) and m["margen_graham_pct"] >= 0, m.get("margen_graham_pct"),
                           f"precio bajo el número de Graham (margen {m.get('margen_graham_pct')} %)"),
                         (True, "banco: sin liquidez corriente") if banco else
                         c(num(m.get("liquidez_corriente")) and m["liquidez_corriente"] >= 2, m.get("liquidez_corriente"),
                           f"liquidez corriente {m.get('liquidez_corriente')} (pide ≥ 2)"))

    deuda_buffett = (True, "banco") if banco else (
        (True, "más caja que deuda") if num(m.get("deuda_neta")) and m["deuda_neta"] <= 0 else
        c(num(m.get("deuda_sobre_patrimonio")) and m["deuda_sobre_patrimonio"] < 0.5, m.get("deuda_sobre_patrimonio"),
          f"deuda/patrimonio {m.get('deuda_sobre_patrimonio')} (pide < 0,5)"))
    f["Buffett"] = juntar((roe_ok, f"ROE ≥ 15 % todos los años ({roes})"), deuda_buffett,
                          (True, "banco") if banco else c(fcf_ben is not None and fcf_ben >= 80, fcf_ben,
                                                          f"caja/beneficio medio {None if fcf_ben is None else round(fcf_ben)} % (pide ≈ 100)"),
                          c(num(ms) and ms >= 0, ms, f"precio ≤ valor base (margen {ms} %)"))

    calidad = (roe_ok, f"banco: ROE ≥ 15 % todos los años ({roes})") if banco else \
        c(num(m.get("roic_pct")) and m["roic_pct"] >= 15, m.get("roic_pct"), f"ROIC {m.get('roic_pct')} % (pide ≥ 15)")
    margenes = (None, "márgenes: sin dato") if len(mo) < 2 else \
        (mo[-1] >= sum(mo[:-1]) / len(mo[:-1]) - 1, f"margen operativo último {mo[-1]} % frente a la media anterior")
    f["Munger"] = juntar(calidad, (True, "banco") if banco else margenes,
                         c(num(ms) and ms >= -15, ms, f"precio no desorbitado: ≤ 1,15 × valor base (margen {ms} %)"))

    if banco:
        f["Burry"] = na
    else:
        barato = (m.get("rentab_fcf_pct") or 0) >= 10 or (num(m.get("ev_ebit")) and m["ev_ebit"] < 8)
        datos_b = m.get("rentab_fcf_pct") if num(m.get("rentab_fcf_pct")) else m.get("ev_ebit")
        f["Burry"] = juntar(c(barato, datos_b, f"flujo libre {m.get('rentab_fcf_pct')} % (pide ≥ 10) o EV/EBIT {m.get('ev_ebit')} (pide < 8)"),
                            poca_deuda(m, 2))

    f["Pabrai"] = juntar(c(num(ms) and ms >= 30, ms, f"margen de seguridad {ms} % (pide ≥ 30)"),
                         (True, "banco") if banco else poca_deuda(m, 2),
                         (True, "banco") if banco or not num(m.get("capex_sobre_ventas_pct")) else
                         (m["capex_sobre_ventas_pct"] <= 10, f"inversión/ventas {m['capex_sobre_ventas_pct']} % (pide ≤ 10)"))

    f["Paramés"] = juntar(c(num(val.get("prudente")) and num(precio) and precio <= val["prudente"], val.get("prudente"),
                            f"precio {precio} ≤ valor prudente {val.get('prudente')}"),
                          (True, "banco") if banco else poca_deuda(m, 2))

    f["Lynch"] = juntar(c(num(m.get("peg")) and m["peg"] < 1, m.get("peg"), f"PEG {m.get('peg')} (pide < 1)"),
                        c(num(cv) and cv > 0, cv, f"ventas creciendo ({cv} %/año)"),
                        (True, "banco") if banco else poca_deuda(m, 2))

    mejora = (None, "márgenes: sin dato") if len(mo) < 2 else (mo[-1] >= mo[0], f"margen operativo {mo[0]} → {mo[-1]} %")
    f["Fisher"] = juntar(c(num(cv) and cv >= 10, cv, f"ventas {cv} %/año (pide ≥ 10)"), mejora,
                         (None, "margen: sin dato") if not mo else (mo[-1] >= 15, f"margen operativo {mo[-1]} % (pide ≥ 15)"))

    f["Wood"] = juntar(c(num(cv) and cv >= 15, cv, f"ventas {cv} %/año (pide ≥ 15)"), mejora)

    q = [p["valor"] for p in (m.get("ventas_trimestres") or []) if num(p.get("valor"))]
    acel = (None, "trimestres: sin dato") if len(q) < 2 else (q[-1] > q[0], f"ventas del último trimestre frente al primero de la serie ({len(q)} trimestres)")
    if num(impl) and num(cv):
        desc = (impl <= cv, f"el precio descuenta {impl} %/año y las ventas crecen {cv} %/año")
    else:
        desc = c(num(m.get("peg")) and m["peg"] <= 1.5, m.get("peg"), f"PEG {m.get('peg')} (pide ≤ 1,5)")
    f["Druckenmiller"] = juntar(acel, desc)

    if banco:
        f["Ackman"] = na
    else:
        f["Ackman"] = juntar(c((m.get("rentab_fcf_pct") or -1) >= 5, m.get("rentab_fcf_pct"), f"flujo libre {m.get('rentab_fcf_pct')} % (pide ≥ 5)"),
                             c(fcf_ben is not None and fcf_ben >= 80, fcf_ben, f"caja/beneficio medio {None if fcf_ben is None else round(fcf_ben)} % (pide ≥ 80)"),
                             (None, "margen: sin dato") if not mo else (mo[-1] >= 15, f"margen operativo {mo[-1]} % (pide ≥ 15)"),
                             poca_deuda(m, 2.5))

    if banco:
        f["Taleb"] = (None, "bancos: la fragilidad está en el apalancamiento, se juzga en el análisis completo")
    else:
        f["Taleb"] = juntar(poca_deuda(m, 1),
                            c(num(c5.get("peor_caida_5a_pct")) and c5["peor_caida_5a_pct"] > -40, c5.get("peor_caida_5a_pct"),
                              f"peor caída en 5 años {c5.get('peor_caida_5a_pct')} % (pide > -40)"),
                            c(num(c5.get("volatilidad_anual_pct")) and c5["volatilidad_anual_pct"] < 30, c5.get("volatilidad_anual_pct"),
                              f"volatilidad {c5.get('volatilidad_anual_pct')} % (pide < 30)"))

    f["Damodaran"] = juntar(c(num(ms) and ms >= 0, ms, f"valor base ≥ precio (margen {ms} %)"),
                            (True, "sin DCF al revés") if not (num(impl) and num(cv)) else
                            (impl <= cv, f"crecimiento que descuenta el precio {impl} % ≤ el que ha tenido {cv} %"))
    return f


def evaluar(m):
    f = filtros(m)
    pasan = [k for k in INVERSORES if f[k][0] is True]
    fallan = [k for k in INVERSORES if f[k][0] is False]
    sin = [k for k in INVERSORES if f[k][0] is None]
    moneda = any("Moneda distinta" in a for a in m.get("avisos", []))
    return {"ticker": m["ticker"], "nombre": m.get("nombre"), "precio": m.get("precio"), "moneda": m.get("moneda"),
            "fecha_precio": m.get("fecha_precio"), "banco": m.get("banco"), "aprueban": len(pasan), "suspenden": len(fallan),
            "sin_dato": len(sin), "quienes_aprueban": pasan, "margen_seguridad_pct": m.get("margen_seguridad_pct"),
            "per": m.get("per"), "roe_pct": m.get("roe_pct"), "rentab_fcf_pct": m.get("rentab_fcf_pct"),
            "aviso_moneda": moneda, "filtros": {k: {"ok": v[0], "motivo": v[1]} for k, v in f.items()},
            "avisos": m.get("avisos", [])}


def fmt(x, suf=""):
    return "—" if x is None else (f"{x:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".") + suf if num(x) else str(x))


def main():
    tickers = universo()
    sal = Path(arg("--salida", "criba"))
    carpeta = sal / "datos"
    carpeta.mkdir(parents=True, exist_ok=True)
    hilos = int(arg("--hilos", 3))
    descuento = arg("--descuento", "9")
    print(f"Criba de {len(tickers)} acciones con {hilos} a la vez…", flush=True)
    res, errores = [], []

    def una(t):
        time.sleep(0.5)
        return evaluar(obtener(t, carpeta, descuento))

    with ThreadPoolExecutor(max_workers=hilos) as ex:
        fut = {ex.submit(una, t): t for t in tickers}
        for i, f in enumerate(as_completed(fut), 1):
            t = fut[f]
            try:
                r = f.result()
                res.append(r)
                print(f"  [{i}/{len(tickers)}] {t}: aprueban {r['aprueban']} de 13", flush=True)
            except Exception as e:
                errores.append({"ticker": t, "error": str(e)[:200]})
                print(f"  [{i}/{len(tickers)}] {t}: sin datos ({str(e)[:80]})", flush=True)

    res.sort(key=lambda r: (r["aviso_moneda"], -r["aprueban"], r["suspenden"],
                            -(r["margen_seguridad_pct"] if num(r["margen_seguridad_pct"]) else -999)))
    hoy = date.today().isoformat()
    (sal / f"criba-{hoy}.json").write_text(json.dumps({"fecha": hoy, "descuento_pct": float(descuento), "resultados": res,
                                                       "errores": errores}, ensure_ascii=False, indent=1), encoding="utf-8")

    lineas = [f"# Criba para los 13 inversores · {hoy}", "",
              f"{len(res)} acciones cribadas ({len(errores)} sin datos). Umbrales numéricos de `referencias/inversores.md`, sin rebajar. "
              "Rentabilidad pedida en el DCF: " + f"{descuento} %. Datos de Yahoo Finance, sin contrastar: el análisis completo los contrasta.", "",
              "**Candidatas fuertes:** 7 o más aprueban los números (mayoría del consejo). **En el límite:** 5-6. "
              "Pasar la criba no es pasar el test: falta la parte cualitativa (foso, dirección, noticias). No es asesoramiento financiero.", "",
              "| # | Empresa | Ticker | Precio | Aprueban | Suspenden | Sin dato | Margen seg. | PER | ROE | Flujo libre | Quién aprueba |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(res, 1):
        marca = " ⚠️ moneda" if r["aviso_moneda"] else (" 🏦" if r["banco"] else "")
        lineas.append(f"| {i} | {r['nombre']}{marca} | {r['ticker']} | {fmt(r['precio'])} {r['moneda'] or ''} | **{r['aprueban']}** | "
                      f"{r['suspenden']} | {r['sin_dato']} | {fmt(r['margen_seguridad_pct'], ' %')} | {fmt(r['per'])} | "
                      f"{fmt(r['roe_pct'], ' %')} | {fmt(r['rentab_fcf_pct'], ' %')} | {', '.join(r['quienes_aprueban']) or '—'} |")
    if errores:
        lineas += ["", "**Sin datos:** " + ", ".join(e["ticker"] for e in errores)]
    lineas += ["", "🏦 banco o aseguradora (Burry, Ackman y Taleb no se pueden cribar con números). "
               "⚠️ moneda: cotiza en una moneda y presenta cuentas en otra; sus ratios de precio no valen y va al final."]
    (sal / f"criba-{hoy}.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")

    print()
    for r in res[:15]:
        print(f"  {r['aprueban']:>2}/13  {r['ticker']:<10} {(r['nombre'] or '')[:34]:<34} margen {fmt(r['margen_seguridad_pct'], ' %')}"
              f"{'  ⚠️ moneda' if r['aviso_moneda'] else ''}")
    print(f"\n→ {sal / f'criba-{hoy}.md'}\n→ {sal / f'criba-{hoy}.json'}")


if __name__ == "__main__":
    main()
