import pandas as pd

#DataFrame lendo planilhas do Excel 
df = pd.read_excel('base_invest.xlsx') #Lê a planilha da pasta

#print(df.head())

#Abrir abas de planilhas do Excel diferentes 
df_transacoes =  pd.read_excel('base_invest.xlsx', sheet_name= 'Transacoes')

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

# print(df_transacoes.head())
# print(df_ativo.head())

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


#print(" Responda a pergunta 2")
#print(max_compra_preco)
#print(min_compra_preco)
#print(max_venda_preco)
#print(min_venda_preco)

#3. Calcular o  valor total de cada transação ( Quantidade * Preço)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

#Agrupar por 'id_ativo' e somar  o valor 'valor_total'utilizando o groupby()
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

#Encontrar o 'id_ativo'com o maior valor total utilizando (.idxmax())
id_ativo_maior_valor = valor_por_ativo.idxmax()
# print("Resposta da primeira parte da pergunta 2:")
# print(id_ativo_maior_valor)


#3.2. Pergunta 2(agora ppelo CNPJ) 
#Filtrar df_ativo pelo id campeão

cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]

#print("Resposta parcial da pergunta 2: CNPJ")
#print(cnpj_maior_valor)

#Use o .groupyby() em 'id_participante' e depois .sum() na couna 'valor_total':
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
#print("Resposta do valor por participante: ")
#print(valor_por_participante)
