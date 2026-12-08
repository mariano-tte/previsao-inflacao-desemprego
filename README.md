# Previsão de inflação: ARIMA vs. previsão ingênua

Comparação de um modelo ARIMA com a previsão ingênua (repetir o último valor observado) para a inflação trimestral dos EUA.

## Pergunta

Um modelo ARIMA prevê melhor a inflação trimestral do que a regra mais simples possível?

## Dados

`macrodata` (statsmodels): dados trimestrais dos EUA, 1959–2009. Incluído no pacote; não requer download.

## Metodologia

- Teste nos últimos 20 trimestres (divisão temporal, sem embaralhamento).
- ARIMA(2,0,0) reestimado a cada passo, com previsão um passo à frente.
- Métrica: raiz do erro quadrático médio (RMSE).

## Resultados

| Modelo | RMSE |
|---|---|
| Ingênua (último valor) | 3,97 |
| ARIMA(2,0,0) | 4,62 |

Nesta amostra, o ARIMA **não superou** a previsão ingênua. Isso é comum em séries de inflação com muita persistência e mudanças de regime.

## Limitações

- Um único horizonte (1 trimestre) e um único país.
- Não foram testadas outras especificações (ordem do ARIMA, variáveis explicativas, VAR).

## Estrutura

- `analise.py`: script completo.
- `saidas/comparacao_previsao.csv`: RMSE dos dois modelos.

## Como reproduzir

```bash
pip install -r requirements.txt
python analise.py
```
