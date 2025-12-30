
import os
import pandas as pd
import random
from datetime import datetime, timedelta

# cria a pasta data se não existir
os.makedirs("data", exist_ok=True)

NUM_REGISTROS = 1000

responsaveis = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"]
tipos = ["Implantação", "Suporte", "Manutenção"]
prioridades = ["Baixa", "Média", "Alta"]

dados = []

for _ in range(NUM_REGISTROS):
    data_criacao = datetime.now() - timedelta(days=random.randint(1, 180))
    data_analise = data_criacao + timedelta(hours=random.randint(1, 24))
    data_execucao = data_analise + timedelta(hours=random.randint(2, 72))
    data_conclusao = data_execucao + timedelta(hours=random.randint(1, 48))

    sla = random.choice([24, 48, 72])

    dados.append({
        "data_criacao": data_criacao,
        "data_analise": data_analise,
        "data_execucao": data_execucao,
        "data_conclusao": data_conclusao,
        "status": "Concluída",
        "responsavel": random.choice(responsaveis),
        "tipo_demanda": random.choice(tipos),
        "prioridade": random.choice(prioridades),
        "sla_horas": sla
    })

df = pd.DataFrame(dados)

df.to_csv("data/demandas_simuladas.csv", index=False)

print("Arquivo demandas_simuladas.csv criado com sucesso!")
