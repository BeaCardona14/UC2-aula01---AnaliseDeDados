import sqlite3
import pandas as pd

#Conectar ao banco de dados(Ou criar automaticamente, se não existir ):
conexao = sqlite3.connect('vendas_online.db')

#Abre e Lê o arquivo CSV:
df = pd.read_csv('vendas_produtos.csv')

#Pega o arquivo CSV lido  armazena na tabela "produtos do bd:"
df.to_sql('produtos', conexao, if_exists='replace', index=False)