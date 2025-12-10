import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

sns.set_theme()


df = pd.read_csv('imigrantes_canada.csv')

df.set_index('País', inplace=True)

top_10 = df.sort_values('Total', ascending=False).head(10)

anos = list(map(str, range(1980, 2014)))

brasil = df.loc['Brasil', anos]

brasil_dict = {'ano': brasil.index.tolist(), 'imigrantes': brasil.values.tolist()}

dados_brasil = pd.DataFrame(brasil_dict)

fig, ax = plt.subplots(figsize=(8, 4))

ax = sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h')

ax.set_title('Países com maior imigração para o Canadá\n1980 a 2013', loc='left', fontsize=16)
ax.set_xlabel('Número de imigrantes', fontsize=14)
ax.set_ylabel('', fontsize=14)

def gerar_grafico_paleta(palette):
    fig, ax = plt.subplots(figsize=(8,4))
    ax = sns.barplot(data=top_10, y=top_10.index, x='Total', orient='h', palette=palette)
    ax.set_title('Países com maior imigração para o Canadá\n1980 a 2013', loc='left', fontsize=18)
    ax.set_xlabel('Número de imigrantes', fontsize=14)
    ax.set_ylabel('')
    plt.show()

#print(gerar_grafico_paleta('rocket'))

america_sul = df.query('Região == "América do Sul"')

df_america_sul_clean = america_sul.drop(['Continente', 'Região', 'Total'], axis=1)
america_sul_final = df_america_sul_clean.T

fig = px.line(america_sul_final, x=america_sul_final.index, y=america_sul_final.columns, color='País', 
              title='Imigração dos países da América do Sul para o Canadá de 1980 a 2013')

fig.update_layout(
    width=1000, height=500, 
    xaxis={'tickangle': -45},
    font_family='Arial',
    font_size=14,
    font_color='grey',
    title_font_color='black',
    title_font_size=22,
    xaxis_title='Ano',
    yaxis_title='Número de imigrantes')


fig.write_html('imigracao_america_sul.html')