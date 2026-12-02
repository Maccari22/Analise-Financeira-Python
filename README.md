# ClearBank — Análise Financeira com Python

Projeto didático de análise financeira de transações fictícias com Python 3.10+.

## Execução

1. Abra `desafio-final.ipynb` no Google Colab ou no Jupyter Notebook.
2. No Colab, envie o arquivo `transacoes.csv` quando solicitado na primeira célula.
3. Execute todas as células em sequência. A implementação principal usa o módulo nativo `csv` (sem pandas).
4. Confira o relatório no terminal, `relatorio.json` e `grafico.png`.
5. Opcional: execute `analise_pandas.py` com pandas instalado para comparar métricas.

## Conteúdo

- `transacoes.csv`: 25 registros fictícios, 20 válidos e 5 inválidos, de janeiro a abril de 2026.
- `desafio-final.ipynb`: funções de leitura, validação, agrupamento, exportação e testes.
- `relatorio.json`: resultados detalhados da análise.
- `grafico.png`: visualização de saldo mensal.
- `analise_pandas.py`: alternativa opcional de comparação usando pandas.

## Regras

Descarte de linha com ID, cliente, data, tipo ou valor inválido; também remove IDs duplicados. Movimentações estritamente maiores que R$ 10.000,00 são sinalizadas para análise, sem caracterização automática de fraude.

Os dados são simulados e não contêm informações bancárias reais.
