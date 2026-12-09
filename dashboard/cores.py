"""
Cores do Dashbord

Obs: nenhum tema é de autoria minha. Apenas selecionei alguns que uso e gosto.

Autor: Gabriel
Data de criação: 22/11/2026
"""

from plotly.colors import sample_colorscale
import streamlit as st

TEMAS = {
    "Flexoki": {
        # https://stephango.com/flexoki
        "FUNDO":            "#FFFCF0",  # paper    (bg)
        "FUNDO_SECUNDARIO": "#F2F0E5",  # base-50  (bg-2)
        "FUNDO_SUAVE": "#F2F0E5",  # base-50  (bg-2)

        "LARANJA":  "#BC5215",  # orange-600
        "CEU":      "#4385BE",  # blue-400
        "VERDE":    "#66800B",  # green-600
        "AMARELO":  "#D0A215",  # yellow-400
        "AZUL":     "#205EA6",  # blue-600
        "VERMELHO": "#AF3029",  # red-600
        "ROSA":     "#A02F6F",  # magenta-600

        "POSITIVO": "#24837B",  # cyan-600

        "TEXTO":       "#100F0F",  # black   (tx)
        "TEXTO_SUAVE": "#6F6E69",  # base-600 (tx-2)
        "NEUTRO":      "#B7B5AC",  # base-300 (tx-3)
        "GRADE":       "#E6E4D9",  # base-100 (ui)

        "AZUL_CLARO":  "#C6DDE8",  # blue-100
        "MARINHO":     "#163B66",  # blue-800

        "RAMPA_AZUL": ["#92BFDB", "#66A0C8", "#4385BE", "#205EA6", "#163B66"],  # blue 200/300/400/600/800
    },

    "Flexoki_Dark": {
        # https://stephango.com/flexoki
        "FUNDO":            "#100F0F",  # black    (bg)
        "FUNDO_SECUNDARIO": "#1C1B1A",  # base-950 (bg-2)
        "FUNDO_SUAVE":      "#1C1B1A",  # base-950 (bg-2)

        "LARANJA":  "#DA702C",  # orange-400
        "CEU":      "#66A0C8",  # blue-300
        "VERDE":    "#879A39",  # green-400
        "AMARELO":  "#D0A215",  # yellow-400
        "AZUL":     "#4385BE",  # blue-400
        "VERMELHO": "#D14D41",  # red-400
        "ROSA":     "#CE5D97",  # magenta-400

        "POSITIVO": "#3AA99F",  # cyan-400

        "TEXTO":       "#CECDC3",  # base-200 (tx)
        "TEXTO_SUAVE": "#878580",  # base-500 (tx-2)
        "NEUTRO":      "#575653",  # base-700 (tx-3)
        "GRADE":       "#282726",  # base-900 (ui)
        "AZUL_CLARO":  "#163B66",  # blue-800
        "MARINHO":     "#92BFDB",  # blue-200

        "RAMPA_AZUL": ["#163B66", "#205EA6", "#4385BE", "#66A0C8", "#92BFDB"],  # blue 800/600/400/300/200
    },

    "Seoul256": {
        "FUNDO":            "#E1E1E1",  # 253
        "FUNDO_SECUNDARIO": "#D9D9D9",  # 252
        "FUNDO_SUAVE": "#E1E1E1",  # 253

        "LARANJA":  "#9A7200",  # 94
        "CEU":      "#70BDDF",  # 74
        "VERDE":    "#719872",  # 65
        "AMARELO":  "#BDBB72",  # 143
        "AZUL":     "#0074BE",  # 25
        "VERMELHO": "#9B1300",  # 88
        "ROSA":     "#9B1D72",  # 89

        "POSITIVO": "#009799",  # 23

        "TEXTO":       "#4B4B4B",  # 237
        "TEXTO_SUAVE": "#616161",  # 239
        "NEUTRO":      "#BFBFBF",  # 249
        "GRADE":       "#D1D0D1",  # 251
        "AZUL_CLARO":  "#BCE0FF",  # 153
        "MARINHO":     "#007299",  # 24

        "RAMPA_AZUL": ["#98BEDE", "#719CDF", "#0099BD", "#0074BE", "#007299"],
    },

    "Gruvbox_Material_Dark": {
        "FUNDO":            "#1D2021",  # bg0 (hard)
        "FUNDO_SECUNDARIO": "#282828",  # bg1
        "FUNDO_SUAVE":      "#282828",  # bg1

        "LARANJA":  "#E78A4E",  # orange
        "CEU":      "#7DAEA3",  # blue
        "VERDE":    "#A9B665",  # green
        "AMARELO":  "#D8A657",  # yellow
        "AZUL":     "#7DAEA3",  # blue
        "VERMELHO": "#EA6962",  # red
        "ROSA":     "#D3869B",  # purple

        "POSITIVO": "#89B482",  # aqua

        "TEXTO":       "#D4BE98",  # fg0
        "TEXTO_SUAVE": "#A89984",  # grey2
        "NEUTRO":      "#7C6F64",  # grey0
        "GRADE":       "#3C3836",  # bg3
        "AZUL_CLARO":  "#2E3B3B",  # bg_visual_blue
        "MARINHO":     "#7DAEA3",  # blue

        "RAMPA_AZUL": ["#0D3138", "#295053", "#45706E", "#618F88", "#7DAEA3"],
    },

    "Ayu_Dark": {
        "FUNDO":            "#10141C",  # bg
        "FUNDO_SECUNDARIO": "#0D1017",  # ui bg
        "FUNDO_SUAVE":      "#0D1017",  # ui bg

        "LARANJA":  "#FF8F40",  # keyword
        "CEU":      "#59C2FF",  # entity
        "VERDE":    "#AAD94C",  # string
        "AMARELO":  "#FFB454",  # func
        "AZUL":     "#39BAE6",  # tag
        "VERMELHO": "#F07178",  # markup
        "ROSA":     "#D2A6FF",  # constant (roxo)

        "POSITIVO": "#95E6CB",  # regexp (ciano)

        "TEXTO":       "#BFBDB6",  # fg
        "TEXTO_SUAVE": "#6C7380",  # ui fg
        "NEUTRO":      "#626A73",  # comment
        "GRADE":       "#1A1F29",  # line
        "AZUL_CLARO":  "#273747",  # selection
        "MARINHO":     "#ACE0FF",  # fim da rampa (derivado)

        "RAMPA_AZUL": ["#1C5D73", "#2B8CAC", "#39BAE6", "#59C2FF", "#ACE0FF"],
    },

    "Ayu_Light": {
        "FUNDO":            "#F8F9FA",  # bg
        "FUNDO_SECUNDARIO": "#F0F0F0",  # line highlight
        "FUNDO_SUAVE":      "#F0F0F0",  # line highlight

        "LARANJA":  "#FA8D3E",  # keyword
        "CEU":      "#55B4D4",  # tag
        "VERDE":    "#86B300",  # string
        "AMARELO":  "#F2AE49",  # func
        "AZUL":     "#399EE6",  # entity
        "VERMELHO": "#F07171",  # markup
        "ROSA":     "#A37ACC",  # constant (roxo)

        "POSITIVO": "#4CBF99",  # regexp (ciano)

        "TEXTO":       "#5C6166",  # fg
        "TEXTO_SUAVE": "#828C99",  # ui fg
        "NEUTRO":      "#ABB0B6",  # gutter / comment
        "GRADE":       "#E7E8E9",  # selection (antiga)
        "AZUL_CLARO":  "#D3E1F5",  # selection atual (derivado)
        "MARINHO":     "#1C4F73",  # fim da rampa (derivado)

        "RAMPA_AZUL": ["#9CCEF2", "#6AB6EC", "#399EE6", "#2B76AC", "#1C4F73"],
    },

    "Tableau10": {
        "FUNDO":            "#FFFFFF",
        "FUNDO_SECUNDARIO": "#F5F5F5",
        "FUNDO_SUAVE":      "#F5F5F5",

        "LARANJA":  "#F28E2B",  # orange
        "CEU":      "#A0CBE8",  # light blue (Tableau 20)
        "VERDE":    "#59A14F",  # green
        "AMARELO":  "#EDC948",  # yellow
        "AZUL":     "#4E79A7",  # blue
        "VERMELHO": "#E15759",  # red
        "ROSA":     "#B07AA1",  # purple

        "POSITIVO": "#76B7B2",  # teal

        "TEXTO":       "#333333",
        "TEXTO_SUAVE": "#666666",
        "NEUTRO":      "#BAB0AC",  # gray
        "GRADE":       "#E6E6E6",
        "AZUL_CLARO":  "#D3DDE9",  # blue + 75% branco
        "MARINHO":     "#273C53",  # blue + 50% preto

        "RAMPA_AZUL": ["#A6BCD3", "#7A9ABD", "#4E79A7", "#3A5B7D", "#273C53"],
    },
}


TEMA_PADRAO = list(TEMAS)[0] # o primeiro eh o padrao

# completa cores derivadas
for cores_tema in TEMAS.values():
    cores_tema.setdefault("NEGATIVO", cores_tema["VERMELHO"])

    # graficos com multiplas linhas usam as seguintes cores, em sequencia.
    cores_tema.setdefault("PALETA", [
        cores_tema["AZUL"], cores_tema["VERMELHO"], cores_tema["AMARELO"], cores_tema["CEU"],
        cores_tema["ROSA"], cores_tema["VERDE"], cores_tema["LARANJA"]
    ])

    cores_tema.setdefault("CORES_SEXO", {
        "Homens":   cores_tema["AZUL"],
        "Mulheres": cores_tema["ROSA"],
        "Total":    cores_tema["MARINHO"]
    })


def tema_atual() -> str:
    # cada usuario (sessao) guarda o seu proprio tema
    nome = st.session_state.get("tema", TEMA_PADRAO)
    if nome not in TEMAS:
        nome = TEMA_PADRAO
    return nome


def __getattr__(nome: str):
    # chamado pelo python quando se acessa tema.AZUL, tema.PALETA, etc.
    cores = TEMAS[tema_atual()]

    if nome in cores:
        return cores[nome]
    raise AttributeError(nome)


def rampa(n: int) -> list[str]:
    cores = TEMAS[tema_atual()]

    if n <= 1:
        return [cores["AZUL"]]

    rampa_azul = cores["RAMPA_AZUL"]
    escala = [[i / (len(rampa_azul) - 1), cor] for i, cor in enumerate(rampa_azul)]
    return sample_colorscale(escala, [i / (n - 1) for i in range(n)])
