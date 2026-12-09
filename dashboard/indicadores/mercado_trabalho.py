"""
Gráficos dos indicadores 15-28 (mercado de trabalho)

Autor: Gabriel
Data de criação: 23/11/2026
"""

import pandas as pd

import dashboard.componentes as cmp
import dashboard.dados as dados
import dashboard.graficos.grafs as graficos
import dashboard.cores as tema

import streamlit as st

# os indicadores 15-20 estao na mesma tabela do SIDRA
def inds15_20_helper(df: pd.DataFrame, cod_variavel: str, rotulo: str, unidade_grafico: str, unidade_destaque: str = "", fator: float = 1):
    serie = dados.filtrar(df, cod_variavel=cod_variavel)
    serie["valor"] = serie["valor"] * fator

    cmp.exibir_valor_mais_recente_destaque(serie, rotulo, unidade=unidade_destaque)

    fig = graficos.grafico_barras(serie, unidade=unidade_grafico)
    fig.update_layout(height=200)

    cmp.renderizar_grafico(fig)


def indicador_015(df: pd.DataFrame):
    inds15_20_helper(df, "707", "Pessoal ocupado", unidade_grafico="pessoas")


def indicador_016(df: pd.DataFrame):
    inds15_20_helper(df, "708", "Pessoal assalariado", unidade_grafico="pessoas")


def indicador_017(df: pd.DataFrame):
    inds15_20_helper(df, "367", "Empresas e organizações", unidade_grafico="unidades")


def indicador_018(df: pd.DataFrame):
    inds15_20_helper(df, "706", "Unidades locais", unidade_grafico="unidades")


def indicador_019(df: pd.DataFrame):
    # a tabela está em Mil Reais -> multiplica por 1000 para ficar em R$
    inds15_20_helper(df, "662", "Salários e remunerações", unidade_grafico="R$", unidade_destaque="R$", fator=1000)


def indicador_020(df: pd.DataFrame):
    inds15_20_helper(df, "10143", "Salário médio mensal", unidade_grafico="R$", unidade_destaque="R$ cheio")


def indicador_021(df: pd.DataFrame):
    media = dados.filtrar(df, cod_variavel="13536")
    cmp.exibir_total_destaque(media, "Rendimento médio", unidade="R$ cheio")

    # filtrar pela categoria 2 (Posição na ocupação e categoria do emprego no trabalho principal, cod 11913)
    por_posicao_e_catemp = dados.filtrar(media, categoria_1=["Homens", "Mulheres"])
    por_posicao_e_catemp = dados.sem_total(por_posicao_e_catemp, "categoria_2")

    cmp.renderizar_grafico(
        graficos.grafico_barras_horizontal(
            por_posicao_e_catemp,
            y="categoria_2",
            serie="categoria_1",
            cores=tema.CORES_SEXO,
            unidade="R$"
        )
    )


def indicador_022(df: pd.DataFrame):
    medidas = {
        "13536": "Média",
        "13537": "Mediana"
    }

    dtf = dados.filtrar(df, cod_variavel=list(medidas), categoria_1="Total")
    dtf["medida"] = dtf["cod_variavel"].map(medidas)

    mediana = dados.filtrar(dtf, medida="Mediana")
    cmp.exibir_total_destaque(mediana, "Rendimento mediano", unidade="R$ cheio")

    por_posicao = dados.sem_total(dtf, "categoria_2")
    cmp.renderizar_grafico(
        graficos.grafico_halteres(
            por_posicao,
            categoria="categoria_2",
            serie="medida",
            cores=[tema.AZUL, tema.VERDE],
            unidade="R$"
        )
    )


def indicador_023(df: pd.DataFrame):
    dtf = dados.filtrar(df, cod_variavel="708")
    ano = cmp.dropdown_anos(dtf, key="ind023_ano")

    dtf = dados.filtrar(dtf, ano=ano)
    dtf = dados.so_secoes_cnae(dtf, "categoria_1")

    if dtf.empty:
        cmp.exibir_mensagem_sem_dados()
        return

    cmp.renderizar_grafico(
        graficos.grafico_barras_horizontal(dtf, y="categoria_1", unidade="pessoas assalariadas")
    )


def _soma_anual(df: pd.DataFrame, nome_variavel: str) -> pd.DataFrame:
    # as séries do Novo Caged são mensais. Como o ETL atualmente está trabalhando somente com o ano, somamos.
    dtf = dados.filtrar(df, nome_variavel=nome_variavel)
    return dtf.groupby("ano", as_index=False).agg(
        valor=("valor", "sum"),
        meses=("mes", "nunique"),
    )

def _exibir_caged(df: pd.DataFrame, nome_variavel: str, key: str, unidade: str, com_sinal: bool = False):
    visao = cmp.botoes_escolha("Visão", ["Por ano", "Por mês"], key=key + "_visao")

    if visao == "Por ano":
        anual = _soma_anual(df, nome_variavel)

        if com_sinal:
            fig = graficos.grafico_barras_com_sinal(anual, unidade=unidade)
        else:
            fig = graficos.grafico_barras(anual, unidade=unidade)
        cmp.renderizar_grafico(fig)

        # avisar se o ano nao esta completo
        ultimo = anual.sort_values("ano").iloc[-1]
        if ultimo["meses"] < 12:
            st.caption(f"{int(ultimo['ano'])}: apenas {int(ultimo['meses'])} meses divulgados até agora.")
    else:
        dtf = dados.filtrar(df, nome_variavel=nome_variavel)
        ano = cmp.dropdown_anos(dtf, key=key + "_ano")
        mensal = dados.filtrar(dtf, ano=ano)

        cmp.renderizar_grafico(
            graficos.grafico_barras_mensal(mensal, unidade=unidade, com_sinal=com_sinal)
        )


def indicador_024(df: pd.DataFrame):
    _exibir_caged(df, "admissoes", key="ind024", unidade="admissões")


def indicador_025(df: pd.DataFrame):
    _exibir_caged(df, "desligamentos", key="ind025", unidade="desligamentos")



def indicador_026(df: pd.DataFrame):
    saldo = _soma_anual(df, "saldo_empregos")
    cmp.exibir_valor_mais_recente_destaque(saldo[saldo["meses"] == 12], "Saldo")

    _exibir_caged(df, "saldo_empregos", key="ind026", unidade="vínculos", com_sinal=True)


def indicador_027(df: pd.DataFrame):
    # classificações: 1 sexo, 2 cor ou raça, 3 contribuição p/ previdência, 4 seção de atividade
    dimensoes = {
        "Seção de atividade": "categoria_4",
        "Sexo": "categoria_1",
        "Cor ou raça": "categoria_2",
    }
    cmp.comparar_composicao(df, partes="categoria_3", dimensoes=dimensoes, key="ind027_dim")


def indicador_028(df: pd.DataFrame):
    # classificações: 1 sexo, 2 cor ou raça, 3 nível de instrução, 4 número de trabalhos
    dimensoes = {
        "Sexo": "categoria_1",
        "Cor ou raça": "categoria_2",
        "Número de trabalhos": "categoria_4",
    }
    dtf = dados.sem_indeterminados(df, "categoria_3")
    cmp.comparar_composicao(dtf, partes="categoria_3", dimensoes=dimensoes, key="ind028_dim")
