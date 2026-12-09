import plotly.graph_objects as go
import plotly.io as pio

import dashboard.cores as tema
import dashboard.graficos.configs_grafs as cfg


def criar_template(cores: dict) -> go.layout.Template:

    # configuracoes comuns aos eixos x e y
    CONFIG_EIXOS = dict(
        automargin=True, # aumenta a margem automaticamente se necessario
        fixedrange=True, # p/ zoom n alterar o intervalo do graf
        separatethousands=True,
        exponentformat="none", # n usar notacao cientifica
        title=dict(
            font=dict(
                size=cfg.TAM_TITULO,
                color=cores['TEXTO_SUAVE']
            )
        ),
        tickfont=dict(
            color=cores['TEXTO_SUAVE']
        ),
    )

    # template plotly
    return go.layout.Template(layout=dict(
        # Fonte:
        font=dict(
            family='Gelasio, Georgia, serif',
            size=cfg.TAM_FONTE,
            color=cores['TEXTO']
        ),

        # Paleta:
        colorway=cores['PALETA'],

        # separadores (, para decimal; . para milhar)
        separators=",.",

        # cores de fundo:
        paper_bgcolor="rgba(0,0,0,0)", # fundo que fica ao redor
        plot_bgcolor="rgba(0,0,0,0)",

        # altura padrao dos graficos:
        height=cfg.ALTURA_GRAFICO,

        # margem:
        margin=dict(l=0, r=8, t=8, b=0),

        # hover:
        hovermode="x unified",
        hoverlabel=dict(
            bgcolor=cores['FUNDO'],
            bordercolor=cores['GRADE'],
            align="left",
            font=dict(
                family='"JetBrains Mono", monospace',
                size=cfg.TAM_FONTE_PEQUENA,
                color=cores['TEXTO']
            )
        ),

        # legenda
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.12,
            x=0,
            title_text=""
        ),

        # barras
        barcornerradius=cfg.AREDONDAMENTO_BARRAS,
        bargap=cfg.ESPACAMENTO_BARRAS,

        # eixos
        xaxis=dict(
            **CONFIG_EIXOS,
            showgrid=False,
            linecolor=cores['GRADE'],
            ticks=""
        ),

        yaxis=dict(
            **CONFIG_EIXOS,
            gridcolor=cores['GRADE'],
            zeroline=False
        ),
    ))

# criar um template para cada tema
# nome: identifica_<nome-do-tema>

for nome_tema, cores_tema in tema.TEMAS.items():
    pio.templates["identifica_" + nome_tema] = criar_template(cores_tema)

pio.templates.default = "identifica_" + tema.TEMA_PADRAO
