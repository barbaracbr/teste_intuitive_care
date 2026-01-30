"""
download_data.py

Responsável por:
- Acessar a API pública da ANS
- Identificar os últimos trimestres disponíveis
- Baixar arquivos ZIP de demonstrações contábeis
"""

import os
import re
import requests
from bs4 import BeautifulSoup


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


