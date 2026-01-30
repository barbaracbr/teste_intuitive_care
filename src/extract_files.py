"""
extract_files.py

Responsável por:
- Identificar arquivos ZIP baixados em data/raw
- Extrair automaticamente os conteúdos
- Salvar os arquivos extraídos em data/processed
"""

from pathlib import Path
import zipfile


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def extract_all_zips():
    """
    Extrai todos os arquivos ZIP presentes em data/raw.
    """
    if not RAW_DIR.exists():
        print("Diretório data/raw não encontrado.")
        return

    if not PROCESSED_DIR.exists():
        PROCESSED_DIR.mkdir(parents=True)

    zip_files = list(RAW_DIR.glob("*.zip"))

    if not zip_files:
        print("Nenhum arquivo ZIP encontrado para extração.")
        return

    for zip_path in zip_files:
        print(f"Extraindo: {zip_path.name}")

        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(PROCESSED_DIR)

    print("Extração concluída com sucesso.")



if __name__ == "__main__":
    extract_all_zips()
