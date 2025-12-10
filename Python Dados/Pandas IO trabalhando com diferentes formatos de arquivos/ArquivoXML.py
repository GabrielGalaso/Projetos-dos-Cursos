import pandas as pd

pd.set_option('display.max_columns', None)

dados_imdb = pd.read_xml('dados/imdb_top_1000.xml')

print(dados_imdb.head(3))