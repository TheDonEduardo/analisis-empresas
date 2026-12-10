# Ficha · Interactive Brokers (IBKR, Nasdaq)

**Qué hace:** bróker electrónico mundial: los clientes (particulares, gestores, fondos y otros brókeres que usan su plataforma) compran y venden acciones, opciones, futuros, bonos y divisas en más de 150 mercados. Gana dinero con **comisiones** y, sobre todo, con los **intereses** del efectivo de los clientes y de los préstamos con garantía (margen). Muy automatizada y de costes bajos. La fundó y controla Thomas Peterffy.
**Estructura:** las acciones que cotizan (clase A, ≈445 M) son de IBKR Inc., que solo posee una parte (≈una cuarta parte) del negocio, IBG LLC; el resto es de Peterffy y los empleados vía IBG Holdings. **Todas las métricas están medidas por acción de clase A, con el beneficio que le corresponde** (así sale coherente). Las cifras consolidadas de Yahoo (flujo libre, beneficio operativo, deuda neta) incluyen el dinero de los clientes y la parte de los fundadores: **no sirven** para ratios por acción.
**Sector:** finanzas · bróker y plataforma de inversión.
**Precio:** 79,73 $ el 09-12-2026 (Yahoo). 52 semanas: 62,10-98,75 $. Capitalización de la clase A ≈35.500 M $ (el negocio completo vale unas cuatro veces más al mismo precio). Dividendo trimestral subido de 0,0875 $ a **0,15 $** (rentabilidad ≈0,75 % anualizada). Split de 4 por 1 en junio de 2025 (ya ajustado).

## Cifras contrastadas
- **3T 2026 (publicado el 15-10-2026):** ingresos netos 1.910 M $ (1.870 M ajustados). **Margen antes de impuestos del 78 %**, el octavo trimestre seguido por encima del 70 %. BPA diluido 0,69 $ (0,59 $ un año antes; +17 %). Ingresos por intereses netos ≈1.150-1.190 M $ (+19 %; las fuentes difieren) y comisiones 602 M $ (+12 %). **Cuentas de clientes 5,58 millones (+35 %).** Fuentes: nota de prensa (SEC 8-K, Business Wire/Nasdaq), Investing.com.
- **2025 (Motley Fool):** patrimonio de los clientes +40 % hasta ≈930.000 M $; ingresos por intereses netos 3.560 M $.
- **Sensibilidad a los tipos:** más de la mitad de los ingresos son intereses; con tipos más bajos el margen se estrecha (Nasdaq/Motley Fool, junio de 2026). La empresa publica cuánto cambiaría su ingreso por cada 0,25 puntos de bajada (ver 10-Q; sin dato aquí).
- **Beneficio atribuible a la clase A, 12 meses a 30-09-2026:** 1.177 M $ (Yahoo) = **2,64 $ por acción**. Años: 380 (2022), 600, 755, 984 M $ (2025).

## Lo que salió de metricas.py (por acción de clase A, descuento 10 %)
| Métrica | Valor |
|---|---|
| PER (12 meses) | **30,2** |
| P/VC | 6,62 (valor contable 12,04 $ por acción) |
| ROE | 20,4 % (2025); 13,3 / 16,7 / 17,6 / 18,3 % antes: sube cada año |
| PEG | 1,21 (el BPA creció un 33,7 % al año 2022-2025; recortado al 25 %) |
| Deuda | prácticamente sin deuda financiera (19 M $); el balance de 203.000 M $ es dinero de clientes, segregado |
| Rentabilidad del flujo libre | 3,3 % (usando el beneficio atribuible como flujo libre; el de Yahoo no vale) |
| EV/EBIT y ROIC | 3,4 y 152 %: **no valen** (mezclan el beneficio consolidado con la capitalización de la clase A) |
| Dividendo / recompras | 0,5 % (12 meses; 0,75 % con el nuevo dividendo) · 0,2 %. Acciones de clase A +8,2 % desde 2022 (los fundadores van canjeando las suyas; no es dilución del negocio total) |
| Número de Graham | 26,76 $ (margen -198 %) |
| DCF (beneficio 1.177 M $, crece un 11 / 15 / 19 % 5 años, luego 2 %) | prudente 66,1 · base 79,1 · optimista 95,1 $; margen -0,7 % |
| Crecimiento que descuenta el precio | **15,2 % al año** durante 5 años |
| Valoración tipo banco (patrimonio y ROE) | 20,4 / 23,4 / 26,5 $ (no recoge el crecimiento de un bróker que no necesita capital: tómala como suelo muy prudente) |
| Cotización | 1 año +24,3 % · 3 años +56,5 %/año · 5 años +33,1 %/año · volatilidad 36 % · peor caída -37,6 % (10-02-2025 → 31-03-2025) |

**Clave para votar:** negocio excelente (márgenes del 78 %, cuentas +35 %, crecimiento sin capital), pero el precio ya pide un 15 % anual de crecimiento del beneficio durante 5 años, y una buena parte del beneficio depende de que los tipos de interés no bajen mucho.

**Archivos:** `/home/user/analisis-empresas/analisis/IBKR/empresa-IBKR.json` y `/home/user/analisis-empresas/analisis/IBKR/metricas-IBKR.json`. Métodos: `/home/user/analisis-empresas/.claude/skills/inversores-legendarios/referencias/inversores.md`.

**Fuentes:** nota de prensa del 3T 2026 (https://www.nasdaq.com/press-release/interactive-brokers-group-announces-3q2026-results-2026-10-15 ; SEC: https://www.sec.gov/Archives/edgar/data/0001381197/000138119726000154/ibkr-ex99_1.htm); llamada de resultados (https://www.investing.com/news/transcripts/earnings-call-transcript-interactive-brokers-posts-q3-2026-revenue-beat-93CH-4952716); tipos de interés (https://nasdaq.com/articles/interactive-brokers-quietly-winning-while-interest-rates-stay-high).
