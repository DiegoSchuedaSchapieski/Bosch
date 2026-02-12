import pandas as pd
car = pd.read_csv("Cars93_miss.csv")
#print(car.head())

colunas = car.loc[:,['Manufacturer','Make','Price','MPG.city','Type','Passengers']].dropna()
colunas = colunas[colunas["Passengers"]==5]
colunas = colunas.sort_values(by="MPG.city", ascending=False).head(10)
colunas = colunas.sort_values(by="Price").head(5)
print(colunas.head(5))