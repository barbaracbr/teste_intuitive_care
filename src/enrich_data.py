"""
enrich_data.py

Responsável por:
- Enriquecer os dados contábeis com cadastro de operadoras ativas
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "output" / "consolidado_contabil_validado.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "output" / "consolidado_contabil_enriquecido.csv"

CADASTRO_URL = (
    "https://dadosabertos.ans.gov.br/FTP/PDA/"
    "operadoras_de_plano_de_saude_ativas/"
    "Relatorio_cadop.csv"
)


def enrich_data():
    df = pd.read_csv(INPUT_FILE)

    cadastro = pd.read_csv(
        CADASTRO_URL,
        sep=";",
        encoding="latin1"
    )

    # normaliza nomes das colunas
    cadastro.columns = [c.strip().lower() for c in cadastro.columns]

    # identifica dinamicamente a coluna de registro da ANS
    col_ans = next(
        (c for c in cadastro.columns if "ans" in c and ("registro" in c or "cod" in c)),
        None
    )

    if not col_ans:
        raise ValueError("Coluna de registro da ANS não identificada no cadastro")

    # renomeia para bater com o consolidado
    cadastro = cadastro.rename(columns={col_ans: "operadora_id"})

    # garante colunas opcionais
    colunas = ["operadora_id"]

    if "modalidade" in cadastro.columns:
        colunas.append("modalidade")

    if "uf" in cadastro.columns:
        colunas.append("uf")

    cadastro = cadastro[colunas]

    # conversões seguras
    cadastro["operadora_id"] = pd.to_numeric(cadastro["operadora_id"], errors="coerce")
    df["operadora_id"] = pd.to_numeric(df["operadora_id"], errors="coerce")

    # merge tolerante
    df_enriched = df.merge(
        cadastro,
        on="operadora_id",
        how="left"
    )

    df_enriched.to_csv(OUTPUT_FILE, index=False)

    print(f"Arquivo enriquecido gerado em: {OUTPUT_FILE}")
    if "uf" in df_enriched.columns:
        print(f"Registros com UF preenchida: {df_enriched['uf'].notna().sum()}")


if __name__ == "__main__":
    enrich_data()
