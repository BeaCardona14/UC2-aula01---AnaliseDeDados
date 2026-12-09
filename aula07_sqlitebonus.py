import sqlite3
import pandas as pd

conexao = sqlite3.connect('vendas_online.db')

pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace',index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''
SELECT c.nome AS cliente, pr.nome AS produto, p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
'''
df_resultado=pd.read_sql_query(query,conexao)
print(df_resultado.head())
# Saída esperada: 0: Ana Silva | 2024-01-10 | 1250.00

# Clientes vem do banco SQLite | Pedidos vem direto do CSV

df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos  = pd.read_csv('vendas_pedidos.csv')


# Unindo os dois DataFrames pela coluna em comum (id_cliente)
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatório com Merge:")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())

tabelas = """
SELECT
    c.nome AS cliente,
    pr.nome AS produto,
    p.valor_total
FROM pedidos p

JOIN clientes c
    ON p.id_cliente = c.id_cliente

JOIN produtos pr
    ON p.id_produto = pr.id_produto

LIMIT 5;
"""

df_tabelas = pd.read_sql_query(tabelas, conexao)
print("\nRelatório Tabelas (SQLite):")
print(df_tabelas)

# Desafios 1, 2 e 3

query= '''
SELECT 
    c.nome, 
    p.data_pedido, 
    p.valor_total
FROM pedidos p

JOIN clientes c
    ON p.id_cliente = c.id_cliente

WHERE p.valor_total > 1000
ORDER BY p.valor_total DESC;
'''

df_resultado = pd.read_sql_query(query, conexao)

print("\nPedidos acima de R$ 1.000:")
print(df_resultado)

query= '''
SELECT
    c.nome,
    SUM(p.valor_total) AS total_gasto
FROM pedidos p

JOIN clientes c
    ON p.id_cliente = c.id_cliente
GROUP BY c.nome
ORDER BY total_gasto DESC
LIMIT 5;
'''

df_top5 = pd.read_sql_query(query, conexao)

print("\nTop 5 Clientes:")
print(df_top5)

query="""
SELECT
    pr.categoria,
    SUM(p.valor_total) AS faturamento
FROM pedidos p

JOIN produtos pr
    ON p.id_produto = pr.id_produto
GROUP BY pr.categoria
ORDER BY faturamento DESC;
"""

df_categoria = pd.read_sql_query(query, conexao)

print("\nFaturamento por Categoria:")
print(df_categoria)