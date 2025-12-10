import pandas as pd

dados_pacientes = pd.read_json('dados/pacientes_2.json')

df_normalizado = pd.json_normalize(dados_pacientes['Pacientes'])

df_normalizado.to_json('historico_pacientes_normalizado.json')

