import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates

# Definindo a paleta de cores
AZUL1, AZUL2, AZUL3, AZUL4, AZUL5 = '#03045e', '#0077b6', "#00b4d8", '#90e0ef', '#CDDBF3'
CINZA1, CINZA2, CINZA3, CINZA4, CINZA5 = '#212529', '#495057', '#adb5bd', '#dee2e6', '#f8f9fa'
VERMELHO1, LARANJA1, AMARELO1, VERDE1, VERDE2 = '#e76f51', '#f4a261',	'#e9c46a', '#4c956c', '#2a9d8f'

# Importando o relatório de vendas
vendas = pd.read_csv("relatorio_vendas.csv")

vendas["data_pedido"] = pd.to_datetime(vendas["data_pedido"], format="%Y-%m-%d")
vendas["data_envio"] = pd.to_datetime(vendas["data_envio"], format="%Y-%m-%d") 

# Criando um df com os dados desejados
df_vendas_ano = vendas.copy()
df_vendas_ano = df_vendas_ano[["data_pedido", "vendas"]]


# Gerando uma coluna que represente apenas os anos puxando-os da coluna data pedido
df_vendas_ano["ano"] = df_vendas_ano['data_pedido'].dt.year
df_vendas_ano.drop(labels = "data_pedido", axis = 1, inplace = True)


# Agrupando os dados por ano
df_vendas_ano = df_vendas_ano.groupby(["ano"]).aggregate("sum")

# ================== CRIANDO O GRAFICO =================================================



## Gerando a função para criar o gráfico de colunas

def grafico_vendas(cores: list=[AZUL2]):
  
  # Área do gráfico e tema da visualização
  fig, ax = plt.subplots(figsize=(10,4))
  sns.set_theme(style="white")

  # Gerando o gráfico de colunas 
  ax = sns.barplot(data = df_vendas_ano, y='vendas', x = df_vendas_ano.index, palette = cores)

  # Personalizando o gráfico
  ax.set_title("Vendas das lojas de departamentos\nde 2016 a 2019", loc="left", fontsize=18, color= CINZA1)
  ax.set_xlabel("")
  ax.set_ylabel("")
  ax.xaxis.set_tick_params(labelsize = 14, labelcolor = CINZA2)
  sns.despine(left= True, bottom = True)

  # Escrevendo os valores de cada barra no gráfico
  ax.set_yticklabels([])
  for i, valor in enumerate(df_vendas_ano["vendas"]):
    qtd = f'R$ {valor:,.0f}'.replace(",",".")
    offset = 1e5
    ax.text(i, valor + offset, qtd, color = CINZA2, fontsize =12, ha = "center", va = "center")

  # retornando o eixo 
  return ax

# chamando a função
#ax = grafico_vendas()


# ================================ CRIANDO OUTRO GRAFICO =========================================================

# Criando um df com os dados desejados
df_vendas_reg = vendas.copy()
df_vendas_reg = df_vendas_reg[['data_pedido','regiao', 'vendas']]

# Gerando uma coluna que represente apenas os anos puxando-os da coluna data pedido
df_vendas_reg['ano'] = df_vendas_reg['data_pedido'].dt.year
df_vendas_reg.drop(labels = "data_pedido", axis = 1, inplace = True)

# Criando uma tabela cruzada (crosstab) com os valores de venda de cada ano por região
vendas_reg = pd.crosstab(index = df_vendas_reg["ano"], columns = df_vendas_reg['regiao'], values = 
                        df_vendas_reg['vendas'], aggfunc = "sum")

# Ajustando a tabela em ordem descrescente dos estados que mais executam vendas
vendas_reg = vendas_reg[["Sudeste", "Nordeste", "Centro-Oeste", "Norte", "Sul"]]

## Gerando a função para criar o gráfico de barras

def grafico_vendas_regiao():
  # Definindo as cores do gráfico
  cores = [AZUL2, AZUL3, AZUL4, CINZA3, CINZA4]
  # Gerando o gráfico de colunas empilhadas 
  ax = vendas_reg.plot(kind="bar", stacked=True, figsize=(10,6), color = cores)
  ax.set_title('Vendas das lojas de departamentos por região\nde 2016 a 2019', loc='left', fontsize=12, color = CINZA1)
  ax.set_xlabel('')
  ax.set_ylabel('')
  ax.set_yticklabels([])
  ax.xaxis.set_tick_params(labelsize=14, labelcolor = CINZA2, rotation = 0)
  ax.set_frame_on(False)
  ax.tick_params(axis="both", which="both", length=0)
  ax.text(3.35, 1.1e6, '87%', fontweight='bold', fontsize=20, color=AZUL1)
  ax.text(3.35, 5.5e5,
        'das vendas nas lojas\n'
        'estão concentradas nas regiões\n'
        '$\\bf{Sudeste}$, $\\bf{Nordeste}$ e\n'
        '$\\bf{Centro-Oeste}$ em 2019.',
        fontsize=14,
        linespacing=1.45,
        color=AZUL1)
  ax.legend(bbox_to_anchor=(1,1), reverse = True, title = "Região", title_fontsize = 12, fontsize = 12)
    # Adicionando os valores
  for container in ax.containers:
    labels = [f'R$ {valor.get_height()/1000:,.0f}k'.replace(",",".") for valor in container]
    ax.bar_label(container, label_type="center", labels = labels, size = 10, color = CINZA5, fontweight = "bold")

  fig = ax.get_figure()


ax = grafico_vendas_regiao()
  
# ======================================= OUTRO GRAFICO! ================================================

# Prepara o DataFrame
df_sp = vendas.copy()
df_sp = df_sp.query('estado == "São Paulo"')[["data_pedido", "vendas"]]
df_sp = df_sp.sort_values("data_pedido").reset_index(drop=True)

def grafico_vendas_sp_tri():
    fig, ax = plt.subplots(figsize=(14, 4))

    # Marca apenas os pontos de dezembro
    pontos_a_marcar = [mes == 12 for mes in df_sp["data_pedido"].dt.month]

    # Plot da linha
    ax.plot(df_sp["data_pedido"], df_sp["vendas"],
            lw=3, color=AZUL5, marker="o", markersize=10,
            markerfacecolor=AZUL2, markevery=pontos_a_marcar)

    # Título e subtítulo
    ax.set_title('Vendas por trimestre no estado de São Paulo', fontsize=18, color=CINZA1, loc='left')
    ax.text(0.3, 0.95, "De 2016 a 2019 (em milhares de reais)", transform=ax.transAxes,
            color=CINZA2, fontsize=12, ha='right', va='center')

    # Limpa eixos
    ax.set_xlabel('')
    ax.set_ylabel('')
    ax.set_yticklabels([])
    ax.set_frame_on(False)
    ax.xaxis.set_tick_params(labelsize=14, labelcolor=CINZA2)
    ax.tick_params(axis='both', which='both', length=0)
    plt.ylim(0, 400)

    # Define os rótulos trimestrais no eixo X
    datas_trimestres = df_sp[df_sp["data_pedido"].dt.month.isin([3, 6, 9, 12])]["data_pedido"]
    datas_trimestres = datas_trimestres[:16]  # Apenas 4 anos = 4 trimestres * 4 anos = 16 pontos
    x_labels = ["Mar", "Jun", "Set", "Dez"] * 4

    ax.set_xticks(datas_trimestres)
    ax.set_xticklabels(x_labels, ha="center")

    # Linha do tempo dos anos abaixo dos trimestres
    texto = [16 * " " + str(i) + 16 * " " for i in range(2016, 2020)]
    ax.text(ax.get_xbound()[0] + 35, -80,
            f'|{texto[0]}|{texto[1]}|{texto[2]}|{texto[3]}|',
            fontsize=14, color=CINZA2)

    # Adiciona os rótulos de valor
    ano = 0
    for i, data in enumerate(datas_trimestres[3::4]):  # só os 4º trimestres
        idx = df_sp[df_sp["data_pedido"] == data].index[0]
        y = df_sp.loc[idx, "vendas"]
        ax.text(x=data, y=y + 20, s=f"R$ {int(y)} mil", color=AZUL2, weight="bold", fontsize=10)
        ax.text(x=data + pd.Timedelta(days=160), y=y + 20,
                s=f"(4º Tri {2016 + ano})", color=CINZA2, weight="bold", fontsize=10)
        ano += 1

    return fig

# Chama a função e exibe
fig = grafico_vendas_sp_tri()
plt.show()




