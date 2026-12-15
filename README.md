# Bayesian Regression and Bitcoin

### ¿Se puede predecir el precio de Bitcoin?

Este repositorio nació en 2020 con una pregunta y una sospecha. La pregunta era si la regresión bayesiana podía anticipar las variaciones del precio de Bitcoin. La sospecha, escrita entonces por su autor, era más incómoda:

> *La volatilidad es tan extrema que no hay predicción que logre una sombra de éxito. Y si existiera una fórmula, al tenerla un gran número de personas, la fórmula se desvanecería: no podemos ganar dinero si todos compramos y retiramos al mismo tiempo.*

Seis años después, volvimos a poner la idea a prueba con datos actuales. **La hipótesis se sostiene.**

---

## Actualización 2026

El 12 de diciembre de 2026 repetimos el experimento con datos nuevos de Kraken y evaluación honesta, sin mirar el futuro:

- **Datos:** 721 velas de 1 minuto BTC/USD. Precio de 47.524 a 47.916 USD, volatilidad por minuto del 0,0499 %.
- **Método:** regresión bayesiana con ventanas de 30, 60 y 120 minutos (similitud por correlación, ecuación 6 del paper de referencia), combinada con regresión lineal.
- **Evaluación:** walk-forward fuera de muestra, 210 predicciones.

| Métrica | Valor |
|---|---|
| MSE del modelo | 0,002066 |
| MSE de predecir siempre cero | 0,002058 |
| Mejora frente a no predecir nada | **−0,41 % (peor)** |
| Acierto de dirección | 51,9 % (azar: 50 %) |
| Correlación predicción–realidad | 0,056 |
| Significancia frente al azar | z = 0,55, no significativo |

El modelo no le gana a predecir «no pasará nada». No hay ventaja predictiva clara, exactamente como se sospechó en 2020.

El estudio completo, con la literatura científica que lo respalda (el estudio de Twitter que no replicó, la atención que reacciona en vez de anticipar, las 14.919 reglas técnicas que mueren fuera de muestra y la manipulación documentada de Mt. Gox y Tether), está en **[`ESTUDIO-2026.md`](ESTUDIO-2026.md)**. El código es **[`bitcoin_2026.py`](bitcoin_2026.py)** y los datos, **[`datos-2026.json`](datos-2026.json)**.

---

## La hipótesis original (2020)

La idea de generar dinero a partir de las criptomonedas es alucinante, y este proyecto busca justo eso. Sin embargo, quizá vamos por el camino equivocado.

Las transacciones sobre Bitcoin —o cualquier otra criptomoneda— son extremadamente volátiles. Al ser tan extrema la volatilidad, no hay predicción que logre una sombra de éxito.

Existen estudios que analizan Twitter y sus trending topics o hashtags intentando predecir hacia dónde se dirigirá el precio. Hasta ahora no han logrado resultados concluyentes. A pesar de eso, el análisis de internet puede predecir en parte el precio, sobre todo por la cantidad de información existente: se pueden comparar las noticias con el precio de la criptomoneda.

El principal problema es el poco tiempo de vida de Bitcoin. Aún no podemos analizar su reacción ante diferentes crisis financieras. Con la crisis del COVID-19 se están dando escenarios que lo ponen a prueba, sobre todo porque las personas buscan un refugio para su dinero. En próximas crisis, estas curvas pueden repetirse.

La mejor forma de saber lo que viene es estar atentos y analizar el precio en diferentes fechas. Probablemente no lo sepamos, pero nuestro cerebro generará un aprendizaje inconsciente sobre el precio de Bitcoin.

Y la idea central: si existiera una forma de predecir el valor de Bitcoin en el futuro, la fórmula serviría solo para unos pocos. Al tener un gran número de personas la misma fórmula, la fórmula se desvanece. No podemos ganar dinero invirtiendo en acciones si todos compramos y retiramos el dinero al mismo tiempo. Lo mismo pasa con Bitcoin.

---

## El experimento original

Predicción de variaciones del precio de Bitcoin usando regresión bayesiana, siguiendo el paper de referencia: [arXiv:1410.1231](https://arxiv.org/pdf/1410.1231.pdf).

**Datos.** Los datos originales provienen de [api.bitcoincharts.com](http://api.bitcoincharts.com/v1/csv/), con tres atributos: tiempo en epoch, precio en USD por bitcoin y cantidad de la transacción. Solo los dos primeros son relevantes. Para espaciar los registros de forma uniforme, las transacciones dentro de cada ventana de 20 segundos se promediaron en un solo registro; las ventanas vacías se rellenaron con los precios de las 20 observaciones anteriores asumiendo una distribución gaussiana. El resultado limpio está en `dataset.csv`.

El conjunto se dividió en tres subconjuntos de 50 variaciones cada uno: `train1`, `train2` y `test`. Cada subconjunto tiene tres archivos: `*_90.csv` (30 minutos de variaciones), `*_180.csv` (60 minutos) y `*_360.csv` (120 minutos).

**Pasos.**

1. Calcular las variaciones de precio (Δp1, Δp2, Δp3) para `train2` usando `train1` como entrada de la ecuación de regresión bayesiana (ecuación 6), con la métrica de similitud (ecuación 9) en lugar de la distancia euclidiana.
2. Calcular los parámetros de regresión lineal (w0, w1, w2, w3) con el mejor ajuste (ecuación 8), usando la función `ols` de `statsmodels.formula.api` con Δp1, Δp2 y Δp3 como covariables. Los datos del libro de órdenes no se consideraron, así que el término rw4 no está en el modelo.
3. Usar el modelo lineal y las estimaciones bayesianas para predecir las variaciones del conjunto `test`, calculadas igual que las de `train2`, con `train1` como entrada.
4. Calcular el error cuadrático medio (MSE) sobre las 50 predicciones de `test`.

---

## Próximos experimentos

Ideas replicables en casa, con regla anti-humo: pre-registro y un solo test final.

1. La «hora maldita» 21–23 UTC tras los ETF, pre-registrada y con costes.
2. Picos de atención en Wikipedia cruzados con tendencia, walk-forward.
3. Estudio de eventos de ballenas públicas, de 15 minutos a 24 horas, con control.

---

*Proyecto de Stojan Gasic. Hipótesis y experimento original: 2020. Actualización: diciembre de 2026, junto a Latigo-Max.*
