# Seis años después: la hipótesis se sostiene (2026)

En 2020 este repositorio planteó una hipótesis incómoda: la volatilidad del
Bitcoin es tan extrema que ninguna predicción logra una sombra de éxito, y
si existiera una fórmula, al usarla todos se desvanecería.

El 12 de diciembre de 2026 volvimos a ejecutar la idea con datos actuales.

## Experimento

- Datos: 721 velas de 1 minuto BTC/USD de Kraken.
- Precio: de 47.524 a 47.916 USD. Volatilidad por minuto: 0,0499 %.
- Método: regresión bayesiana con ventanas de 30, 60 y 120 minutos
  (similitud por correlación, peso 2, ecuación 6 del paper de referencia),
  combinadas con regresión lineal.
- Evaluación walk-forward fuera de muestra: 210 predicciones, sin mirar
  el futuro. Código en `bitcoin_2026.py`, datos en `datos-2026.json`.

## Resultados

| Métrica | Valor |
|---|---|
| MSE del modelo | 0,002066 |
| MSE de predecir siempre cero | 0,002058 |
| Mejora frente a no predecir nada | −0,41 % (peor) |
| Acierto de dirección | 51,9 % (azar: 50 %) |
| Correlación predicción-realidad | 0,056 |
| z frente al azar | 0,55 (no significativo) |

Conclusión: no hay ventaja predictiva clara. La hipótesis de 2020 se sostiene.

## Qué dice la literatura

- El estudio de Bollen et al. (2011) que predecía la bolsa con Twitter al
  86,7 % no replicó fuera de muestra (Lachanski & Pav, 2017).
- La atención (Google Trends, Wikipedia) correlaciona fuerte con el precio
  (Kristoufek, 2013: 0,8786 y 0,8271), pero la relación es bidireccional:
  la atención reacciona más de lo que anticipa.
- Hudson & Urquhart (2021): unas 14.919 reglas técnicas ganan dentro de
  muestra; fuera de muestra, sin predictibilidad en BTC.
- El momentum de 1 a 4 semanas fue real en el mercado joven
  (Liu & Tsyvinski, 2021) y se desvanece al madurar.
- La manipulación sí está documentada: el bot de Mt. Gox empujó el precio
  de 150 a 1.000 USD (Gandal et al., 2018); el 1 % de las horas con emisión
  de Tether se asocia al 58,8 % del retorno 2017-18 (Griffin & Shams, 2020).

## Próximos experimentos replicables en casa

1. La hora maldita 21-23 UTC tras los ETF, pre-registrada, con costes.
2. Picos de atención en Wikipedia cruzados con tendencia, walk-forward.
3. Estudio de eventos de ballenas públicas, 15 min a 24 h, con control.

Regla anti-humo: pre-registro y un solo test final.

— Stojan y Latigo-Max, 12 de diciembre de 2026.
