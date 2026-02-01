"""
aggregate_data.py

Responsável por:
- Agregar dados contábeis por operadora e UF
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "output" / "consolidado_contabil_enriquecido.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "output" / "agregado_operadora_uf.csv"


def aggregate_data():
    df = pd.read_csv(INPUT_FILE)

    
    df["uf"] = df["uf"].fillna("DESCONHECIDA")

    agg = (
        df.groupby(["operadora_id", "uf"])
        .agg(
            total_valor=("valor", "sum"),
            media_valor=("valor", "mean"),
            desvio_padrao=("valor", "std"),
        )
        .reset_index()
    )

    
    agg = agg.sort_values(by="total_valor", ascending=False)

    agg.to_csv(OUTPUT_FILE, index=False)

    print(f"Arquivo agregado gerado em: {OUTPUT_FILE}")


if __name__ == "__main__":
    aggregate_data()
