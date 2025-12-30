import pandas as pd
from sqlalchemy import create_engine

USUARIO = "postgres"
SENHA = "!jS17ahTV"
HOST = "localhost"
PORTA = "5432"
BANCO = "projeto_operacional"

engine = create_engine(f"postgresql+psycopg2://{USUARIO}:{SENHA}@{HOST}:{PORTA}/{BANCO}")

df = pd.read_csv("demandas_tratadas_v2.csv", encoding="cp1252", sep=",")

df.columns = df.columns.str.strip()

df.to_sql("demandas_operacionais", engine, if_exists="append", index=False)

print("Dados carregados no PostgreeSQL com sucesso")
print(len(df))