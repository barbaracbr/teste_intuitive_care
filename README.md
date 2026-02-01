# Teste Técnico – Intuitive Care

Este projeto foi desenvolvido como parte do **teste técnico para a vaga de estágio** na Intuitive Care, com foco em integração com APIs públicas, tratamento de dados reais, validação, enriquecimento e análise.

O objetivo principal do projeto é demonstrar **capacidade de resolução de problemas práticos**, organização de código, tomada de decisões técnicas (trade-offs) e documentação clara.

---

## Setup do Ambiente

* **Python**: versão 3.x
* **Sistema operacional**: Windows (Git Bash)
* **Ambiente virtual**: venv
* **Gerenciamento de dependências**: requirements.txt

### Ambiente virtual

Foi criado um ambiente virtual utilizando `venv` para isolar as dependências do projeto.

```bash
python -m venv venv
source venv/Scripts/activate
```

### Dependências

As dependências do projeto são gerenciadas via `requirements.txt`.

```bash
pip install -r requirements.txt
```

---

## Estrutura do Projeto

```text
teste_intuitive_care/
│
├── data/
│   ├── raw/        # Dados brutos baixados da API
│   ├── processed/  # Dados tratados e normalizados
│   └── output/     # Arquivos finais gerados
│
├── src/
│   ├── download_data.py   # Acesso à API da ANS e download dos dados
│   ├── extract_files.py   # Extração dos arquivos ZIP
│   ├── process_files.py   # Normalização e consolidação dos dados
│   ├── validate_data.py   # Validação e limpeza dos dados
│   ├── enrich_data.py     # Enriquecimento com dados cadastrais
│   └── aggregate_data.py  # Agregações e cálculos estatísticos
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Decisões Técnicas

* Utilização de **Python** devido ao ecossistema robusto para manipulação de dados.
* Separação do código em múltiplos scripts para garantir clareza e responsabilidade única.
* Verificação da existência de diretórios antes da criação, garantindo compatibilidade com ambientes Windows.

### Identificação dos períodos disponíveis

Durante a exploração da API/FTP da ANS, foi identificado que os dados trimestrais não são organizados em subdiretórios, mas disponibilizados diretamente como arquivos ZIP no formato:

{ano}_{trimestre}_trimestre.zip

Dessa forma, a lógica de identificação dos períodos foi adaptada para extrair o ano e o trimestre a partir do nome dos arquivos, selecionando automaticamente o ano mais recente que possuía dados disponíveis.

- Implementação do download automático dos arquivos ZIP referentes aos últimos três trimestres disponíveis, com resolução dinâmica de caminhos para compatibilidade entre sistemas operacionais.

- Extração automática dos arquivos ZIP baixados, separando dados brutos (`data/raw`) dos dados processados (`data/processed`).

### Processamento dos dados contábeis

Os arquivos CSV extraídos das demonstrações contábeis da ANS foram processados e consolidados em um único arquivo.  
Nessa etapa, foram utilizados os campos `REG_ANS`, `DESCRICAO` e `VL_SALDO_FINAL`, que representam, respectivamente, a operadora, a descrição da conta contábil e o valor final do período.

O processamento resultou no arquivo `consolidado_contabil.csv`, contendo dados normalizados de múltiplos trimestres, com a inclusão das informações de ano e trimestre extraídas do nome dos arquivos.

### Escopo dos dados processados

Durante a análise dos arquivos disponibilizados pela ANS para o período selecionado (2010), foi identificado que os dados históricos não apresentam uma separação explícita de “Despesas com Eventos/Sinistros”. Os arquivos disponíveis correspondem a demonstrações contábeis consolidadas, contendo informações de contas e saldos finais.

Dessa forma, optou-se por processar os dados contábeis conforme fornecidos pela fonte oficial, documentando essa decisão técnica e preservando a integridade das informações originais.

### Estrutura do arquivo consolidado

O arquivo final gerado (`consolidado_contabil_validado.csv`) contém as seguintes colunas:

- `operadora_id` (REG_ANS): identificador oficial da operadora na ANS  
- `descricao_conta`: descrição da conta contábil  
- `valor`: valor monetário do saldo final  
- `ano`: ano de referência  
- `trimestre`: trimestre de referência  

Os arquivos originais não disponibilizam CNPJ ou Razão Social das operadoras. O campo `REG_ANS` foi utilizado como identificador principal, mantendo a possibilidade de enriquecimento futuro com dados cadastrais externos.

### Tratamento de inconsistências

Lidar com dados públicos reais envolve a presença de inconsistências, como valores zerados, descrições duplicadas de contas e variações de formatação.  
Para o escopo deste teste, optou-se por:

- Converter e validar valores monetários no formato brasileiro  
- Remover apenas registros sem valor válido  
- Preservar registros duplicados ou valores zerados conforme disponibilizados pela fonte oficial  

Essa abordagem prioriza a fidelidade aos dados originais e evita inferências não documentadas.

O enriquecimento foi realizado utilizando o cadastro atual de operadoras ativas, o que resultou em ausência de correspondência para dados históricos.