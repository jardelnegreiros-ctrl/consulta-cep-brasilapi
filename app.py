from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

from banco import criar_tabela, salvar_cep, carregar_ceps, CAMINHO_BANCO
from coletor import consultar_cep, limpar_cep


PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_EXPORTS = PASTA_PROJETO / "exports"
PASTA_EXPORTS.mkdir(exist_ok=True)


st.set_page_config(
    page_title="Consulta de CEP - BrasilAPI",
    page_icon="📍",
    layout="wide"
)


criar_tabela()


st.title("📍 Consulta de CEP com BrasilAPI")
st.write("Projeto prático: usuário digita CEP → API pública → SQLite → Dashboard")

st.info(f"Banco usado: {CAMINHO_BANCO}")


st.subheader("Consultar CEP")

col_cep, col_botao = st.columns([3, 1])

with col_cep:
    cep_digitado = st.text_input(
        "Digite um CEP",
        placeholder="Exemplo: 01001000 ou 01001-000"
    )

with col_botao:
    st.write("")
    st.write("")
    consultar = st.button("Consultar", use_container_width=True)


if consultar:
    if not cep_digitado:
        st.warning("Digite um CEP antes de consultar.")
    else:
        try:
            with st.spinner("Consultando CEP na BrasilAPI..."):
                dados = consultar_cep(cep_digitado)
                salvar_cep(dados)

            st.success("CEP consultado e salvo com sucesso!")

            st.subheader("Resultado da consulta")

            resultado = {
                "CEP": dados.get("cep"),
                "Estado": dados.get("state"),
                "Cidade": dados.get("city"),
                "Bairro": dados.get("neighborhood"),
                "Rua": dados.get("street"),
                "Serviço": dados.get("service")
            }

            st.json(resultado)

        except ValueError as erro:
            st.error(str(erro))

        except Exception as erro:
            st.error(f"Erro inesperado: {erro}")


df = carregar_ceps()


st.divider()

st.subheader("Histórico de consultas")


if df.empty:
    st.warning("Nenhum CEP foi consultado ainda.")
    st.stop()


total_consultas = len(df)
total_cidades = df["cidade"].nunique()
total_estados = df["estado"].nunique()


col1, col2, col3 = st.columns(3)

col1.metric("Total de CEPs consultados", total_consultas)
col2.metric("Cidades diferentes", total_cidades)
col3.metric("Estados diferentes", total_estados)


st.subheader("Tabela de histórico")

st.dataframe(df, use_container_width=True)


st.subheader("Consultas por estado")

consultas_estado = (
    df.dropna(subset=["estado"])
    .groupby("estado")
    .size()
    .reset_index(name="quantidade")
    .sort_values("quantidade", ascending=False)
)

fig_estado = px.bar(
    consultas_estado,
    x="estado",
    y="quantidade",
    title="Quantidade de CEPs consultados por estado",
    text="quantidade"
)

st.plotly_chart(fig_estado, use_container_width=True)


st.subheader("Consultas por cidade")

consultas_cidade = (
    df.groupby(["estado", "cidade"])
    .size()
    .reset_index(name="quantidade")
    .sort_values("quantidade", ascending=False)
)

st.dataframe(consultas_cidade, use_container_width=True)


st.subheader("Exportar histórico")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Baixar CSV",
    data=csv,
    file_name="historico_ceps.csv",
    mime="text/csv"
)


excel_path = PASTA_EXPORTS / "historico_ceps.xlsx"
df.to_excel(excel_path, index=False)

with open(excel_path, "rb") as arquivo:
    st.download_button(
        label="Baixar Excel",
        data=arquivo,
        file_name="historico_ceps.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )