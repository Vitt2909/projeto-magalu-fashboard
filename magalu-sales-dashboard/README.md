# Magalu Sales Intelligence Dashboard

**Projeto 1 de 3 | Curso de Data & IA com Python - IBM**

Dashboard analítico em Python que simula uma solução comercial profissional para uma grande varejista brasileira inspirada no Magazine Luiza. O projeto transforma uma base fictícia de vendas em indicadores executivos, rankings, análises operacionais e previsão simples de faturamento.

## Tecnologias Utilizadas

| Finalidade | Bibliotecas |
|---|---|
| Dashboard | Streamlit |
| Análise de dados | Pandas, NumPy |
| Visualização | Plotly, Matplotlib |
| Previsão | Scikit-learn |
| Notebook | Jupyter, nbformat |

## Estrutura de Pastas

```text
magalu-sales-dashboard/
|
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

## Base de Dados

A base `data/vendas_magalu_ficticias.csv` foi gerada via Python com 3.600 pedidos fictícios, cobrindo vendas entre 2024 e 2025. Ela inclui sazonalidade, estados brasileiros, canais de venda, categorias, produtos, custos, descontos, frete, forma de pagamento, status do pedido e avaliação do cliente.

As colunas calculadas são criadas automaticamente no carregamento do dashboard:

- `receita_bruta`
- `receita_liquida`
- `custo_total`
- `lucro`
- `margem_lucro`
- `mes`
- `ano`
- `ticket_medio` calculado dinamicamente nos indicadores filtrados

## Instalação

Acesse esta pasta:

```bash
cd magalu-sales-dashboard
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows:

```bash
.venv\Scripts\activate
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como Rodar

Execute:

```bash
streamlit run app.py
```

O Streamlit abrirá o dashboard no navegador. Caso não abra automaticamente, use a URL exibida no terminal.

## Páginas do Dashboard

### Visão Geral

Mostra KPIs executivos, como faturamento total, lucro, pedidos, ticket médio, margem, clientes únicos, produto mais vendido, categoria mais lucrativa, canal com maior receita, taxa de cancelamento e avaliação média. Também apresenta gráficos de faturamento mensal, receita por categoria e participação dos canais de venda.

### Produtos e Categorias

Analisa os Top 10 produtos por receita, lucro e quantidade vendida. Também compara margem de lucro por categoria e lista produtos com menor desempenho.

### Clientes e Regiões

Exibe ranking de estados e cidades por faturamento, ticket médio por estado, avaliação média por estado, total de clientes únicos e cliente com maior gasto.

### Operação e Pedidos

Avalia status dos pedidos, taxa de cancelamento por canal e categoria, participação por forma de pagamento, frete médio e avaliação média por categoria.

### Previsão de Vendas

Agrega o faturamento mensal e aplica `LinearRegression` do scikit-learn para projetar os próximos 3 meses de receita. A página mostra histórico, previsão, tendência e variação percentual esperada.

## Tabela e Download

Todas as páginas exibem uma tabela filtrável com os dados do período e filtros selecionados, contendo:

- ID do pedido
- Data
- Cliente
- Cidade
- Estado
- Canal
- Categoria
- Produto
- Receita líquida
- Lucro
- Status
- Avaliação

Também há um botão para baixar os dados filtrados em CSV.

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

## Observações Analíticas

Os indicadores financeiros do dashboard consideram pedidos com status `Entregue` e `Em Transporte`, enquanto cancelamentos e devoluções permanecem disponíveis para análise operacional. A previsão de vendas usa uma regressão linear simples e deve ser interpretada como tendência exploratória, não como modelo estatístico definitivo.

## Autor e Contexto Acadêmico

Autor: **Vitt2909**

Contexto: primeiro de três projetos do curso de **Data & IA com Python da IBM**, com foco em análise de dados, visualização, storytelling analítico e construção de dashboards em Python.
