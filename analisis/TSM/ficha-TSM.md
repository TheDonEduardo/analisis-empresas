# Ficha: TSMC (TSM, ADR en NYSE)

**Qué hace:** fabrica chips por encargo para otros. Es el mayor fabricante del mundo y casi el único en los nodos más avanzados (3 nm y 2 nm). Sus clientes son Nvidia, Apple, AMD, Broadcom… Sector: semiconductores.

**Precio:** 330,97 $ por ADR el 11-12-2026 (Yahoo Finance). Cada ADR equivale a 5 acciones de Taiwán.
- Rango de 52 semanas: 275,08-487,47 $, así que cotiza un 32 % por debajo del máximo.
- Capitalización ≈ 1,72 billones $ (5.186 M de ADR equivalentes).
- Rentabilidad: +13,3 % en un año y +23,3 % al año en cinco. Volatilidad del 40 %. Peor caída: −55,9 % (2022).

## Conversión (importante)
Las cuentas están en dólares taiwaneses (TWD). Las he pasado a dólares a **31,8 TWD por dólar**, el tipo que cita una fuente para la previsión del 4T ([cryptobriefing](https://cryptobriefing.com/tsmc-q4-revenue-may-miss-guidance/)), y por ADR. Si el tipo cambia, cambian las cifras en dólares.

## Cifras contrastadas
- **Ventas de noviembre de 2026:** 561.910 M TWD (≈17.000 M $), un 4,3 % menos que en octubre y un 63,5 % más que hace un año. De enero a noviembre: 5.047.520 M TWD (+45,3 %). Fuente: [nota de TSMC](https://pr.tsmc.com/english/news/3361).
- **4T:** una fuente estima que las ventas pueden quedar un 2 % por debajo de lo previsto (cryptobriefing). La acción bajó un 1 % tras el dato ([Benzinga](https://www.benzinga.com/node/64024115), [Stocktwits](https://stocktwits.com/news-articles/markets/equity/tsmc-november-sales-jumps-64-but-stock-keeps-sliding/cN5ZH3OR9Du)).
- **Beneficio neto trimestral (TWD):** 452 / 485 / 572 / 707 / 763 mil millones (3T 2025 → 3T 2026). **Se acelera.**
- **Beneficio operativo trimestral (TWD):** 501 / 565 / 659 / 767 / 876 mil millones.

## Datos en dólares (ajustes-TSM.json)
- Beneficio de 12 meses: ≈ 79.500 M $.
- Flujo libre (la caja que sobra tras invertir) de 12 meses: ≈ 45.800 M $. Lo frena la gran inversión en fábricas, que fue de 1.283.000 M TWD en 2025 (≈ 40.000 M $).
- Beneficio operativo de 12 meses: ≈ 90.200 M $.
- Patrimonio: ≈ 168.400 M $ (31-12-2025).
- **Caja neta: ≈ 64.900 M $** (caja de 3.128.000 M menos deuda de 1.065.000 M TWD).
- Crecimiento supuesto: 18 %. Descuento: 10 %, por el riesgo geopolítico de Taiwán.

## Métricas (metricas-TSM.json)
| Métrica | Valor |
|---|---|
| PER (años de beneficio que pagas) | 21,6 (BPA ≈ 15,3 $ por ADR) |
| P/VC (precio frente al valor en libros) | 10,2 (sobre el patrimonio de 2025, ya desfasado) |
| ROE (rentabilidad del patrimonio) | 35,4 % (historia 34,2 / 24,8 / 27,3 / 31,7 %) |
| ROIC (rentabilidad del capital invertido) | **el 1,2 % del script está mal** (mezcla monedas). Cuenta propia ≈ 35-38 % |
| PEG | 1,1 (BPA +19,6 % al año) |
| Deuda/patrimonio | **el 6,32 está mal** (mezcla monedas). Real: 1.065 ÷ 5.355 ≈ 0,20 |
| Liquidez corriente | 2,51 |
| Net-net | **el 246,89 está mal** (mezcla monedas): no sirve |
| Rentabilidad del flujo libre | 2,7 % |
| EV/EBIT | 18,3 |
| Dividendo | 1,2 % |
| Flujo libre sobre beneficio | 52 / 34 / 74 / 58 % |
| Número de Graham | 105,82 $ (el precio es 3,1 veces mayor) |
| DCF (14 / 18 / 22 %, después 2 %, descuento 10 %) | 228,11 / 278,86 / 340,54 $ (margen −18,7 %) |
| Crecimiento que descuenta el precio | 21,4 % al año |

**Otros escenarios** (mismo DCF, con la caja neta sumada):
- Flujo de 45.800 M $: creciendo un 10 %, 186,5 $; un 15 %, 239,9 $.
- Flujo de 60.000 M $ creciendo un 12 %: 266,4 $.
- Flujo de 70.000 M $ creciendo un 15 %: 360,0 $.
- Flujo de 80.000 M $ creciendo un 12 %: 351,0 $. Ese flujo sería posible si la inversión dejara de subir.

## Avisos
- El DCF castiga a TSMC porque invierte mucho. Con el beneficio creciendo un 45 % en 2026, el flujo puede subir rápido.
- **Riesgos:**
  - Geopolítica: China y Taiwán.
  - Aranceles y controles de exportación en EE. UU.
  - Que el ciclo de la IA llegue a su techo.
  - Depender de pocos clientes: Nvidia y Apple.
- Próximos resultados: el 4T 2026, hacia mediados de enero de 2027 (fecha por confirmar).

Archivos: `/home/user/analisis-empresas/analisis/TSM/empresa-TSM.json` (en TWD) y `/home/user/analisis-empresas/analisis/TSM/metricas-TSM.json`.
