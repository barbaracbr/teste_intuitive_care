"""
download_data.py

Responsável por:
- Acessar a API pública da ANS
- Identificar os últimos trimestres disponíveis
- Baixar arquivos ZIP de demonstrações contábeis
"""

import os
import requests


BASE_URL = "https://dadosabertos.ans.gov.br/FTP/PDA/"


def create_raw_data_dir():
    
    if not os.path.exists("data/raw"):
        os.makedirs("data/raw")


def test_connection():
    
    response = requests.get(BASE_URL, timeout=30)
    print("Status code:", response.status_code)


if __name__ == "__main__":
    create_raw_data_dir()
    test_connection()
