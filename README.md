# Consulta de CEP com BrasilAPI

Projeto prático de análise de dados e consumo de API pública usando Python, Streamlit, SQLite e BrasilAPI.

## Objetivo

Este projeto permite consultar CEPs usando a BrasilAPI, salvar o histórico das consultas em banco SQLite e visualizar os dados em um dashboard interativo.

O fluxo do projeto é:

Usuário digita CEP → BrasilAPI → Python → SQLite → Streamlit → Dashboard

## Tecnologias utilizadas

- Python
- Requests
- Pandas
- SQLite
- Streamlit
- Plotly
- OpenPyXL
- BrasilAPI

## Funcionalidades

- Consulta de CEP em API pública
- Validação e limpeza do CEP digitado
- Tratamento de erros para CEP inválido ou não encontrado
- Armazenamento do histórico em SQLite
- Dashboard com histórico de consultas
- Cards com total de CEPs, cidades e estados
- Gráfico de consultas por estado
- Tabela de consultas por cidade
- Exportação para CSV
- Exportação para Excel
- Execução local no Windows com arquivo .bat

## Estrutura do projeto

```text
consulta_cep_brasilapi/
│
├── app.py
├── banco.py
├── coletor.py
├── requirements.txt
├── README.md
├── iniciar_app.bat
│
├── dados/
│   └── ceps.db
│
├── exports/
│   └── historico_ceps.xlsx
│
└── logs/
```

## Como rodar

1. Criar ambiente virtual
   python -m venv .venv
2. Ativar ambiente virtual
   .venv\Scripts\activate
3. Instalar dependências
   pip install -r requirements.txt
4. Rodar a aplicação
   python -m streamlit run app.py
5. Execução no Windows

Para abrir a aplicação com duplo clique:

iniciar_app.bat

## Aprendizados

Neste projeto foram praticados:

Entrada de dados pelo usuário
Consumo de API pública
Tratamento de JSON
Validação de dados
Tratamento de erros
Armazenamento em banco SQLite
Criação de dashboard com Streamlit
Visualização com Plotly
Exportação CSV e Excel
Organização modular de projeto Python
Possíveis melhorias futuras
Adicionar consulta de CNPJ
Criar busca por histórico
Adicionar filtros por estado e cidade
Criar mapa dos CEPs consultados
Publicar a aplicação na nuvem
Integrar com Power BI

Autor

Projeto desenvolvido como exercício prático de aprendizagem em análise de dados.
