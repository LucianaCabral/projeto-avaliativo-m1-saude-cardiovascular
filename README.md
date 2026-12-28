# Análise de Dados — Saúde Cardiovascular (BRFSS 2015)

Pipeline orientada a objetos em Python para preparação e tratamento dos dados do *Behavioral Risk Factor Surveillance System* (BRFSS 2015).

> Escopo: entrega dos dados limpos e divididos em treino e teste, com logs e justificativa das decisões.

## Variável Alvo

- **`HeartDiseaseorAttack`** (binária):
  - `0`: ausência de relato de doença cardíaca
  - `1`: relato de doença coronariana ou infarto
- A variável será preservada nos arquivos finais.

## Fonte dos Dados

- **Origem:** [CDC — BRFSS 2015 Annual Survey Data](https://www.cdc.gov/brfss/annual_data/annual_2015.html)
- **Referência:** CSV original e documento do desafio

Os dados são autorrelatados e não representam diagnósticos clínicos.

## Estrutura do Projeto

```text
projeto-avaliativo-m1-saude-cardiovascular/
├── README.md
├── requirements.txt
├── main.py
├── dados/
│   ├── brutos/
│   └── processados/
├── pipeline_limpeza/
│   ├── __init__.py
│   ├── leitor.py
│   ├── validador.py
│   ├── limpador.py
│   └── divisor.py
├── docs/
│   └── decisoes_tratamento.md
├── logs/
└── saidas/
    └── graficos/
```

## Arquitetura

O fluxo atual usa **Programação Orientada a Objetos**: `main.py` instancia `LeitorDados`, que carrega o CSV em um `DataFrame` e retorna suas informações básicas.

## Ambiente e Execução

Com Python 3.13 e [`uv`](https://docs.astral.sh/uv/) instalados:

```powershell
uv venv --python 3.13
uv pip install -r requirements.txt
uv run python main.py
```