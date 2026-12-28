import pandas as pd
from pathlib import Path

class LeitorDados:
    """Responsável por carregar a base de dados bruto."""

    def __init__(self, dataset_indicadores_cardiovasculares: str | Path):
        self.dataset_indicadores_cardiovasculares = Path(dataset_indicadores_cardiovasculares)
        self.df: pd.DataFrame | None = None

    def ler(self) -> pd.DataFrame:
        """Lê o arquivo CSV e retorna o DataFrame."""
        if not self.dataset_indicadores_cardiovasculares.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {self.dataset_indicadores_cardiovasculares}")

        self.df = pd.read_csv(self.dataset_indicadores_cardiovasculares)
        return self.df

    def obter_info_basica(self) -> dict:
        """Retorna informações básicas do DataFrame carregado."""
        if self.df is None:
            raise ValueError("Nenhum dado foi carregado. Execute ler() primeiro.")

        return {
            "shape": self.df.shape,
            "colunas": self.df.columns.tolist(),
            "dtypes": self.df.dtypes.to_dict(),
            "amostra": self.df.head()
        }
    
    