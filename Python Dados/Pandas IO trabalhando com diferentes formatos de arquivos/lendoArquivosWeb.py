import pandas as pd

dados_html = pd.read_html('dados/filmes_wikipedia.html')

top_filmes = dados_html[1]

top_filmes.to_csv('top_filmes.csv',index=False)
