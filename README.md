#   [![Status](https://img.shields.io/badge/status-em%20constru%C3%A7%C3%A3o-yellow)](#)Projeto-avaliativo-m1-saude-cardiovascular 

# Análise de Dados — Saúde Cardiovascular (BRFSS 2015)

Projeto de preparação e tratamento de dados voltado para a construção de uma **pipeline orientada a objetos** em Python, a partir de mais de 250 mil registros do *Behavioral Risk Factor Surveillance System* (BRFSS 2015).

> **Escopo deste módulo:** Entrega dos dados limpos e divididos em conjuntos de **treino e teste**, acompanhados de logs de execução e justificativa técnica das decisões. 

## Variável Alvo

- **`HeartDiseaseorAttack`** (binária):
  - `0`: ausência de relato de doença cardíaca
  - `1`: relato de doença coronariana ou infarto
- A variável é **identificada e preservada** nos arquivos finais. Ela não representa parada cardíaca nem prevê eventos futuros.

## Fonte dos Dados

- **Origem:** [CDC — BRFSS 2015 Annual Survey Data](https://www.cdc.gov/brfss/annual_data/annual_2015.html)
- **Referência do desafio:** CSV original e documento 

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

A arquitetura irá seguir **Programação Orientada a Objetos (OOP)**, com princípios de **Clean Code** e **Design Patterns** aplicados à organização do fluxo.

## Ambiente e execução

 uv venv --python 3.13
 uv pip install -r requirements.txt
 uv run python main.py  

 ### Task 

 * Card [SDC-2](https://trello.com/c/spltKPQf/2-sdc-2-definir-estrutura-de-pastas-do-projeto)