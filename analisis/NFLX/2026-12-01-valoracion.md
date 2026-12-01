# NFLX — Valoración (analista-de-valoracion)

**Fecha:** 2026-12-01 · **Modo:** encadenado (contrato de `2026-12-01-tesis.md`, confirmado) · **Cálculos:** `2026-12-01-dcf.py` (importes en $M) · **Estado:** Vigilancia (no está en cartera)

## Paso 0 — Datos

| Dato | Valor | Periodo | Fuente |
| :--- | :--- | :--- | :--- |
| Precio | $60,95 | 1-dic-2026 | IBKR |
| Acciones diluidas | ≈ 4.211M (implícitas en 3.664 / 0,87) | Q3 2026 | Cálculo; dato exacto `no disponible` |
| Capitalización | ≈ $256.660M | — | Cálculo |
| Ventas | Q3 2026 $12.870M (+12 %); guía 2026 $51.100M (+13 %); guía Q4 $13.400M | — | 8-K Q3 2026 |
| EBIT | Q3 $4.459M (34,6 %); guía 2026: margen 31,5 % | — | 8-K Q3 |
| Beneficio neto / BPA | Q3 $3.664M / $0,87; guía Q4 BPA $0,67 | — | 8-K Q3 |
| OCF / FCF | Q3: OCF $3.160M / FCF $2.880M; FCF 2026e ≈ $12.000M (s) | — | 8-K Q3 / prensa |
| Capex | Q3 ≈ $280M (OCF − FCF) | — | Cálculo |
| SBC | `no disponible` | — | — |
| Deuda | ≈ $15.100M ($2.470M a corto plazo) | 30-sep-2026 | 10-Q (vía resúmenes) |
| Caja | ≈ $8.200M | 30-sep-2026 | (s) |
| Obligaciones de contenido | $25.200M ($19.600M fuera de balance) | 30-sep-2026 | 10-Q |
| Intereses / tasa impositiva | `no disponible` | — | — |
| Consenso BPA | 2026 ≈ $3,57-3,66 (incluye la indemnización de WBD); 2027 ≈ $3,77-3,82 | Oct-nov 2026 | TIKR / Yahoo / Chartmill (s) |

**Clasificación:** Crecimiento con beneficios (en transición hacia madura).

## Paso 1 — DCF inverso

Faltan intereses y SBC, así que se usa el **FCF 2026e ($12.000M, antes de SBC)** frente a la capitalización: **g implícito = 6,5 % anual** durante 10 años. Referencias: ventas +13 % (guía 2026); consenso de BPA 2027 +5,7 % sobre una base inflada por la indemnización (TIKR). Expectativa **conservadora** frente al crecimiento de ventas, y razonable si la interacción se estanca.

## Paso 2 — DCF directo (contrato)

Supuestos: Año 0 = 2026e ($51.100M); margen FCFF inicial del 23,5 % (FCF/ventas 2026e) que converge al objetivo en el Año 5; WACC 9 %; g 2,5 %. Puente: `EV − deuda neta 6.900`. Las obligaciones de contenido van dentro del FCFF.

| Escenario | Prob. | Ventas A5 / A10 | Margen FCFF | VP flujos | VP valor terminal | EV | Equity | Acciones | **Valor/acción** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Pesimista | 25 % | $65.000M / $75.000M | 20 % | $84.634M | $99.916M (VT 236.538) | $184.550M | $177.650M | 4.100M | **$43,33** |
| Base | 50 % | $78.000M / $105.000M | 26 % | $124.435M | $181.848M (VT 430.500) | $306.283M | $299.383M | 3.800M | **$78,79** |
| Optimista | 25 % | $88.000M / $130.000M | 30 % | $158.829M | $259.783M (VT 615.000) | $418.611M | $411.711M | 3.600M | **$114,36** |

Ejemplo de auditoría (base, Año 5): $78.000M × 26 % = $20.280M → VP = 20.280 / 1,09^5 = $13.181M. VT = 105.000 × 0,26 × 1,025 / 0,065 = $430.500M → VP = $181.848M.

**Valor esperado ponderado** = 0,25 × 43,33 + 0,50 × 78,79 + 0,25 × 114,36 = 10,83 + 39,40 + 28,59 = **$78,82**

**Sensibilidad (base):**

| WACC \ g | 2 % | 2,5 % | 3 % |
| :--- | :--- | :--- | :--- |
| 8 % | 89,20 | 94,64 | 101,18 |
| 9 % | 75,15 | **78,79** | 83,03 |
| 10 % | 64,67 | 67,21 | 70,11 |

> **Nota:** el margen FCFF base (26 %) supera el FCF/ventas actual antes de SBC (23,5 %). Si el SBC ronda el 2-3 % de las ventas (`no disponible`), el margen real después de SBC sería ≈ 21 %, más cerca del pesimista. Por eso la confianza se rebaja a media.

## Paso 3 — Múltiplos (PER adelantado)

| Comparable | Por qué encaja | PER adelantado |
| :--- | :--- | :--- |
| Alphabet (YouTube) | Principal rival por la atención en vídeo | ≈ 26,1x (sin fecha) |
| Microsoft | Megacap tecnológica de referencia | ≈ 26x (TIKR, nov-26) |
| Amazon (Prime Video) | Streaming dentro de un ecosistema | ≈ 26,9x (sin fecha) |
| Disney / Spotify | Medios y suscripciones | `no disponible` |
| **Mediana** | — | **≈ 26,1x** |
| NFLX | — | ≈ 16,2x ($60,95 / $3,77 BPA 2027e); TIKR: ≈ 17x, la mitad de su media a 5 años |
| Media sectorial a 5 años | — | `no disponible` |

## Paso 4 — PEG (indicador)

Distorsionado: el BPA de 2026 incluye la indemnización de WBD ($2.800M), lo que deprime el crecimiento de 2027 (+5,7 % titular → PEG ≈ 2,8). Sin la indemnización, el crecimiento subyacente es mayor (`no disponible`). No es concluyente.

## Paso 5 — Calidad y riesgos

| Métrica | Dato |
| :--- | :--- |
| ROIC | `no disponible` (margen operativo del 34,6 % y FCF ≈ $12.000M apuntan a un ROIC alto) |
| Deuda neta / EBITDA | ≈ 6.900 / EBITDA `no disponible`; deuda neta < 0,5x el EBIT anualizado (≈ $16.000M) |
| Márgenes | Operativo: 28,2 % (Q3 2025) → 34,6 % (Q3 2026); guía 2026: 31,5 %; FCF/ventas ≈ 23,5 % |
| Dilución | Recompras netas: 63,9M acciones en el Q3 (≈ 1,5 % del total en un trimestre) |
| Partidas no recurrentes | Indemnización de WBD de $2.800M (2026); cargo fiscal de $619M en Brasil (Q3 2025) |
| Concentración | Sin cliente dominante |

## Paso 6 — Conclusión

1. **Rango de valor:** $43,33 — **$78,79** — $114,36. El precio ($60,95) está entre el pesimista y el base (49 % del recorrido). **Valor esperado ponderado: $78,82.**
2. **Margen de seguridad (base):** (78,79 − 60,95) / 78,79 = **+22,6 %**. Frente al valor ponderado: +22,7 %.
3. **Veredicto: infravalorada.** Confianza **media**: el negocio y la caja están verificados, pero falta el SBC (el margen FCFF base podría ser optimista), las acciones son aproximadas y la tesis depende de que la interacción no se estanque.
4. **Dato de invalidación:** la guía de 2027 (≈ 20-ene-2027). Un crecimiento de ventas ≤ +7 % o un margen operativo < 30 % movería el valor hacia el pesimista ($43).
5. **Contexto competitivo y de mercado:**

   Netflix es el líder mundial del streaming de suscripción con márgenes de récord (34,6 % en el Q3 2026), pero compite por el tiempo de visionado con YouTube y el vídeo corto, y desde 2026 con un Paramount Skydance ampliado con Warner Bros. Discovery, tras renunciar a esa compra y cobrar $2.800M de indemnización.

   La acción cotiza cerca del mínimo de 52 semanas ($56,56) y un 44 % por debajo del máximo ($109,73), tras recortar la guía de publicidad 2026 a ≈ $2.700M y el FCF a ≈ $12.000M en los resultados de octubre de 2026. Cotiza a ≈ 16x el BPA 2027e, frente a ≈ 26x de las megacaps comparables.
6. **Aviso:** análisis formativo; no constituye recomendación de inversión. El momento de entrada se decide con análisis técnico y gestión del riesgo.

## Registro

Google Sheets, fila 28 (A-E, G-I, Q-R; Estado `Vigilancia`; Modelo `Claude`). Las fórmulas calculan un precio de $61,02 y un margen del 22,55 %. K-P quedan vacías hasta ejecutar `gestor-de-ejecucion`.

## Fuentes

- https://www.sec.gov/Archives/edgar/data/0001065280/000106528026000290/ex991_q326.htm
- https://www.sec.gov/Archives/edgar/data/0001065280/000106528026000291/nflx-20260930.htm
- https://www.tikr.com/blog/josh-brown-netflix-can-clear-wall-streets-10-6-growth-bar-standing-on-their-head
- https://finance.yahoo.com/quote/nflx/analysis/ · https://www.chartmill.com/stock/quote/NFLX/estimates
- https://www.mitrade.com/insights/news/live-news/article-8-2159607-20261013
