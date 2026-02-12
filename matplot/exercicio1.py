import matplotlib.pyplot as plt
import pandas as pd
#gráfico na Vertical
df = pd.read_csv('respiradores.csv')
#x=df.MES
altura=df.TOTAL 
#plt.bar(x,altura, 1.0, align= "center", edgecolor = "black")
plt.title("Compra de respiradores por mês")
#plt.xticks(rotation = 90)
#plt.yticks(rotation = 45)
#plt.show()
#help(plt.bar)

#estado = df.sum()[1: -1]
#print(estado)
#gráfico na vertical
#x = df.columns[1:-1]
#plt.bar(x,estado, color='blue', zorder=3)
#plt.xticks(rotation = "vertical")
#plt.grid(zorder=0)
#plt.show()



# plt.plot(df.MES,df.PARANA)
# plt.xticks(rotation=45)
# plt.grid(linestyle='dashed')
# plt.title("Compra de respiradores por mês do paraná")
# plt.show()

# plt.plot(df.MES,df.PARANA, color = 'purple', marker='x', linewidth = 3, markersize = 10)
# plt.xticks(rotation=45)
# plt.grid(linestyle='dashed')
# plt.title("Compra de respiradores por mês do paraná")
# plt.show()

# plt.plot(df.MES, df.PARANA,marker ='o', label ='Paraná')
# plt.plot(df.MES, df['SÃO PAULO'], marker= '', label='São Paulo')
# plt.plot(df.MES, df['SANTA CATARINA'], marker='o', label='Santa Catarina')
# plt.legend()
# plt.xticks(rotation=45)
# plt.grid(linestyle='dashed')
# plt.show()

netflix = pd.read_csv("netflix_titles.csv")
netflix=netflix.dropna()

novo = netflix[((netflix["release_year"] >=2015) & (netflix["release_year"] <=2020) & (netflix["country"]=="United States"))]
novo = novo.groupby("release_year")["release_year"].count().to_frame("quantidade")
x = novo.index.tolist()

print(novo)

brasil = netflix[netflix["country"] == "Brazil"]
brasil.drop(brasil[brasil['type'] == 'TV Show'].index, inplace=True)
brasil["time"]=brasil["duration"].str[:-4]
brasil["time"]=brasil["time"].astype(int)
huehuebr=brasil.sort_values(by="time",ascending=False).head(5)

fig