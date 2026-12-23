# Previsão de inflação: ARIMA vs. previsão ingênua

Comparação de um modelo ARIMA com a previsão ingênua (o valor observado no trimestre anterior) para a inflação trimestral dos EUA.

## Pergunta

Um modelo ARIMA prevê melhor a inflação trimestral do que a regra mais simples possível?

## Dados

`macrodata` (statsmodels): dados trimestrais dos EUA, 1959–2009. Incluído no pacote; não requer download.

## Metodologia

- Teste nos últimos 20 trimestres (divisão temporal, sem embaralhamento).
- ARIMA(2,0,0) reestimado a cada passo, com previsão um passo à frente.
- Ingênua de um passo: a previsão para cada trimestre é o valor observado no trimestre anterior. Usa o mesmo horizonte do ARIMA e é a comparação principal.
- Ingênua de 20 passos: repete o último valor do treino para os 20 trimestres. Está no quadro só como referência, porque tem horizonte diferente do ARIMA.
- Métrica: raiz do erro quadrático médio (RMSE).

## Resultados

| Modelo | RMSE |
|---|---|
| ARIMA(2,0,0) (1 passo) | 4,62 |
| Ingênua (1 passo) | 5,15 |
| Ingênua (20 passos), referência | 3,97 |

Com o mesmo horizonte de um passo, o ARIMA **supera** a previsão ingênua nesta amostra (4,62 contra 5,15). A ingênua de 20 passos tem RMSE menor, mas não é comparável ao ARIMA, porque prevê um horizonte mais longo.

## Limitações

- Um único horizonte (1 trimestre) e um único país.
- Não foram testadas outras especificações (ordem do ARIMA, variáveis explicativas, VAR).

## Estrutura

- `analise.py`: script completo.
- `saidas/comparacao_previsao.csv`: RMSE dos três casos.

## Como reproduzir

```bash
pip install -r requirements.txt
python analise.py
```
