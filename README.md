<div align="center">

# Magalu Sales Intelligence Dashboard

**Projeto 1 de 3 | Curso de Data & IA com Python - IBM**

Dashboard analítico em Python para transformar dados fictícios de vendas do varejo brasileiro em inteligência comercial, indicadores executivos e previsão simples de faturamento.

</div>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img alt="Pandas" src="https://img.shields.io/badge/Pandas-An%C3%A1lise-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img alt="Plotly" src="https://img.shields.io/badge/Plotly-Visualiza%C3%A7%C3%A3o-3F4F75?style=for-the-badge&logo=plotly&logoColor=white">
  <img alt="Scikit-learn" src="https://img.shields.io/badge/Scikit--learn-Previs%C3%A3o-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white">
</p>

## Screenshots

**Visão Geral** — KPIs executivos, faturamento mensal e participação dos canais
![Visão Geral](magalu-sales-dashboard/assets/01_visao_geral.png)

**Produtos e Categorias** — Top 10 por receita, lucro e quantidade; margem por categoria
![Produtos e Categorias](magalu-sales-dashboard/assets/02_produtos_categorias.png)

**Clientes e Regiões** — Ranking de estados e cidades por faturamento
![Clientes e Regiões](magalu-sales-dashboard/assets/03_clientes_regioes.png)

**Operação e Pedidos** — Status dos pedidos e formas de pagamento
![Operação e Pedidos](magalu-sales-dashboard/assets/04_operacao_pedidos.png)

**Previsão de Vendas (IA)** — Histórico e projeção com regressão linear
![Previsão de Vendas](magalu-sales-dashboard/assets/05_previsao_vendas.png)

---

## Visão Geral

O **Magalu Sales Intelligence Dashboard** simula uma solução profissional de Business Intelligence construída exclusivamente com Python. O projeto foi inspirado em desafios reais de uma grande varejista brasileira, com foco em transformar uma base de vendas em respostas claras para diretoria, operação, produto e estratégia comercial.

A aplicação entrega análise exploratória, indicadores financeiros, rankings de produtos, leitura regional, visão operacional de pedidos e uma camada simples de previsão de vendas com `scikit-learn`.

## O Que Este Projeto Mostra

- Construção de um dashboard executivo com Streamlit.
- Tratamento e enriquecimento de dados com Pandas e NumPy.
- Visualizações interativas com Plotly.
- Análise exploratória documentada em notebook.
- Geração de base fictícia realista para varejo brasileiro.
- Previsão de faturamento dos próximos 3 meses com regressão linear.
- Organização de projeto pronta para portfólio e apresentação acadêmica.

## Estrutura do Repositório

```text
projeto-magalu-fashboard/
|
|-- README.md
|-- magalu-sales-dashboard/
    |-- app.py
    |-- requirements.txt
    |-- README.md
    |-- assets/
    |   |-- .gitkeep
    |-- data/
    |   |-- vendas_magalu_ficticias.csv
    |-- notebooks/
        |-- analise_exploratoria.ipynb
```

## Tecnologias Utilizadas

| Camada | Ferramentas |
|---|---|
| Linguagem | Python |
| Dashboard | Streamlit |
| Manipulação de dados | Pandas, NumPy |
| Visualização | Plotly, Matplotlib |
| Previsão | Scikit-learn |
| Exploração | Jupyter Notebook |
| Versionamento | Git e GitHub |

## Como Executar

Clone o repositório e acesse a pasta do dashboard:

```bash
git clone https://github.com/Vitt2909/projeto-magalu-fashboard.git
cd projeto-magalu-fashboard/magalu-sales-dashboard
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Windows:

```bash
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o dashboard:

```bash
streamlit run app.py
```

Depois de iniciar, acesse a URL exibida pelo Streamlit no terminal.

## Páginas do Dashboard

### Visão Geral

Mostra faturamento total, lucro, pedidos, ticket médio, margem média, clientes únicos, produto mais vendido, categoria mais lucrativa, canal com maior receita, taxa de cancelamento e avaliação média. Também inclui gráficos de faturamento mensal, receita por categoria e participação dos canais.

### Produtos e Categorias

Apresenta os Top 10 produtos por receita, lucro e quantidade vendida, além da margem por categoria e uma tabela de produtos com baixo desempenho.

### Clientes e Regiões

Analisa os estados e cidades com maior faturamento, ticket médio por estado, avaliação média por estado, total de clientes únicos e cliente com maior gasto.

### Operação e Pedidos

Avalia status dos pedidos, taxa de cancelamento por canal e categoria, participação por forma de pagamento, frete médio e avaliação média por categoria.

### Previsão de Vendas

Agrega o faturamento mensal e aplica `LinearRegression` para estimar os próximos 3 meses. A previsão é uma visão exploratória de tendência, não um modelo estatístico definitivo para tomada de decisão isolada.

## Base de Dados

A base `vendas_magalu_ficticias.csv` contém 3.600 pedidos fictícios, com dados coerentes para um cenário de varejo brasileiro:

- clientes, cidades e estados;
- canais de venda como App, Site, Loja Física, Marketplace e WhatsApp;
- categorias como Celulares, Informática, Eletrodomésticos, Móveis, Games e outras;
- preço, custo, desconto, frete, forma de pagamento, status e avaliação.

No carregamento do dashboard, o Python cria automaticamente as colunas de análise:

- `receita_bruta`
- `receita_liquida`
- `custo_total`
- `lucro`
- `margem_lucro`
- `mes`
- `ano`

## Perguntas de Negócio Respondidas

1. Quanto a loja faturou no período selecionado?
2. Qual foi o lucro estimado e a margem média?
3. Qual foi o ticket médio por pedido?
4. Qual categoria mais vendeu e qual deu mais lucro?
5. Qual produto foi mais vendido e qual gerou mais receita?
6. Qual canal teve melhor desempenho?
7. Qual estado e cidade compraram mais?
8. Qual forma de pagamento foi mais usada?
9. Qual foi a taxa de cancelamento geral e por canal?
10. Quais categorias têm pior avaliação dos clientes?
11. O faturamento está crescendo ou caindo ao longo dos meses?
12. Qual é a previsão de faturamento para os próximos 3 meses?

## Qualidade Técnica

- Projeto feito exclusivamente em Python.
- Funções separadas para carregamento, filtros, KPIs, gráficos e páginas.
- `st.cache_data` usado para otimizar o carregamento.
- Tratamento de filtros sem resultado.
- Download dos dados filtrados em CSV.
- Paleta visual inspirada no Magalu.
- Notebook de análise exploratória com inspeção, tratamento, gráficos e conclusões.

## Contexto Acadêmico

Este é o **primeiro de três projetos** desenvolvidos para o curso de **Data & IA com Python da IBM**. O objetivo é demonstrar domínio prático de análise de dados, visualização, storytelling analítico e construção de aplicações interativas com Python.

## Autor

Desenvolvido por **Vitt2909** como projeto acadêmico e peça de portfólio em dados, inteligência artificial e visualização analítica com Python.
