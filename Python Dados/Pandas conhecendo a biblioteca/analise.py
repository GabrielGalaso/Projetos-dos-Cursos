import pandas as pd 
import matplotlib.pyplot as plt

url = 'https://raw.githubusercontent.com/alura-cursos/pandas-conhecendo-a-biblioteca/main/base-de-dados/aluguel.csv'

dados = pd.read_csv(url, sep=';')





df_preco_tipo = dados.groupby('Tipo')[['Valor']].mean().sort_values('Valor')


imoveis_comerciais = ['Conjunto Comercial/Sala', 
                      'Prédio Inteiro', 'Loja/Salão', 
                      'Galpão/Depósito/Armazém', 
                      'Casa Comercial', 'Terreno Padrão',
                      'Loja Shopping/ Ct Comercial',
                      'Box/Garagem', 'Chácara',
                      'Loteamento/Condomínio', 'Sítio',
                      'Pousada/Chalé', 'Hotel', 'Indústria']
                                            
df = dados.query('@imoveis_comerciais not in Tipo')

df = df.fillna(0)


registro_a_remover = df.query('Valor == 0 | Condominio == 0').index

df.drop(registro_a_remover, axis=0, inplace=True) 

df.drop('Tipo', axis=1, inplace=True)


selecao1 = df['Quartos'] == 1

selecao2 = df['Valor'] < 1200

selecao_final = (selecao1) & (selecao2)

selecao = (df['Quartos'] >= 2) & (df['Valor'] < 3000) & (df['Area'] > 70)


df.to_csv('dados_apartamentos.csv', index=False, sep=';')

dados = pd.read_csv('dados_apartamentos.csv', sep=';')

