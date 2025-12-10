import pandas as pd
import json
import numpy as np
import seaborn as sns



dados_churn = pd.read_json("dataset-telecon.json")

with open("dataset-telecon.json") as f:
    json_bruto = json.load(f)

dados_normalizados = pd.json_normalize(json_bruto)


idx = dados_normalizados[dados_normalizados['conta.cobranca.Total'] == ' '].index

dados_normalizados.loc[idx, "conta.cobranca.Total"] = dados_normalizados.loc[idx, "conta.cobranca.mensal"] * 24

dados_normalizados.loc[idx, "cliente.tempo_servico"] = 24

dados_normalizados['conta.cobranca.Total'] = dados_normalizados['conta.cobranca.Total'].astype(float)

dados_sem_vazio = dados_normalizados[dados_normalizados['Churn'] != ''].copy()

dados_sem_vazio.reset_index()

dados_sem_vazio.reset_index(drop=True, inplace=True)

filtro_duplicadas = dados_sem_vazio.duplicated()

dados_sem_vazio.drop_duplicates(inplace=True)  

filtro = dados_sem_vazio['cliente.tempo_servico'].isna()

dados_sem_vazio['cliente.tempo_servico'].fillna(
    np.ceil(
        dados_sem_vazio['conta.cobranca.Total'] / dados_sem_vazio['conta.cobranca.mensal']
    ), inplace=True
)

colunas_dropar = ['conta.contrato', 'conta.faturamente_eletronico', 'conta.metodo_pagamento']

df_sem_nulo = dados_sem_vazio.dropna(subset=colunas_dropar).copy()

df_sem_nulo.reset_index(drop=True, inplace=True)

Q1 = df_sem_nulo['cliente.tempo_servico'].quantile(.25)
Q3 = df_sem_nulo['cliente.tempo_servico'].quantile(.75)
IQR = Q3 - Q1
limite_inferior = Q1 - 1.5*IQR
limite_superior = Q3 + 1.5*IQR

outliers_index = (df_sem_nulo['cliente.tempo_servico'] < limite_inferior) | (df_sem_nulo['cliente.tempo_servico'] > limite_superior)

df_sem_out = df_sem_nulo.copy()

df_sem_out.loc[outliers_index, 'cliente.tempo_servico'] = np.ceil(
    df_sem_out.loc[outliers_index, 'conta.cobranca.Total'] /
    df_sem_out.loc[outliers_index, 'conta.cobranca.mensal']
)

df_sem_id = df_sem_out.drop('id_cliente', axis=1).copy()

mapeamento = {
    'nao': 0,
    'sim': 1,
    'masculino': 0,
    'feminino': 1
}

colunas = ['telefone.servico_telefone', 'Churn', 'cliente.parceiro', 'cliente.dependentes', 'conta.faturamente_eletronico', 'cliente.genero']

df_sem_id[colunas] = df_sem_id[colunas].replace(mapeamento)
