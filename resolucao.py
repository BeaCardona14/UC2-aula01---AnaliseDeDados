import pandas as pd

#DataFrame lendo planilhas do Excel 
df = pd.read_excel('base_invest.xlsx') #Lê a planilha da pasta

print(df.head())

#Abrir abas de planilhas do Excel diferentes 
df_transacoes =  pd.read_excel('base_invest.xlsx', sheet_name= 'Transacoes')

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

print(df_transacoes.head())
print(df_ativo.head())

#Perguntas de Análise:
#Quais são as máximas e mínimas de operação de compra e venda das transações?
#Qual CNPJ tem ativo de maior valor?
#Qual valor total em transações de cada participante?

#Pergunta 1 (Maxima e minimo) 
#Filtrar o dataframe pela coluna 'operação'
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

# 2. Encontrar o preço máximo e mínimo em cada 'operacao'
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()