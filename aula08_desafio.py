import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt

#1- Ler a tabela pedidos do vendas_online:

conexao = sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()

valor_array = df_pedidos['valor_total'].to_numpy()

print(type(valor_array), '-> Total:', len(valor_array))

media = np.mean(valor_array)
mediana = np.median(valor_array)
distancia = (media - mediana)/mediana
print(f'Média: R${media:.2f}')
print(f'Mediana: R${mediana:.2f}')
print(f'distancia: R${distancia * 100:.2f}%')

# Como interpretar essa distância ??
if abs(distancia) <= 0.10:
    print("A média é confiável!")
elif abs(distancia) < 0.25:
    print("Influência moderada de valores externos")
else:
    print("Média não confiável! Use a mediana como referência.")

#Histograma 
plt.hist(valor_array, bins=20, color='#008080', edgecolor='white')

plt.title('Distribuição dos Preços dos pedidos')

plt.xlabel('Preço (R$)')

plt.ylabel('Quantidade de Pedidos')

plt.show()