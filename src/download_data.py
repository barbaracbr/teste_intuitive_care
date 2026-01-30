"""
download_data.py

Responsável por:
- Acessar a API pública da ANS
- Identificar os últimos trimestres disponíveis
- Baixar arquivos ZIP de demonstrações contábeis
"""
from pathlib import Path
import os
import re
import requests
from bs4 import BeautifulSoup

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_RAW_DIR = PROJECT_ROOT / "data" / "raw"



BASE_URL = "https://dadosabertos.ans.gov.br/FTP/PDA/demonstracoes_contabeis/"


def create_raw_data_dir():
    
    if not os.path.exists("data/raw"):
        os.makedirs("data/raw")


def get_available_years():
    
    response = requests.get(BASE_URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    years = []

    for link in soup.find_all("a"):
        href = link.get("href", "")

        clean_href = href.strip().replace("/", "")

        if clean_href.isdigit() and len(clean_href) == 4:
            years.append(clean_href)

    return sorted(set(years))

def get_available_quarters(year):
    """
    Retorna os trimestres disponíveis para um determinado ano
    com base nos arquivos ZIP publicados.
    """
    year_url = f"{BASE_URL}{year}/"
    response = requests.get(year_url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    quarters = []

    for link in soup.find_all("a"):
        href = link.get("href", "")

        # Exemplo: 2008_1_trimestre.zip
        if href.endswith(".zip") and href.startswith(f"{year}_"):
            parts = href.replace(".zip", "").split("_")
            if len(parts) >= 3:
                quarter = parts[1]  # 1, 2, 3 ou 4
                quarters.append(quarter)

    return sorted(set(quarters))

def download_zip(year, quarter):
    """
    Baixa um arquivo ZIP de um determinado ano e trimestre.
    """
    filename = f"{year}_{quarter}_trimestre.zip"
    output_path = DATA_RAW_DIR / filename

    # garante que o diretório existe
    DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Baixando: {filename}")

    response = requests.get(f"{BASE_URL}{year}/{filename}", stream=True, timeout=60)
    response.raise_for_status()

    with open(output_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)

    print(f"Salvo em: {output_path}")



if __name__ == "__main__":
    create_raw_data_dir()

    years = get_available_years()
    print("Anos disponíveis:", years)

    selected_year = None
    selected_quarters = []

    for year in reversed(years):
        quarters = get_available_quarters(year)
        if quarters:
            selected_year = year
            selected_quarters = quarters
            break

    print(f"Ano selecionado para análise: {selected_year}")
    print(f"Trimestres disponíveis em {selected_year}: {selected_quarters}")

    # seleciona os últimos 3 trimestres
    last_three_quarters = selected_quarters[-3:]
    print(f"Últimos 3 trimestres selecionados: {last_three_quarters}")

    for quarter in last_three_quarters:
        download_zip(selected_year, quarter)


