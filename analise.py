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

# Previsão ingênua: repete o último valor observado
ingenua = np.repeat(treino.iloc[-1], h)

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
    "modelo": ["Ingênua (último valor)", "ARIMA(2,0,0)"],
    "RMSE": [rmse(ingenua), rmse(previsoes)],
})
print(resultado.to_string(index=False, float_format="%.3f"))

Path("saidas").mkdir(exist_ok=True)
resultado.to_csv("saidas/comparacao_previsao.csv", index=False)
