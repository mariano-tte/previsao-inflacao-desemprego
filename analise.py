"""Previsão da inflação trimestral: ARIMA vs. previsão ingênua (último valor).

Dados: statsmodels macrodata (EUA, 1959-2009), sem download.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.arima.model import ARIMA

df = sm.datasets.macrodata.load_pandas().data
infl = pd.Series(df["infl"].values, index=pd.period_range("1959Q1", periods=len(df), freq="Q"))

h = 20                      # horizonte de teste: últimos 20 trimestres
treino, teste = infl.iloc[:-h], infl.iloc[-h:]

# Previsão ingênua de um passo à frente (mesmo horizonte do ARIMA):
# a previsão para t é o valor observado em t-1
ingenua_1p = np.concatenate([[treino.iloc[-1]], teste.values[:-1]])

# Previsão ingênua de 20 passos (último valor do treino repetido); horizonte diferente do ARIMA
ingenua_20p = np.repeat(treino.iloc[-1], h)

# ARIMA(2,0,0) ajustado no treino e previsões one-step-ahead no teste
previsoes = []
historico = list(treino)
for t in range(h):
    m = ARIMA(historico, order=(2, 0, 0)).fit()
    previsoes.append(m.forecast(1)[0])
    historico.append(teste.iloc[t])
previsoes = np.array(previsoes)

rmse = lambda p: float(np.sqrt(np.mean((teste.values - p) ** 2)))
resultado = pd.DataFrame({
    "modelo": ["Ingênua (1 passo)", "ARIMA(2,0,0) (1 passo)", "Ingênua (20 passos)"],
    "RMSE": [rmse(ingenua_1p), rmse(previsoes), rmse(ingenua_20p)],
})
print(resultado.to_string(index=False, float_format="%.3f"))

Path("saidas").mkdir(exist_ok=True)
resultado.to_csv("saidas/comparacao_previsao.csv", index=False)
