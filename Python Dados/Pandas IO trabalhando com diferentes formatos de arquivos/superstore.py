import pandas as pd

url = 'https://github.com/alura-cursos/Pandas/blob/main/emissoes_CO2.xlsx?raw=True'

dados_co2 = pd.read_excel(url)

percapita = pd.read_excel(url, sheet_name='emissoes_percapita')

fontes = pd.read_excel(url, sheet_name='fontes')

intervalo = pd.read_excel(url, sheet_name='emissoes_C02', usecols='A:D', nrows=10)

percapita.to_excel('co2_percapita.xlsx', index=False)



