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

---

## Decisões Técnicas

Identificação dos períodos disponíveis

Durante a exploração da API/FTP da ANS, foi identificado que os dados trimestrais não são organizados em subdiretórios, mas disponibilizados diretamente como arquivos ZIP no formato:

{ano}_{trimestre}_trimestre.zip

Dessa forma, a lógica de identificação dos períodos foi adaptada para extrair o ano e o trimestre a partir do nome dos arquivos, selecionando automaticamente o ano mais recente que possuía dados disponíveis.

Foram implementadas as seguintes etapas:

Download automático dos arquivos ZIP referentes aos últimos três trimestres disponíveis

Resolução dinâmica de caminhos para compatibilidade entre sistemas operacionais

Extração automática dos arquivos ZIP, separando dados brutos (data/raw) dos dados processados (data/processed)

### Processamento dos dados contábeis

Os arquivos CSV extraídos das demonstrações contábeis da ANS foram processados e consolidados em um único arquivo.

Foram utilizados os campos REG_ANS, DESCRICAO e VL_SALDO_FINAL, que representam, respectivamente, a operadora, a descrição da conta contábil e o valor final do período.

O processamento resultou no arquivo consolidado_contabil.csv, contendo dados normalizados de múltiplos trimestres, com a inclusão das informações de ano e trimestre extraídas do nome dos arquivos.

### Escopo dos dados processados

Durante a análise dos arquivos disponibilizados pela ANS para o período selecionado (2010), foi identificado que os dados históricos não apresentam uma separação explícita de Despesas com Eventos/Sinistros. Os arquivos disponíveis correspondem a demonstrações contábeis consolidadas, contendo informações de contas e saldos finais.

Dessa forma, optou-se por processar os dados contábeis conforme fornecidos pela fonte oficial, documentando essa decisão técnica e preservando a integridade das informações originais.

### Validação e estrutura do arquivo consolidado

Após a consolidação, os dados passaram por uma etapa de validação e limpeza, resultando no arquivo consolidado_contabil_validado.csv, com a seguinte estrutura:

operadora_id (REG_ANS): identificador oficial da operadora na ANS

descricao_conta: descrição da conta contábil

valor: valor monetário do saldo final

ano: ano de referência

trimestre: trimestre de referência

Os arquivos originais não disponibilizam CNPJ ou Razão Social das operadoras. O campo REG_ANS foi utilizado como identificador principal, mantendo a possibilidade de enriquecimento futuro com dados cadastrais externos.

### Tratamento de inconsistências

Dados públicos reais apresentam inconsistências, como valores zerados, descrições duplicadas de contas e variações de formatação.

Para o escopo deste teste, optou-se por:

Conversão e validação de valores monetários no formato brasileiro

Remoção apenas de registros sem valor válido

Preservação de registros duplicados ou valores zerados conforme disponibilizados pela fonte oficial

Essa abordagem prioriza a fidelidade aos dados originais e evita inferências não documentadas.

### Enriquecimento de dados e tratamento de falhas

O enriquecimento foi realizado utilizando o cadastro atual de operadoras de planos de saúde ativas disponibilizado pela ANS.

O cruzamento foi feito utilizando o identificador REG_ANS, por se tratar do registro oficial da operadora na ANS. Devido à defasagem temporal entre os dados contábeis históricos (2010) e o cadastro atual de operadoras ativas, não foram encontradas correspondências válidas para os registros analisados.

Esse comportamento é esperado e foi mantido para demonstrar o tratamento de falhas de correspondência sem comprometer a integridade do pipeline.

### Agregação dos dados

Após o enriquecimento, foi realizada a agregação dos dados, com cálculo de:

Valor total

Média

Desvio padrão

A agregação foi realizada por operadora e UF. Para permitir a agregação mesmo na ausência de UF, valores ausentes foram tratados como DESCONHECIDA.

O resultado foi ordenado pelo valor total em ordem decrescente e salvo no arquivo:
despesas_agregadas.csv

### Considerações Finais

Este projeto buscou refletir um cenário real de ingestão, tratamento e análise de dados públicos, lidando com inconsistências, variações de estrutura e limitações inerentes às fontes oficiais.

As decisões técnicas foram tomadas de forma consciente e documentadas ao longo do projeto, priorizando clareza, reprodutibilidade e integridade dos dados.


