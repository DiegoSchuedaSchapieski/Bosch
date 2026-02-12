import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
df = pd.read_csv('gols_pr.csv')

# plt.plot(df.ano[df['clube'] == 'athletico-pr'], df.gols_pro[df['clube'] == 'athletico-pr'], marker='X', label='Athletico')
# plt.plot(df.ano[df['clube'] == 'coritiba'], df.gols_pro[df['clube'] == 'coritiba'], marker='o', label='Coritiba')
# plt.plot(df.ano[df['clube'] == 'parana'], df.gols_pro[df['clube'] == 'parana'],marker='X',label= "Paraná")
# plt.legend()

# plt.grid(linestyle='dashed')
# #plt.show()

# x = np.arange(-20,21,1)

# y1 = x **2
# y2 = x **3

# fig, eixo = plt.subplots(nrows=1, ncols=2, figsize =(10,10))

# eixo[0].plot(x,y1)
# eixo[1].plot(x,y2)
# banco = pd.read_csv("flights.csv")
# plt.plot(banco.year[banco['month'] == 'May'], banco.passengers[banco['month'] =='May'],marker='o',label = 'may')
# plt.legend()
# #plt.xticks(rotation=45)
# plt.grid(linestyle='dashed')
# plt.show()

netflix = pd.read_csv("netflix_titles.csv")
