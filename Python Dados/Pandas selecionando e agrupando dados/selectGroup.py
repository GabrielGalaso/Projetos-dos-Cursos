import pandas as pd
from matplotlib import pyplot as plot

emissoes_gases = pd.read_excel('1-SEEG10_GERAL-BR_UF_2022.10.27-FINAL-SITE.xlsx', sheet_name = 'GEE Estados')

colunas_info = list(emissoes_gases.loc[:,'Nível 1 - Setor':'Produto'].columns)

colunas_emissoes = list(emissoes_gases.loc[:, 1970:2021].columns)

emissoes_por_ano = emissoes_gases.melt(id_vars=colunas_info, value_vars= colunas_emissoes, var_name= 'Ano', value_name='Emissão')

gases_co2 = emissoes_por_ano.groupby('Gás').get_group('CO2 (t)')

emissoes_por_gas = emissoes_por_ano.groupby('Gás')[['Emissão']].sum().sort_values('Emissão', ascending=False)

f'A emissão de CO2 corresponde a {float((emissoes_por_gas.iloc[0:9].sum()/emissoes_por_gas.sum()).iloc[0])*100:.2f}% de emissão total de gases no Brasil de 1970 a 2021'


gas_por_setor = emissoes_por_ano.groupby(['Gás', 'Nível 1 - Setor'])[['Emissão']].sum()

gas_por_setor.xs(('CO2 (t)', 'Mudança de Uso da Terra e Floresta'), level = [0,1])


valores_max = gas_por_setor.groupby(level = 0).max().values

tabela_sumarizada = gas_por_setor.groupby(level = 0).idxmax()

tabela_sumarizada.insert(1, 'Quantidade de emissão',valores_max)

