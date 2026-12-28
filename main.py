from pipeline_limpeza.leitor import LeitorDados


def main():
    leitor = LeitorDados("dados/brutos/Dataset_indicadores_cardiovasculares.csv")
    leitor.ler()
    informacoes = leitor.obter_info_basica()

    print(f"Quantidade de linhas e colunas: {informacoes['shape']}")
    print(f"Nomes das colunas: {informacoes['colunas']}")
    print("Tipos de dados:")
    print(informacoes["dtypes"])
    print("Amostra dos registros:")
    print(informacoes["amostra"])


if __name__ == "__main__":
    main()

