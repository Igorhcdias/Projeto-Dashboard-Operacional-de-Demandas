import pandas as pd
import numpy as np

df = pd.read_csv(
    "demandas_simuladas.csv", 
    encoding="utf-8", 
    sep=","
)

colunas_de_data = ['data_criacao', 'data_analise', 'data_execucao', 'data_conclusao']
for col in colunas_de_data:
    df[col] = pd.to_datetime(df[col])

#calcular os tempos em horas

df['tempo_analise_horas'] = (df['data_analise'] - df['data_criacao']).dt.total_seconds() / 3600 #Tempo de analise

df['tempo_execucao_horas'] = (df['data_conclusao'] - df['data_execucao']).dt.total_seconds() / 3600 #Tempo de execucao

df['tempo_total_horas'] = (df['data_conclusao'] - df['data_criacao']).dt.total_seconds() / 3600 #Tepo total

df['sla_cumprido'] = (df['tempo_total_horas'] <= df["sla_horas"]) #verificacao sla

np.random.seed(42)

status_possiveis = ['Aberto', 'Em analise', 'Em andamento', 'Concluido']
probabilidades = [0.15, 0.20, 0.25, 0.40]

df["status"] = np.random.choice(status_possiveis, size=len(df), p=probabilidades)

df.loc[df["status"] != "Concluido", "data_conclusao"] = pd.NaT

df.loc[df["status"].isin(["Aberto", "Em analise"]), "data_execucao"] = pd.NaT

# Garantir que demandas concluídas tenham data_conclusao
mask_concluido = df["status"] == "Concluído"

df.loc[mask_concluido & df["data_conclusao"].isna(), "data_conclusao"] = (
    df.loc[mask_concluido, "data_criacao"]
    + pd.to_timedelta(
        np.random.randint(1, 20, size=mask_concluido.sum()),
        unit="D"
    )
)


df.to_csv("demandas_tratadas_v2.csv", index=False, encoding="latin-1")


print("Arquivo demandas_tratadas.csv criado com sucesso !!")

