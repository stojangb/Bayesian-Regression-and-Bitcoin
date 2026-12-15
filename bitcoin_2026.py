"""Comprobacion de la hipotesis de Stojan (2020):
la volatilidad del Bitcoin impide predecir su variacion con regresion bayesiana.

Programa nuevo, inspirado en el repo Bayesian-Regression-and-Bitcoin.
Datos: velas de 1 minuto BTC/USD de Kraken (ultimas ~720).
Metodo: para cada ventana (30, 60, 120 min) se busca en el pasado la
ventana mas parecida por correlacion y se predice la variacion siguiente
como media ponderada por similitud (ecuacion 6 del paper, peso 2).
Luego regresion lineal combina las tres predicciones.
Evaluacion walk-forward: solo se usa pasado para predecir futuro.
"""
import json, urllib.request
import numpy as np

URL = "https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1"
with urllib.request.urlopen(URL, timeout=30) as r:
    data = json.load(r)
candles = data["result"]["XXBTZUSD"]
close = np.array([float(c[4]) for c in candles])
print(f"Velas de 1 min: {len(close)}")
print(f"Precio inicial: {close[0]:.1f}  final: {close[-1]:.1f} USD")
ret = np.diff(np.log(close)) * 100  # variaciones % por minuto
print(f"Volatilidad por minuto (desv. tipica): {ret.std():.4f} %")

def similarity(a, b):
    a = a - a.mean(); b = b - b.mean()
    d = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / d) if d else 0.0

def predict_delta(history_ret, window, weight=2.0):
    """Predice la siguiente variacion usando ventanas pasadas similares."""
    if len(history_ret) < window + 30:
        return 0.0
    current = history_ret[-window:]
    preds, weights = [], []
    for start in range(0, len(history_ret) - window - 1, 5):
        past = history_ret[start:start + window]
        s = similarity(past, current)
        preds.append(history_ret[start + window])
        weights.append(np.exp(weight * s))
    preds = np.array(preds); weights = np.array(weights)
    return float(np.average(preds, weights=weights))

# Walk-forward: predecir cada minuto a partir de cierto punto
start_at = 300
rows = []
for t in range(start_at, len(ret)):
    hist = ret[:t]
    p30 = predict_delta(hist, 30)
    p60 = predict_delta(hist, 60)
    p120 = predict_delta(hist, 120)
    rows.append((ret[t], p30, p60, p120))
rows = np.array(rows)
actual, preds = rows[:, 0], rows[:, 1:]
half = len(rows) // 2
# Ajuste lineal en la primera mitad, evaluacion en la segunda
X_train = np.column_stack([np.ones(half), preds[:half]])
coef, *_ = np.linalg.lstsq(X_train, actual[:half], rcond=None)
X_test = np.column_stack([np.ones(len(rows) - half), preds[half:]])
pred = X_test @ coef
y = actual[half:]
print(f"\nPredicciones evaluadas (fuera de muestra): {len(y)}")
print(f"Coeficientes: {coef.round(4)}")
mse_model = float(np.mean((y - pred) ** 2))
mse_zero = float(np.mean(y ** 2))  # predecir siempre 0
print(f"MSE modelo:        {mse_model:.6f}")
print(f"MSE predecir cero: {mse_zero:.6f}")
print(f"Mejora vs cero:    {(1 - mse_model / mse_zero) * 100:.2f} %")
acc = float(np.mean(np.sign(pred) == np.sign(y)))
print(f"Acierto de direccion: {acc * 100:.1f} %  (azar = 50 %)")
corr = float(np.corrcoef(pred, y)[0, 1])
print(f"Correlacion prediccion-realidad: {corr:.3f}")
# Significatividad aproximada del acierto (binomial)
n = len(y); z = (acc - 0.5) / np.sqrt(0.25 / n)
print(f"z frente al azar: {z:.2f}  (|z|>2 seria significativo)")
print("\nConclusion:", "la hipotesis se sostiene: no hay ventaja predictiva clara."
      if abs(z) < 2 else "hay senal por encima del azar en esta muestra.")

# Exportar datos para la web
import json as _json
out = {
 "precio": close.tolist(),
 "actual": y.tolist(),
 "pred": pred.tolist(),
 "mse_modelo": mse_model, "mse_cero": mse_zero,
 "acierto": acc, "correlacion": corr, "z": float(z),
 "volatilidad_min": float(ret.std()),
 "coef": coef.tolist(),
}
with open('/home/hatch/workspace/repos/bitcoin-datos.json','w') as f:
    _json.dump(out, f)
print('datos exportados')
