"""
process_files.py

Responsável por:
- Ler arquivos CSV de demonstrações contábeis da ANS
- Normalizar campos relevantes
- Consolidar os dados em um único arquivo
"""

from pathlib import Path
import pandas as pd
import re


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR = PROJECT_ROOT / "data" / "output"


def extract_year_quarter_from_filename(filename):
    """
    Extrai ano e trimestre do nome do arquivo.
    Exemplo: 2T2010.csv
    """
    match = re.search(r"(\d)T(\d{4})", filename)
    if match:
        trimestre = int(match.group(1))
        ano = int(match.group(2))
        return ano, trimestre

    return None, None



def load_and_normalize_csv(file_path):
    """
    Lê um CSV de demonstrações contábeis e normaliza colunas.
    """
    df = pd.read_csv(
        file_path,
        sep=";",
        encoding="latin1",
        engine="python",
        on_bad_lines="skip"
    )

    # Normaliza nomes das colunas
    df.columns = [col.strip().lower() for col in df.columns]

    required_columns = {
        "reg_ans": "operadora_id",
        "descricao": "descricao_conta",
        "vl_saldo_final": "valor"
    }

    if not all(col in df.columns for col in required_columns):
        print(f"Arquivo ignorado (colunas incompatíveis): {file_path.name}")
        return pd.DataFrame()

    df = df[list(required_columns.keys())]
    df = df.rename(columns=required_columns)

    return df


def process_files():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    csv_files = list(PROCESSED_DIR.glob("*.csv"))
    if not csv_files:
        print("Nenhum arquivo CSV encontrado em data/processed.")
        return

    all_data = []

    for csv_file in csv_files:
        print(f"Processando: {csv_file.name}")

        year, quarter = extract_year_quarter_from_filename(csv_file.name)
        df = load_and_normalize_csv(csv_file)

        if df.empty:
            continue

        df["ano"] = year
        df["trimestre"] = quarter

        all_data.append(df)

    if not all_data:
        print("Nenhum dado válido foi processado.")
        return

    consolidated_df = pd.concat(all_data, ignore_index=True)

    output_file = OUTPUT_DIR / "consolidado_contabil.csv"
    consolidated_df.to_csv(output_file, index=False)

    print(f"Arquivo consolidado gerado com sucesso em: {output_file}")


if __name__ == "__main__":
    process_files()
