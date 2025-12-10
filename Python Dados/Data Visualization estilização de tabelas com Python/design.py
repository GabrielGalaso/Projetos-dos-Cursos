import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('relatorio_vendas.csv')

df['data_pedido'] = pd.to_datetime(df['data_pedido'])

df_cliente_vendas = df.groupby(['nome_cliente'])['vendas'].sum().nlargest(10).copy()
df_cliente_vendas = df_cliente_vendas.reset_index()
df_cliente_vendas.columns = ['Clientes', 'Vendas']
df_cliente_vendas['Ranque'] = df_cliente_vendas.index + 1
df_cliente_vendas.set_index('Ranque', inplace=True)

s = df_cliente_vendas.style
s.format({'Vendas': 'R$ {:,.2f}'})


df_venda_lucro = df.groupby(['tipo_produto'])[['vendas', 'lucro']].sum()

df_venda_lucro.index.name = "Tipo Produto"

estilo_produto = df_venda_lucro.style

estilo_produto.format('R$ {:.2f}').background_gradient(cmap='Greens')

cabecalho = {
    'selector':'th' ,
        'props':
        'font-weight: bold; '
        'font-family: Arial; '
        'text-align: center; '
        'text-transform: capitalize;'
}
estilo_produto.set_table_styles([cabecalho], overwrite=False) 



df_regiao = pd.DataFrame(df['regiao'].value_counts())
df_regiao.columns = ['Nº pedidos']
df_regiao.index.name = 'Regiao'
porcentagem = df_regiao['Nº pedidos'].to_numpy()

porcentagem = 100 * porcentagem / porcentagem.sum()

df_regiao['Porcentagem regiao'] = porcentagem

estilo_regiao = df_regiao.style

cabecalho = {
    'selector': 'th',
    'props': 
    'font-weight: bold; '
    'font-family: Arial; '
    'text-align: right; '
    'background-color: white'
}
celulas = {
    'selector': 'td',
    'props': 
    'background-color: white;'
}

estilo_regiao.set_table_styles([cabecalho,celulas])

estilo_regiao.format({'Porcentagem regiao':'{:.2f} %'})\
             .bar(subset='Porcentagem regiao', vmin=0, vmax=100.0, color='#9CD33B')



df_meses = df.copy()
df_meses = df_meses.sort_values('data_pedido')

df_meses['meses'] = df_meses['data_pedido'].dt.strftime('%Y - %b')

df_meses.reset_index(drop=True)
#tabela dinamica
vendas_mensais = df_meses.pivot_table(index='departamento', columns='meses',
 values='quantidade', aggfunc='sum', sort=False)

estilo_mensal = vendas_mensais.style
#fixando
estilo_mensal.set_sticky(axis = 'index')

colunas = {
    'selector': '.col_heading',
    'props': 'font-weight: normal; font-family: Arial'
}
tabelas = {
    'selector': 'td,th',
    'props': 'text-align: left;'
}
index = {
    'selector': '.index_name',
    'props': 'font-weight: bold; font-family: Arial; text-align: right;'
}
estilo_mensal.set_table_styles([colunas,tabelas,index],overwrite=False)



df_cliente = df.pivot_table(index = 'segmento_cliente', columns = 'modo_envio', values = 'vendas', aggfunc = 'sum')
df_cliente['Total'] = df_cliente.sum(axis=1)
df_cliente.loc['Total'] = df_cliente.sum()
compra_cliente = df_cliente.style.format('{:,.2f}')
tabela = {
    'selector': 'td,th:not(.index_name)', 
    'props': 'font-weight: normal; font-family: Arial; text-align: center; background-color: white'
}
index = {
    'selector': '.index_name',
    'props': 'font-weight: normal; text-align: rigth; font-style: italic; color: #696969'
}
compra_cliente.set_table_styles([tabela,index])
compra_cliente.set_table_styles({
    'Total': [{ 
        'selector': 'th',
        'props': 'border-top: 1px solid #181818 '
    },
    { 
        'selector': 'td',
        'props': 'border-top: 1px solid #181818 '
    }],
    'B2B': [{ 
        'selector': 'th',
        'props': 'border-top: 1px solid #181818 '
    },
    { 
        'selector': 'td',
        'props': 'border-top: 1px solid #181818 '
    }]
}, overwrite = False, axis=1)

compra_cliente.set_table_styles({
    'Total': [{
        'selector': '.true',
        'props': 'background-color: #D8D8D8'
    }]
}, overwrite=False, axis=0)

cores_coluna = pd.DataFrame(['false', 'tr  ue', 'false'], index= df_cliente['Total'].index, columns=['Total'])
compra_cliente.set_td_classes(cores_coluna)

compra_cliente