from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.linear_model import LinearRegression


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "vendas_magalu_ficticias.csv"

PALETA = {
    "azul": "#0E89FF",
    "azul_escuro": "#003B73",
    "branco": "#FFFFFF",
    "card": "#F4F7FB",
    "texto_secundario": "#6B7280",
    "verde": "#22C55E",
    "vermelho": "#EF4444",
    "amarelo": "#FACC15",
    "sidebar_fundo": "#FAFBFF",
    "borda_sutil": "#E5E7EB",
    "borda_sidebar": "#E9ECF5",
    "info_fundo": "#EFF6FF",
    "texto_primario": "#111827",
    "sombra_azul": "rgba(14, 137, 255, 0.08)",
    "azul_area": "rgba(14, 137, 255, 0.07)",
}

CORES_GRAFICOS = [
    PALETA["azul"],
    PALETA["verde"],
    PALETA["amarelo"],
    PALETA["vermelho"],
    "#38BDF8",
    "#14B8A6",
    "#64748B",
    "#2563EB",
    "#84CC16",
    "#F97316",
]

MESES = {
    1: "Janeiro",
    2: "Fevereiro",
    3: "Março",
    4: "Abril",
    5: "Maio",
    6: "Junho",
    7: "Julho",
    8: "Agosto",
    9: "Setembro",
    10: "Outubro",
    11: "Novembro",
    12: "Dezembro",
}

STATUS_FINANCEIROS = ["Entregue", "Em Transporte"]
TEMPLATE = "plotly_white"


st.set_page_config(
    page_title="Magalu Sales Intelligence Dashboard",
    page_icon="M",
    layout="wide",
    initial_sidebar_state="expanded",
)


def aplicar_css() -> None:
    """Aplica a identidade visual do dashboard."""
    st.markdown(
        f"""
        <style>
            html, body, [class*="css"] {{
                font-family: "DejaVu Sans", Arial, sans-serif;
            }}
            .stApp {{
                background-color: {PALETA["branco"]};
            }}
            .block-container {{
                padding-top: 1.4rem;
                padding-bottom: 2.5rem;
            }}
            section[data-testid="stSidebar"] {{
                background-color: {PALETA["sidebar_fundo"]};
                border-right: 0.5px solid {PALETA["borda_sidebar"]};
            }}
            h1, h2, h3 {{
                color: {PALETA["azul_escuro"]};
                letter-spacing: 0;
            }}
            .subtitle {{
                color: {PALETA["texto_secundario"]};
                font-size: 0.98rem;
                margin-top: -0.6rem;
                margin-bottom: 1.2rem;
            }}
            .kpi-card {{
                background: {PALETA["card"]};
                border: 0.5px solid {PALETA["borda_sutil"]};
                border-top: 3px solid {PALETA["azul"]};
                border-radius: 10px;
                padding: 1.1rem 1.2rem;
                min-height: 118px;
                transition: box-shadow 0.15s ease;
            }}
            .kpi-card:hover {{
                box-shadow: 0 2px 8px {PALETA["sombra_azul"]};
            }}
            .kpi-label {{
                color: {PALETA["texto_secundario"]};
                font-size: 0.72rem;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0;
                margin-bottom: 0.5rem;
            }}
            .kpi-value {{
                color: {PALETA["azul_escuro"]};
                font-size: 1.85rem;
                font-weight: 900;
                line-height: 1.1;
                letter-spacing: 0;
                word-break: break-word;
            }}
            .kpi-note {{
                color: {PALETA["texto_secundario"]};
                font-size: 0.73rem;
                margin-top: 0.4rem;
            }}
            .info-note {{
                color: {PALETA["texto_secundario"]};
                background: {PALETA["info_fundo"]};
                border-left: 4px solid {PALETA["azul"]};
                border-radius: 8px;
                padding: 0.8rem 1rem;
                margin: 0.6rem 0 1rem 0;
            }}
            div[data-testid="stMetric"] {{
                background: {PALETA["card"]};
                border: 1px solid {PALETA["borda_sutil"]};
                border-radius: 8px;
                padding: 0.85rem;
            }}
            div[data-testid="stPlotlyChart"] {{
                border: 0.5px solid {PALETA["borda_sutil"]};
                border-radius: 10px;
                padding: 0.4rem 0.5rem;
                background: {PALETA["branco"]};
            }}
            .download-label {{
                display: flex;
                align-items: center;
                gap: 0.45rem;
                color: {PALETA["azul_escuro"]};
                font-size: 0.86rem;
                font-weight: 700;
                margin: 0.3rem 0 0.45rem 0;
            }}
            .download-label svg {{
                color: {PALETA["azul"]};
            }}
            div.stDownloadButton > button {{
                background: {PALETA["azul"]};
                color: {PALETA["branco"]};
                border: 0.5px solid {PALETA["azul"]};
                border-radius: 10px;
                transition: box-shadow 0.15s ease;
            }}
            div.stDownloadButton > button:hover {{
                box-shadow: 0 2px 8px {PALETA["sombra_azul"]};
                border: 0.5px solid {PALETA["azul"]};
                color: {PALETA["branco"]};
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def configurar_figura(fig: go.Figure, titulo: str | None = None) -> go.Figure:
    """Padroniza layout e tipografia dos gráficos."""
    fig.update_layout(
        template=TEMPLATE,
        title=titulo,
        title_font_color=PALETA["azul_escuro"],
        font=dict(family="Arial, sans-serif", color=PALETA["texto_primario"]),
        plot_bgcolor=PALETA["branco"],
        paper_bgcolor=PALETA["branco"],
        legend_title_text="",
        margin=dict(l=10, r=10, t=60, b=20),
    )
    fig.update_xaxes(showgrid=True, gridcolor="#E5E7EB", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#E5E7EB", zeroline=False)
    return fig


@st.cache_data(show_spinner=False)
def carregar_dados(caminho: str | Path = DATA_PATH) -> pd.DataFrame:
    """Carrega a base e cria as colunas calculadas exigidas pelo projeto."""
    df = pd.read_csv(caminho, encoding="utf-8", parse_dates=["data_pedido"])

    colunas_numericas = [
        "quantidade",
        "preco_unitario",
        "custo_unitario",
        "desconto",
        "frete",
        "avaliacao_cliente",
    ]
    for coluna in colunas_numericas:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

    df["receita_bruta"] = df["quantidade"] * df["preco_unitario"]
    df["receita_liquida"] = df["receita_bruta"] - df["desconto"] + df["frete"]
    df["custo_total"] = df["quantidade"] * df["custo_unitario"]
    df["lucro"] = df["receita_liquida"] - df["custo_total"]
    df["margem_lucro"] = np.where(
        df["receita_liquida"].ne(0),
        df["lucro"] / df["receita_liquida"],
        0,
    )
    df["ano"] = df["data_pedido"].dt.year
    df["mes"] = df["data_pedido"].dt.month
    df["ano_mes"] = df["data_pedido"].dt.to_period("M").dt.to_timestamp()
    df["mes_nome"] = df["mes"].map(MESES)

    return df


def formatar_moeda(valor: float) -> str:
    if pd.isna(valor):
        valor = 0
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_percentual(valor: float) -> str:
    if pd.isna(valor):
        valor = 0
    return f"{valor:.1f}%".replace(".", ",")


def divisao_segura(numerador: float, denominador: float) -> float:
    return float(numerador / denominador) if denominador else 0.0


def dados_financeiros(df: pd.DataFrame) -> pd.DataFrame:
    """Mantém pedidos que ainda representam faturamento efetivo ou em curso."""
    return df[df["status_pedido"].isin(STATUS_FINANCEIROS)].copy()


def aplicar_filtros(df: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.markdown("### Filtros")
    chaves_filtros = [
        "filtro_intervalo",
        "filtro_anos",
        "filtro_meses",
        "filtro_categorias",
        "filtro_canais",
        "filtro_estados",
    ]
    if st.sidebar.button("Limpar filtros", width="stretch"):
        for chave in chaves_filtros:
            st.session_state.pop(chave, None)
        st.rerun()

    with st.sidebar.expander("Período", expanded=True):
        data_min = df["data_pedido"].min().date()
        data_max = df["data_pedido"].max().date()
        intervalo = st.date_input(
            "Intervalo",
            value=(data_min, data_max),
            min_value=data_min,
            max_value=data_max,
            format="DD/MM/YYYY",
            key="filtro_intervalo",
        )
        anos_opcoes = [str(ano) for ano in sorted(df["ano"].unique())]
        anos_selecionados = st.multiselect(
            "Ano",
            options=anos_opcoes,
            default=anos_opcoes,
            key="filtro_anos",
        )
        meses_nomes = st.multiselect(
            "Mês",
            options=list(MESES.values()),
            default=list(MESES.values()),
            key="filtro_meses",
        )

    with st.sidebar.expander("Produto e Canal", expanded=False):
        categorias = st.multiselect(
            "Categoria",
            options=sorted(df["categoria"].unique()),
            default=sorted(df["categoria"].unique()),
            key="filtro_categorias",
        )
        canais = st.multiselect(
            "Canal",
            options=sorted(df["canal_venda"].unique()),
            default=sorted(df["canal_venda"].unique()),
            key="filtro_canais",
        )

    with st.sidebar.expander("Estado", expanded=False):
        estados = st.multiselect(
            "Estado",
            options=sorted(df["estado"].unique()),
            default=sorted(df["estado"].unique()),
            key="filtro_estados",
        )

    anos = [int(ano) for ano in anos_selecionados]
    meses = [numero for numero, nome in MESES.items() if nome in meses_nomes]

    if isinstance(intervalo, tuple) and len(intervalo) == 2:
        data_inicio, data_fim = intervalo
    elif isinstance(intervalo, tuple) and len(intervalo) == 1:
        data_inicio = data_fim = intervalo[0]
    else:
        data_inicio = data_fim = intervalo

    mascara = df["data_pedido"].between(pd.Timestamp(data_inicio), pd.Timestamp(data_fim))
    if anos:
        mascara &= df["ano"].isin(anos)
    if meses:
        mascara &= df["mes"].isin(meses)
    if categorias:
        mascara &= df["categoria"].isin(categorias)
    if canais:
        mascara &= df["canal_venda"].isin(canais)
    if estados:
        mascara &= df["estado"].isin(estados)

    return df.loc[mascara].copy()


def renderizar_kpi(titulo: str, valor: str, nota: str = "") -> None:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{titulo}</div>
            <div class="kpi-value">{valor}</div>
            <div class="kpi-note">{nota}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def renderizar_grade_kpis(kpis: list[tuple[str, str, str]], colunas: int = 4) -> None:
    for inicio in range(0, len(kpis), colunas):
        cols = st.columns(colunas)
        for coluna, item in zip(cols, kpis[inicio : inicio + colunas]):
            with coluna:
                renderizar_kpi(*item)


def serie_mensal_receita(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=["ano_mes", "receita_liquida"])
    mensal = (
        df.set_index("data_pedido")
        .resample("MS")["receita_liquida"]
        .sum()
        .reset_index()
        .rename(columns={"data_pedido": "ano_mes"})
    )
    return mensal


def grafico_barras_horizontal(
    df: pd.DataFrame,
    x: str,
    y: str,
    titulo: str,
    cor: str = PALETA["azul"],
    texto: str | None = None,
) -> go.Figure:
    dados = df.sort_values(x, ascending=True)
    fig = px.bar(
        dados,
        x=x,
        y=y,
        orientation="h",
        text=texto,
        color_discrete_sequence=[cor],
        template=TEMPLATE,
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(yaxis_title="", xaxis_title="")
    return configurar_figura(fig, titulo)


def grafico_donut(
    df: pd.DataFrame, names: str, values: str, titulo: str
) -> go.Figure:
    fig = go.Figure(
        data=[
            go.Pie(
                labels=df[names],
                values=df[values],
                hole=0.68,
                marker=dict(colors=CORES_GRAFICOS),
                textinfo="none",
                hovertemplate="%{label}<br>%{percent}<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        legend=dict(
            orientation="v",
            x=1.02,
            y=0.5,
            xanchor="left",
            yanchor="middle",
            font=dict(size=11),
        )
    )
    return configurar_figura(fig, titulo)


def mostrar_tabela_download(df: pd.DataFrame) -> None:
    st.divider()
    st.subheader("Dados filtrados")
    colunas_tabela = [
        "id_pedido",
        "data_pedido",
        "cliente_nome",
        "cidade",
        "estado",
        "canal_venda",
        "categoria",
        "produto",
        "receita_liquida",
        "lucro",
        "status_pedido",
        "avaliacao_cliente",
    ]

    tabela = df[colunas_tabela].copy()
    tabela["data_pedido"] = tabela["data_pedido"].dt.strftime("%Y-%m-%d")

    st.dataframe(
        tabela,
        width="stretch",
        hide_index=True,
        column_config={
            "id_pedido": st.column_config.NumberColumn("Pedido", format="%d"),
            "data_pedido": st.column_config.TextColumn("Data do pedido"),
            "cliente_nome": st.column_config.TextColumn("Cliente"),
            "cidade": st.column_config.TextColumn("Cidade"),
            "estado": st.column_config.TextColumn("Estado"),
            "canal_venda": st.column_config.TextColumn("Canal"),
            "categoria": st.column_config.TextColumn("Categoria"),
            "produto": st.column_config.TextColumn("Produto"),
            "receita_liquida": st.column_config.NumberColumn("Receita líquida", format="R$ %.2f"),
            "lucro": st.column_config.NumberColumn("Lucro", format="R$ %.2f"),
            "status_pedido": st.column_config.TextColumn("Status"),
            "avaliacao_cliente": st.column_config.NumberColumn("Avaliação", format="%d"),
        },
    )

    csv = tabela.to_csv(index=False).encode("utf-8-sig")
    st.markdown(
        """
        <div class="download-label">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none"
                 xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                <path d="M12 3v12m0 0 4-4m-4 4-4-4M5 21h14"
                      stroke="currentColor" stroke-width="2" stroke-linecap="round"
                      stroke-linejoin="round"/>
            </svg>
            <span>Exportar dados filtrados</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.download_button(
        label="Baixar CSV",
        data=csv,
        file_name="dados_filtrados_magalu.csv",
        mime="text/csv",
        width="stretch",
    )


def calcular_metricas_gerais(df: pd.DataFrame) -> dict[str, str]:
    financeiro = dados_financeiros(df)
    receita_total = financeiro["receita_liquida"].sum()
    lucro_total = financeiro["lucro"].sum()
    pedidos_financeiros = financeiro["id_pedido"].nunique()
    total_pedidos = df["id_pedido"].nunique()
    ticket_medio = divisao_segura(receita_total, pedidos_financeiros)
    margem_media = divisao_segura(lucro_total, receita_total) * 100
    taxa_cancelamento = df["status_pedido"].eq("Cancelado").mean() * 100
    avaliacao_media = df["avaliacao_cliente"].mean()

    def lider(grupo: str, valor: str, fonte: pd.DataFrame = financeiro) -> str:
        if fonte.empty:
            return "Sem dados"
        ranking = fonte.groupby(grupo, as_index=False)[valor].sum().sort_values(valor, ascending=False)
        return str(ranking.iloc[0][grupo]) if not ranking.empty else "Sem dados"

    produto_mais_vendido = lider("produto", "quantidade")
    categoria_mais_lucrativa = lider("categoria", "lucro")
    canal_maior_receita = lider("canal_venda", "receita_liquida")

    return {
        "faturamento": formatar_moeda(receita_total),
        "lucro": formatar_moeda(lucro_total),
        "pedidos": f"{total_pedidos:,.0f}".replace(",", "."),
        "ticket": formatar_moeda(ticket_medio),
        "margem": formatar_percentual(margem_media),
        "clientes": f"{df['cliente_id'].nunique():,.0f}".replace(",", "."),
        "produto": produto_mais_vendido,
        "categoria": categoria_mais_lucrativa,
        "canal": canal_maior_receita,
        "cancelamento": formatar_percentual(taxa_cancelamento),
        "avaliacao": f"{avaliacao_media:.2f}".replace(".", ","),
    }


def pagina_visao_geral(df: pd.DataFrame) -> None:
    st.title("Magalu Sales Intelligence Dashboard")
    st.markdown(
        "<div class='subtitle'>Visão executiva de vendas, lucratividade, canais, clientes e operação.</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='info-note'>Financeiro considera pedidos entregues e em transporte; cancelamentos seguem na análise operacional.</div>",
        unsafe_allow_html=True,
    )

    metricas = calcular_metricas_gerais(df)
    kpis = [
        ("Faturamento Total", metricas["faturamento"], "Receita líquida do período"),
        ("Lucro Total", metricas["lucro"], "Estimativa após custos"),
        ("Total de Pedidos", metricas["pedidos"], "Pedidos filtrados"),
        ("Ticket Médio", metricas["ticket"], "Receita por pedido válido"),
        ("Margem Média", metricas["margem"], "Lucro sobre receita"),
        ("Clientes Únicos", metricas["clientes"], "Base ativa no período"),
        ("Produto Mais Vendido", metricas["produto"], "Por quantidade"),
        ("Categoria Mais Lucrativa", metricas["categoria"], "Por lucro total"),
        ("Canal com Maior Receita", metricas["canal"], "Receita líquida"),
        ("Taxa de Cancelamento", metricas["cancelamento"], "Pedidos cancelados"),
        ("Avaliação Média", metricas["avaliacao"], "Nota de 1 a 5"),
    ]
    renderizar_grade_kpis(kpis)
    st.divider()

    financeiro = dados_financeiros(df)
    col1, col2 = st.columns([1.35, 1])
    with col1:
        mensal = serie_mensal_receita(financeiro)
        fig = px.area(
            mensal,
            x="ano_mes",
            y="receita_liquida",
            markers=True,
            color_discrete_sequence=[PALETA["azul"]],
            template=TEMPLATE,
        )
        fig.update_layout(xaxis_title="", yaxis_title="Receita líquida")
        fig.update_traces(
            line=dict(width=2.5),
            fillcolor=PALETA["azul_area"],
        )
        st.plotly_chart(configurar_figura(fig, "Faturamento mensal"), width="stretch")

    with col2:
        canais = (
            financeiro.groupby("canal_venda", as_index=False)["receita_liquida"]
            .sum()
            .sort_values("receita_liquida", ascending=False)
        )
        st.plotly_chart(
            grafico_donut(canais, "canal_venda", "receita_liquida", "Participação dos canais"),
            width="stretch",
        )

    receita_categoria = (
        financeiro.groupby("categoria", as_index=False)["receita_liquida"]
        .sum()
        .sort_values("receita_liquida", ascending=False)
    )
    fig_categoria = px.bar(
        receita_categoria,
        x="categoria",
        y="receita_liquida",
        color="categoria",
        color_discrete_sequence=CORES_GRAFICOS,
        template=TEMPLATE,
    )
    fig_categoria.update_layout(xaxis_title="", yaxis_title="Receita líquida", showlegend=False)
    st.plotly_chart(
        configurar_figura(fig_categoria, "Receita por categoria"),
        width="stretch",
    )


def pagina_produtos_categorias(df: pd.DataFrame) -> None:
    st.title("Produtos e Categorias")
    st.markdown(
        "<div class='subtitle'>Ranking de produtos, lucratividade por categoria e identificação de baixo desempenho.</div>",
        unsafe_allow_html=True,
    )
    financeiro = dados_financeiros(df)

    produto_receita = (
        financeiro.groupby("produto", as_index=False)
        .agg(receita_liquida=("receita_liquida", "sum"), lucro=("lucro", "sum"), quantidade=("quantidade", "sum"))
        .sort_values("receita_liquida", ascending=False)
    )

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            grafico_barras_horizontal(
                produto_receita.head(10),
                "receita_liquida",
                "produto",
                "Top 10 produtos por receita",
                PALETA["azul"],
            ),
            width="stretch",
        )
    with col2:
        st.plotly_chart(
            grafico_barras_horizontal(
                produto_receita.sort_values("lucro", ascending=False).head(10),
                "lucro",
                "produto",
                "Top 10 produtos por lucro",
                PALETA["verde"],
            ),
            width="stretch",
        )

    col3, col4 = st.columns(2)
    with col3:
        st.plotly_chart(
            grafico_barras_horizontal(
                produto_receita.sort_values("quantidade", ascending=False).head(10),
                "quantidade",
                "produto",
                "Top 10 produtos por quantidade vendida",
                PALETA["azul"],
            ),
            width="stretch",
        )
    with col4:
        margem_categoria = (
            financeiro.groupby("categoria", as_index=False)
            .agg(receita_liquida=("receita_liquida", "sum"), lucro=("lucro", "sum"))
            .assign(margem_lucro=lambda dados: dados["lucro"] / dados["receita_liquida"] * 100)
            .sort_values("margem_lucro", ascending=False)
        )
        fig = px.bar(
            margem_categoria,
            x="categoria",
            y="margem_lucro",
            color="margem_lucro",
            color_continuous_scale=[[0, PALETA["vermelho"]], [0.5, PALETA["amarelo"]], [1, PALETA["verde"]]],
            template=TEMPLATE,
        )
        fig.update_layout(xaxis_title="", yaxis_title="Margem de lucro (%)", coloraxis_showscale=False)
        st.plotly_chart(configurar_figura(fig, "Margem de lucro por categoria"), width="stretch")

    st.divider()
    st.subheader("Produtos com baixo desempenho")
    baixa_performance = produto_receita.assign(
        margem_lucro=lambda dados: np.where(
            dados["receita_liquida"].ne(0),
            dados["lucro"] / dados["receita_liquida"] * 100,
            0,
        )
    ).sort_values(["margem_lucro", "receita_liquida"], ascending=[True, True])
    st.dataframe(
        baixa_performance.head(10),
        width="stretch",
        hide_index=True,
        column_config={
            "produto": st.column_config.TextColumn("Produto"),
            "receita_liquida": st.column_config.NumberColumn("Receita líquida", format="R$ %.2f"),
            "lucro": st.column_config.NumberColumn("Lucro", format="R$ %.2f"),
            "quantidade": st.column_config.NumberColumn("Quantidade", format="%d"),
            "margem_lucro": st.column_config.NumberColumn("Margem (%)", format="%.2f%%"),
        },
    )


def pagina_clientes_regioes(df: pd.DataFrame) -> None:
    st.title("Clientes e Regiões")
    st.markdown(
        "<div class='subtitle'>Concentração geográfica da receita, ticket médio e satisfação por estado.</div>",
        unsafe_allow_html=True,
    )
    financeiro = dados_financeiros(df)

    clientes_unicos = df["cliente_id"].nunique()
    gasto_cliente = (
        financeiro.groupby(["cliente_id", "cliente_nome"], as_index=False)["receita_liquida"]
        .sum()
        .sort_values("receita_liquida", ascending=False)
    )
    cliente_top = "Sem dados" if gasto_cliente.empty else gasto_cliente.iloc[0]["cliente_nome"]
    gasto_top = 0 if gasto_cliente.empty else gasto_cliente.iloc[0]["receita_liquida"]

    colm1, colm2 = st.columns(2)
    with colm1:
        renderizar_kpi("Clientes únicos", f"{clientes_unicos:,.0f}".replace(",", "."), "Base ativa filtrada")
    with colm2:
        renderizar_kpi("Cliente com maior gasto", cliente_top, formatar_moeda(gasto_top))
    st.divider()

    estado_receita = (
        financeiro.groupby("estado", as_index=False)["receita_liquida"]
        .sum()
        .sort_values("receita_liquida", ascending=False)
    )
    cidade_receita = (
        financeiro.groupby("cidade", as_index=False)["receita_liquida"]
        .sum()
        .sort_values("receita_liquida", ascending=False)
    )

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            grafico_barras_horizontal(
                estado_receita.head(10),
                "receita_liquida",
                "estado",
                "Top 10 estados por receita",
                PALETA["azul"],
            ),
            width="stretch",
        )
    with col2:
        st.plotly_chart(
            grafico_barras_horizontal(
                cidade_receita.head(10),
                "receita_liquida",
                "cidade",
                "Top 10 cidades por faturamento",
                PALETA["verde"],
            ),
            width="stretch",
        )

    ticket_estado = (
        financeiro.groupby("estado", as_index=False)
        .agg(receita_liquida=("receita_liquida", "sum"), pedidos=("id_pedido", "nunique"))
        .assign(ticket_medio=lambda dados: dados["receita_liquida"] / dados["pedidos"])
        .sort_values("ticket_medio", ascending=False)
    )
    avaliacao_estado = (
        df.groupby("estado", as_index=False)["avaliacao_cliente"]
        .mean()
        .sort_values("avaliacao_cliente", ascending=False)
    )

    col3, col4 = st.columns(2)
    with col3:
        fig = px.bar(
            ticket_estado,
            x="estado",
            y="ticket_medio",
            color_discrete_sequence=[PALETA["azul"]],
            template=TEMPLATE,
        )
        fig.update_layout(xaxis_title="", yaxis_title="Ticket médio")
        st.plotly_chart(configurar_figura(fig, "Ticket médio por estado"), width="stretch")
    with col4:
        fig = px.bar(
            avaliacao_estado,
            x="estado",
            y="avaliacao_cliente",
            color_discrete_sequence=[PALETA["amarelo"]],
            template=TEMPLATE,
        )
        fig.update_layout(xaxis_title="", yaxis_title="Avaliação média", yaxis_range=[0, 5])
        st.plotly_chart(configurar_figura(fig, "Avaliação média por estado"), width="stretch")


def taxa_cancelamento_por(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    return (
        df.groupby(coluna, as_index=False)
        .agg(
            total_pedidos=("id_pedido", "count"),
            pedidos_cancelados=("status_pedido", lambda status: status.eq("Cancelado").sum()),
        )
        .assign(taxa_cancelamento=lambda dados: dados["pedidos_cancelados"] / dados["total_pedidos"] * 100)
        .sort_values("taxa_cancelamento", ascending=False)
    )


def pagina_operacao_pedidos(df: pd.DataFrame) -> None:
    st.title("Operação e Pedidos")
    st.markdown(
        "<div class='subtitle'>Status dos pedidos, cancelamentos, formas de pagamento, frete e avaliações.</div>",
        unsafe_allow_html=True,
    )

    frete_medio = df["frete"].mean()
    renderizar_kpi("Frete médio por pedido", formatar_moeda(frete_medio), "Média dos pedidos filtrados")
    st.divider()

    status_pedidos = (
        df["status_pedido"]
        .value_counts()
        .rename_axis("status_pedido")
        .reset_index(name="pedidos")
    )
    pagamento = (
        df["forma_pagamento"]
        .value_counts()
        .rename_axis("forma_pagamento")
        .reset_index(name="pedidos")
    )

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(
            grafico_donut(status_pedidos, "status_pedido", "pedidos", "Status dos pedidos"),
            width="stretch",
        )
    with col2:
        st.plotly_chart(
            grafico_donut(pagamento, "forma_pagamento", "pedidos", "Participação por forma de pagamento"),
            width="stretch",
        )

    st.divider()
    col3, col4 = st.columns(2)
    with col3:
        cancelamento_canal = taxa_cancelamento_por(df, "canal_venda")
        fig = px.bar(
            cancelamento_canal,
            x="canal_venda",
            y="taxa_cancelamento",
            color_discrete_sequence=[PALETA["vermelho"]],
            template=TEMPLATE,
        )
        fig.update_layout(xaxis_title="", yaxis_title="Taxa de cancelamento (%)")
        st.plotly_chart(configurar_figura(fig, "Taxa de cancelamento por canal"), width="stretch")
    with col4:
        cancelamento_categoria = taxa_cancelamento_por(df, "categoria")
        st.plotly_chart(
            grafico_barras_horizontal(
                cancelamento_categoria,
                "taxa_cancelamento",
                "categoria",
                "Taxa de cancelamento por categoria",
                PALETA["vermelho"],
            ),
            width="stretch",
        )

    avaliacao_categoria = (
        df.groupby("categoria", as_index=False)["avaliacao_cliente"]
        .mean()
        .sort_values("avaliacao_cliente", ascending=False)
    )
    fig = px.bar(
        avaliacao_categoria,
        x="categoria",
        y="avaliacao_cliente",
        color="avaliacao_cliente",
        color_continuous_scale=[[0, PALETA["vermelho"]], [0.5, PALETA["amarelo"]], [1, PALETA["verde"]]],
        template=TEMPLATE,
    )
    fig.update_layout(
        xaxis_title="",
        yaxis_title="Avaliação média",
        yaxis_range=[0, 5],
        coloraxis_showscale=False,
    )
    st.plotly_chart(configurar_figura(fig, "Avaliação média por categoria"), width="stretch")


def pagina_previsao_vendas(df: pd.DataFrame) -> None:
    st.title("Previsão de Vendas (IA)")
    st.markdown(
        "<div class='subtitle'>Projeção simples de faturamento mensal para apoiar leitura de tendência.</div>",
        unsafe_allow_html=True,
    )
    financeiro = dados_financeiros(df)
    mensal = serie_mensal_receita(financeiro).sort_values("ano_mes")
    mensal = mensal[mensal["receita_liquida"].gt(0)].reset_index(drop=True)

    if len(mensal) < 3:
        st.warning("Não há meses suficientes para calcular uma previsão confiável com os filtros atuais.")
        return

    x = np.arange(len(mensal)).reshape(-1, 1)
    y = mensal["receita_liquida"].to_numpy()
    modelo = LinearRegression()
    modelo.fit(x, y)

    proximos_indices = np.arange(len(mensal), len(mensal) + 3).reshape(-1, 1)
    previsoes = np.maximum(modelo.predict(proximos_indices), 0)
    proximas_datas = pd.date_range(
        mensal["ano_mes"].max() + pd.offsets.MonthBegin(1),
        periods=3,
        freq="MS",
    )
    df_previsao = pd.DataFrame({"ano_mes": proximas_datas, "receita_liquida": previsoes})

    proximo_mes = df_previsao.iloc[0]["receita_liquida"]
    ultimo_mes = mensal.iloc[-1]["receita_liquida"]
    variacao = divisao_segura(proximo_mes - ultimo_mes, ultimo_mes) * 100
    tendencia = "Crescimento" if variacao >= 0 else "Queda"
    cor_tendencia = PALETA["verde"] if variacao >= 0 else PALETA["vermelho"]

    col1, col2, col3 = st.columns(3)
    with col1:
        renderizar_kpi("Faturamento previsto próximo mês", formatar_moeda(proximo_mes), "Modelo LinearRegression")
    with col2:
        st.markdown(
            f"""
            <div class="kpi-card" style="border-top-color:{cor_tendencia};">
                <div class="kpi-label">Tendência</div>
                <div class="kpi-value" style="color:{cor_tendencia};">{tendencia}</div>
                <div class="kpi-note">Comparado ao último mês histórico</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col3:
        renderizar_kpi("Variação esperada", formatar_percentual(variacao), "Próximo mês vs. mês anterior")

    st.divider()
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=mensal["ano_mes"],
            y=mensal["receita_liquida"],
            mode="lines+markers",
            name="Histórico",
            line=dict(color=PALETA["azul"], width=3),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=df_previsao["ano_mes"],
            y=df_previsao["receita_liquida"],
            mode="lines+markers",
            name="Previsão",
            line=dict(color=PALETA["verde"], width=3, dash="dash"),
        )
    )
    fig.update_layout(xaxis_title="", yaxis_title="Receita líquida")
    st.plotly_chart(configurar_figura(fig, "Histórico e previsão de faturamento"), width="stretch")

    st.divider()
    st.markdown(
        "<div class='info-note'>A previsão usa uma regressão linear simples sobre o faturamento mensal agregado. O modelo não incorpora campanhas, ruptura de estoque, inflação, eventos macroeconômicos nem mudanças de mix, por isso deve ser usado como leitura exploratória de tendência.</div>",
        unsafe_allow_html=True,
    )

    st.subheader("Próximos 3 meses previstos")
    previsao_tabela = df_previsao.copy()
    previsao_tabela["mes_previsto"] = previsao_tabela["ano_mes"].dt.strftime("%Y-%m")
    st.dataframe(
        previsao_tabela[["mes_previsto", "receita_liquida"]],
        width="stretch",
        hide_index=True,
        column_config={
            "mes_previsto": "Mês previsto",
            "receita_liquida": st.column_config.NumberColumn("Faturamento previsto", format="R$ %.2f"),
        },
    )


def main() -> None:
    aplicar_css()
    df = carregar_dados()

    st.sidebar.title("Magalu Sales")
    st.sidebar.caption("Intelligence Dashboard")
    st.sidebar.markdown(
        f"<hr style='margin: 0.9rem 0 1rem 0; border: 0; border-top: 0.5px solid {PALETA['borda_sidebar']}'>",
        unsafe_allow_html=True,
    )
    pagina = st.sidebar.radio(
        "Navegação",
        [
            "Visão Geral",
            "Produtos e Categorias",
            "Clientes e Regiões",
            "Operação e Pedidos",
            "Previsão de Vendas (IA)",
        ],
    )

    df_filtrado = aplicar_filtros(df)

    if df_filtrado.empty:
        st.warning("Nenhum pedido encontrado para os filtros selecionados. Ajuste os filtros para visualizar os indicadores.")
        return

    with st.spinner("Preparando visualizações..."):
        if pagina == "Visão Geral":
            pagina_visao_geral(df_filtrado)
        elif pagina == "Produtos e Categorias":
            pagina_produtos_categorias(df_filtrado)
        elif pagina == "Clientes e Regiões":
            pagina_clientes_regioes(df_filtrado)
        elif pagina == "Operação e Pedidos":
            pagina_operacao_pedidos(df_filtrado)
        else:
            pagina_previsao_vendas(df_filtrado)

        mostrar_tabela_download(df_filtrado)


if __name__ == "__main__":
    main()
