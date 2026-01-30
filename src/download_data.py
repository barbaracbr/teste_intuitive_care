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
 

if __name__ == "__main__":
    create_raw_data_dir()

    years = get_available_years()
    print("Anos disponíveis na API da ANS:")
    print(years)
  

