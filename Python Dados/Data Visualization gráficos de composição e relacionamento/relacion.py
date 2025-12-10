import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import numpy as np
import seaborn as sns


# Definindo a paleta de cores
AZUL1, AZUL2, AZUL3, AZUL4, AZUL5, AZUL6 = '#174A7E', '#4A81BF', "#6495ED", '#2596BE', '#94AFC5', '#CDDBF3'
CINZA1, CINZA2, CINZA3, CINZA4, CINZA5, BRANCO = '#231F20', '#414040', '#555655', '#A6A6A5', '#BFBEBE', '#FFFFFF'
VERMELHO1, VERMELHO2, LARANJA1 = '#C3514E',	'#E6BAB7',	'#F79747'
VERDE1, VERDE2, VERDE3 = '#0C8040',	'#9ABB59', '#9ECCB3'

df_pib = pd.read_csv('pib_br_2002_2020_estados.csv')

df_pib_2002 = df_pib.query("ano == 2002")[["regiao","pib"]]
df_pib_2020 = df_pib.query("ano == 2020")[["regiao","pib"]]

df_pib_2002 = df_pib_2002.groupby("regiao").sum().sort_values("pib", ascending=False)
df_pib_2020 = df_pib_2020.groupby("regiao").sum().sort_values("pib", ascending=False)

# Área do gráfico e tema da visualização
fig, axs = plt.subplots(1, 2, figsize=(14,6))

cores = [AZUL3, LARANJA1, AZUL5 , VERDE1, CINZA5]

plt.suptitle('Produto Interno Bruto (PIB) por região', fontsize=18, color=CINZA1, ha = 'right', x = 0.5, y = 1.05)

# # GRÁFICO 1 - PIB de 2002 por região
ptc, text, _ = axs[0].pie(data = df_pib_2002, x = "pib", labels = df_pib_2002.index, autopct="%.1f%%",
                         pctdistance=0.6, textprops={"size": 12, "fontweight":"bold", "color": BRANCO},
                           colors = cores)
for i, p in enumerate(ptc):
   text[i].set_color(p.get_facecolor())

# # GRÁFICO 2 - PIB de 2020 por região
ptc, text, _ = axs[1].pie(data = df_pib_2020, x = "pib", labels = df_pib_2020.index, autopct="%.1f%%",
                          pctdistance=0.6, textprops={"size": 12, "fontweight":"bold", "color": BRANCO},
                          colors = cores)
for i, p in enumerate(ptc):
  text[i].set_color(p.get_facecolor())





# df_mg_2020 = df_pib.query("ano == 2020")[["sigla_uf", "pib"]]

# df_mg_2020.loc[df_mg_2020["sigla_uf"] == "MG", "sigla_uf"] = "Minas Gerais"
# df_mg_2020.loc[df_mg_2020["sigla_uf"] != "Minas Gerais", "sigla_uf"] = "Outros"

# df_mg_2020 = df_mg_2020.groupby("sigla_uf").sum()


# fig, ax = plt.subplots(figsize=(6,6))

# # Definindo as cores do gráfico
# cores = [AZUL3, CINZA5]


# plt.suptitle('PIB de Minas Gerais em relação ao Brasil em 2020', fontsize=18, color=CINZA1, ha = 'left', x = 0, y = 0.9)


# ptc, text, _ = ax.pie(data = df_mg_2020, x="pib", labels=df_mg_2020.index, autopct = "%.1f%%",
#                       startangle = 0, pctdistance = 0.8, wedgeprops=dict(width=0.4),
#                       textprops=dict(size=12, fontweight="bold", color= BRANCO),
#                       colors = cores)

# # Ajustando as cores das regiões relativas às fatias
# for i, p in enumerate(ptc):
#   text[i].set_color(p.get_facecolor())





# bahia = df_pib.query("sigla_uf == 'BA' and ano == 2020")[["pib","impostos_liquidos", "va"]]
# bahia.rename(columns = {"pib":"PIB", "impostos_liquidos": 
#                         "Impostos Líquidos", "va":"Valor Adicionado Bruto"}, inplace=True)

# bahia = bahia.melt(var_name = "Indicadores", value_name = "Valores")


# bahia.loc[bahia["Indicadores"] == "Impostos Líquidos", "Valores"] = bahia["Valores"] * -1
# bahia["Valores_str"] = (bahia["Valores"]/1e9).map("R$ {:,.2f} Bi".format)
# bahia["Medidas"] = ["absolute", "relative", "total"]


# fig = go.Figure( go.Waterfall(name = "", orientation = "v", measure = bahia["Medidas"],
#                              x = bahia["Indicadores"],  y = bahia["Valores"],
#                              text = bahia["Valores_str"], textposition = "outside",
#                              connector_line = dict(color = CINZA3),
#                              totals_marker = dict(color = AZUL3),
#                              decreasing_marker = dict(color = VERMELHO1)
#                              )
#               )
# fig.update_layout(width=1000, height=500, font_family = 'DejaVu Sans', font_size=15,
#                   font_color= CINZA2, title_font_color= CINZA1, title_font_size=24,
#                   title_text='Distribuição do Produto Interno Bruto (PIB) da Bahia em 2020' +
#                              '<br><sup size=1 style="color:#555655">Impostos líquidos e Valores ' +
#                               'Adicionados Brutos de bens e serviços (em bilhões de reais)</sup>',
#                   title_pad_l = 50, plot_bgcolor= BRANCO, yaxis_range=[0,380e9], hovermode="closest")
# fig.update_yaxes(showticklabels=False)
# fig.update_traces(hovertemplate = "<b>%{x}</b> = %{text}")

# fig.add_annotation(text='Fonte dos dados: <a href="https://sidra.ibge.gov.br/pesquisa/pib-munic/tabelas">Produto Interno Bruto | IBGE</a>',
#                    align="left", xref="paper", yref = "paper", x=1, y=-0.2, showarrow=False)




# anos = [x for x in range(2010, 2021)]
# rio = df_pib.query("sigla_uf == 'RJ' and ano == @anos")[["ano", "pib"]]
# rio = rio.reset_index(drop=True)

# rio["variacao_pib"] = rio["pib"].diff().fillna(rio["pib"]).astype("int64")
# rio["Medidas"] = ["absolute"] + ["relative"] * 10

# atualizacao = pd.Series({'ano': 'Total',
#                          'pib': rio["pib"].values[-1],
#                          'variacao_pib': rio["pib"].values[-1],
#                          'Medidas': "total"}).to_frame().T

# rio["variacao_pib_texto"] = (rio["variacao_pib"]/1e9).map('R$ {:,.2f} Bi'.format)
# rio.rename(columns = {"ano":"Ano", "variacao_pib": "Variação do PIB", "variacao_pib_texto":
#                       "Variação do PIB (em texto)"}, inplace=True)

# rio = pd.concat([rio, atualizacao], axis = 0, ignore_index=True)
# rio = rio.drop(columns=["pib"])


# fig = go.Figure(
#                 go.Waterfall(name = "", orientation = "v", measure = rio["Medidas"],
#                              y = rio["Variação do PIB"], text = rio["Variação do PIB (em texto)"],
#                              textposition = "outside",
#                              connector_line = dict(color = CINZA3),
#                              totals_marker = dict(color = AZUL3),
#                              increasing_marker = dict(color = VERDE1),
#                              decreasing_marker = dict(color = VERMELHO1)
#                              )
#                 )

# fig.update_layout(width=1300, height=600, font_family = 'DejaVu Sans', font_size=15,
#                   font_color= CINZA2, title_font_color= CINZA1, title_font_size=24,
#                   title_text='Variação do Produto Interno Bruto (PIB) do Rio de Janeiro' +
#                              '<br><sup size=1 style="color:#555655">De 2010 a 2020 (em bilhões de reais)</sup>',
#                   plot_bgcolor= BRANCO, yaxis_range=[0,850e9])
# fig.update_yaxes(showticklabels=False)
# fig.update_xaxes(tickmode='array', tickvals=np.arange(0,12), ticktext=rio["Ano"])
# fig.update_traces(hovertemplate = "<b>%{x}</b> = %{text}")




# anos = [x for x in range(2010, 2021, 5)]
# pib_sul = df_pib.query("regiao == 'Sul' and ano == @anos")[["ano", "sigla_uf", "pib"]]
# pib_sul["pib"] = (pib_sul["pib"] / 1e9).round(2)
# pib_sul = pib_sul.reset_index(drop=True)

# pib_sul_cross = pd.crosstab(index = pib_sul['ano'], 
#                  columns = pib_sul['sigla_uf'], 
#                  values = pib_sul['pib'], 
#                  aggfunc = "sum", 
#                  normalize = "index")


# fig, axs =plt.subplots(1, 2, figsize=(16,6))
# sns.set_theme(style="white")

# cores = [AZUL6, VERDE3, VERMELHO2]

# fig.suptitle('Distribuição do PIB na região Sul do Brasil por quinquênio (2010 - 2020)',
#              fontsize=18, color=CINZA1, ha = 'right', x = 0.66, y = 1.05)

# sns.barplot(data = pib_sul, x = "ano", y = "pib", hue = "sigla_uf", hue_order = ["PR", "RS", "SC"],
#              ax = axs[0], palette = cores)

# pib_sul_cross.plot(kind="bar", stacked = True, color = cores, ax = axs[1])

# axs[0].legend().remove()
# axs[0].yaxis.grid(linestyle='--', linewidth=1)

# axs[1].legend(bbox_to_anchor=(-0.005, 1), title='Estado', title_fontsize  = 12, fontsize = 12)

# # Adicionando os valores dentro da coluna
# for container in axs[1].containers:
#     labels = [f'{valor.get_height()*100:.0f}%' for valor in container]
#     axs[1].bar_label(container, label_type='center', labels = labels, size = 11, color = CINZA3, fontweight = "bold")




# df_va_separado = df_pib.query("ano == 2020")[["regiao", "va_servicos", "va_industria", "va_adespss", "va_agropecuaria"]]
# df_va_separado = df_va_separado.reset_index(drop=True)
# df_va_separado = df_va_separado.groupby("regiao").agg("sum")
# df_va_separado = df_va_separado.div(df_va_separado.sum(axis=1), axis=0)
# df_va_separado = df_va_separado.sort_values(by="va_servicos", axis=0)


# def grafico_va():
 
#   fig, ax = plt.subplots(figsize=(10,7))

#   cores = [AZUL3, LARANJA1, CINZA5, VERDE3]

#   df_va_separado.plot(kind="barh", stacked=True, color = cores, ax=ax)

    
#   plt.suptitle('Valores adicionados de bens e serviços do PIB brasileiro em 2020', 
#                size=18, color=CINZA1, ha = 'right', x = 0.8, y = 1.01)
#   plt.title('Em distribuição dos setores por região (%)\n', fontsize=14, color=CINZA3, pad = 15, ha = "right", x = 0.35)
#   ax.legend(bbox_to_anchor=(1, 1), bbox_transform=ax.transAxes, fontsize = 10, loc='upper left', )
#   ax.set_ylabel('')
#   ax.set_xticklabels([])
#   ax.yaxis.set_tick_params(labelsize=14, color = CINZA2)
#   ax.set_frame_on(False)

#   # Valores das barras
#   for container in ax.containers:
#       labels = [f'{valor.get_width()*100:.0f}%' for valor in container]
#       ax.bar_label(container, label_type='center', labels = labels, size = 10, color = CINZA2, fontweight='bold')

#   return ax, cores

# ax, cores = grafico_va()


 

# df_agro = df_pib.copy()
# df_agro = df_agro[["regiao", "ano", "va_agropecuaria"]]
# df_agro = pd.crosstab(index = df_agro['ano'], columns = df_agro['regiao'],
#                        values = df_agro['va_agropecuaria'], aggfunc="sum")
# df_agro = (df_agro / 1e9).round(2)


# fig, ax = plt.subplots(figsize=(14,7))

# cores = [VERDE3, VERMELHO2, AZUL3, LARANJA1, CINZA4]

# df_agro.plot(kind="area", stacked=True, color = cores, ax = ax, xticks = range(2002, 2021, 2))

# ax.set_title('PIB relativo à agropecuária nas regiões do Brasil', fontsize = 18, color = CINZA1, loc='left')
# ax.text(0.29, 0.98, "De 2002 a 2020 (em bilhões de reais)", transform=ax.transAxes, color= CINZA3, 
#         fontsize=12, ha='right', va='center')
# ax.set_ylabel('')
# ax.xaxis.set_tick_params(labelsize=14, color = CINZA2)
# ax.legend().remove()
# ax.set_frame_on(False)
# reg = list(reversed(df_agro.columns))
# cor = list(reversed(cores))
# for i in range(len(reg)):
#   ax.text(0.97, (0.67 - i/7), f'{reg[i]}', fontsize=14, color = cor[i], transform=ax.transAxes)

# plt.ylim(0, 500)
# ax.get_yaxis().set_visible(False)
# ax.tick_params(axis='both', which='both', length=0)

# agregado_ano = list(df_agro.sum(axis=1).round(2))
# for i in range(0, len(df_agro.index), 4):
#   ax.text(x = df_agro.index[i], y = agregado_ano[i] + 20, s = f"{agregado_ano[i]} Bi", 
#           color = CINZA3, weight = "bold", fontsize = 10, ha="center")
# ax.text(x = df_agro.index[-1], y = agregado_ano[-1] + 20, s = f"{agregado_ano[-1]} Bi", 
#         color = CINZA3, weight = "bold", fontsize = 10, ha="center")

