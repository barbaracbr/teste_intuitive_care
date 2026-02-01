"""
validate_data.py

Responsável por:
- Validar e limpar os dados consolidados
- Converter valores monetários para formato numérico
- Remover registros inválidos
- Gerar arquivo final validado
"""

from pathlib import Path
import pandas as pd
import re


PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "output" / "consolidado_contabil.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "output"
OUTPUT_FILE = OUTPUT_DIR / "consolidado_contabil_validado.csv"



def convert_brazilian_number(value):
    """
    Converte números no formato brasileiro para float,
    lidando com caracteres invisíveis e ruídos.
    """
    if pd.isna(value):
        return None

    if not isinstance(value, str):
        value = str(value)

    # remove tudo que não for número, vírgula ou sinal negativo
    value = re.sub(r"[^\d,-]", "", value)

    # converte vírgula decimal para ponto
    value = value.replace(",", ".")

    try:
        return float(value)
    except ValueError:
        return None


def validate_data():
    if not INPUT_FILE.exists():
        print("Arquivo consolidado não encontrado.")
        return

    df = pd.read_csv(INPUT_FILE)

    # Converte valor monetário
    df["valor"] = df["valor"].apply(convert_brazilian_number)

    # Validações
    df = df.dropna(subset=["valor"])
    df = df[df["valor"] >= 0]

    df["operadora_id"] = pd.to_numeric(df["operadora_id"], errors="coerce")
    df = df.dropna(subset=["operadora_id"])

    df["ano"] = pd.to_numeric(df["ano"], errors="coerce")
    df["trimestre"] = pd.to_numeric(df["trimestre"], errors="coerce")
    df = df.dropna(subset=["ano", "trimestre"])

    df["descricao_conta"] = df["descricao_conta"].astype(str).str.strip()
    df = df[df["descricao_conta"] != ""]

    df["operadora_id"] = df["operadora_id"].astype(int)
    df["ano"] = df["ano"].astype(int)
    df["trimestre"] = df["trimestre"].astype(int)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Arquivo validado gerado em: {OUTPUT_FILE}")
    print(f"Total de registros válidos: {len(df)}")




if __name__ == "__main__":
    validate_data()
