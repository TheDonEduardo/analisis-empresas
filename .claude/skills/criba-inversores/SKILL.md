---
name: criba-inversores
description: Criba previa para la skill inversores-legendarios. Repasa un índice entero (IBEX 35, Euro Stoxx 50, S&P 500) o una lista de tickers, aplica a cada acción los umbrales numéricos de los 13 inversores (Graham, Buffett, Munger, Burry, Pabrai, Paramés, Lynch, Fisher, Wood, Druckenmiller, Ackman, Taleb, Damodaran) sin rebajarlos, y las ordena por cuántos aprobarían los números. Así solo las que tienen opciones pasan al consejo completo. Úsala cuando alguien diga "busca acciones que pasen el test", "¿qué empresas del IBEX pasarían?", "criba el S&P 500", "/criba-inversores" o pida candidatas para los inversores legendarios. No es asesoramiento financiero.
---

# Criba para los 13 inversores

El test de `inversores-legendarios` es duro a propósito y casi nada lo pasa. Esta skill **no lo suaviza**: busca antes, entre muchas acciones, las pocas que tienen opciones de pasarlo, para no gastar el consejo completo en empresas que suspenderán seguro.

Usa los **mismos datos y las mismas métricas** que el test (`inversores-legendarios/scripts/datos.py` y `metricas.py`) y, para cada inversor, los **umbrales numéricos** de `inversores-legendarios/referencias/inversores.md`, tal cual. Lo cualitativo (el foso, la dirección, las noticias) no se criba: lo juzga después el consejo completo.

**No es asesoramiento financiero.** Dilo en el chat.

## 1. Qué cribar
- Listas incluidas: `ibex35`, `eurostoxx50` (en `listas/`, composición aproximada de finales de 2026) y `sp500` (se baja de Wikipedia al momento).
- O tickers sueltos con `--tickers ITX.MC,ASML.AS,NVDA`, o un archivo con uno por línea con `--archivo lista.txt`.
- Si la persona no dice nada, pregunta qué universo quiere; si dice "España", `ibex35`.

## 2. Lanzar la criba
Una orden sencilla, con la ruta completa (sin `cd` ni `&&`):
```bash
python3 <carpeta de esta skill>/scripts/criba.py ibex35 --salida criba
```
- Se pueden juntar listas: `ibex35 eurostoxx50`.
- `--hilos 3` por defecto: no lo subas, Yahoo corta si se le piden demasiadas a la vez. El IBEX tarda 2-3 minutos; el S&P 500, unos 20-30: lánzalo en segundo plano y avisa.
- `--descuento 9` por defecto, el mismo que el test.

Escribe en la carpeta de salida `criba-AAAA-MM-DD.md` (la tabla), `criba-AAAA-MM-DD.json` (cada filtro con su motivo) y `datos/` con los `empresa-` y `metricas-TICKER.json` de cada acción.

## 3. Cómo leer el resultado
- **Candidatas fuertes:** 7 o más de 13 aprueban los números, la mayoría del consejo.
- **En el límite:** 5 o 6.
- El resto, el consejo completo las suspendería casi seguro.
- 🏦 banco o aseguradora: Burry, Ackman y Taleb no tienen criterio numérico para ellos y quedan «sin dato», así que como mucho llegan a 10.
- ⚠️ moneda: cotiza en una moneda y presenta cuentas en otra. Sus ratios de precio no valen y van al final.

## 4. Contestar
En el chat, corto:
1. Cuántas se han cribado y cuántas son candidatas fuertes y en el límite.
2. La tabla de las 10 primeras: empresa, ticker, cuántos aprueban, margen de seguridad y quién aprueba.
3. Para las candidatas, lo que más las frena (el filtro que fallan y por qué, del `.json`), y **avisos que el número no ve**: por ejemplo, una empresa que viene de pérdidas o de una crisis puede mostrar un crecimiento y una mejora de márgenes que no se repetirán (los datos de Yahoo solo cubren 4 años).
4. La ruta de la tabla y el aviso de que no es asesoramiento.
5. Ofrece pasar las candidatas por `/inversores-legendarios`, de una en una o dos a dos para compararlas. Los `empresa-` y `metricas-TICKER.json` de `datos/` sirven como Fase 1 del test: contrasta igualmente las tres cifras clave antes de lanzar los agentes.

## Reglas
- **No rebajes ningún umbral** para que salgan más candidatas. Si no sale ninguna, se dice así: es información útil.
- **Nada inventado:** las cifras salen de los `.json`. Los datos de Yahoo están sin contrastar; el test completo los contrasta.
- No digas «compra» ni «vende»: la criba solo dice qué empresas tienen los números para que el consejo las mire en serio.
