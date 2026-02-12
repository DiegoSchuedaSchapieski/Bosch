import pandas as pd

titanic = pd.read_csv("titanic.csv")

titanic.head()# ler os 5 primeiros
last = titanic.tail()#ler os 5 ultimos
tipo = (type(titanic))
titanic.shape
testes = titanic["Name"].head()
titanic.index
titanic.columns
titanic.dtypes
filtro = (titanic.dtypes == "int64")
#print(filtro)
colufilt = titanic.dtypes[filtro].index
#print(colufilt)
colunas_filtradas = ['Survived','Pclass']
#print(titanic[colunas_filtradas].head())
todas_menos = titanic.columns[:-1]
titanic.iloc[:-1,:-2] # iloc é pelo indice de colunas e linhas
titanic.loc[:,"Survived"] # pela linha nome
titanic.describe()
titanic.Age.describe()
titanic.describe(include='all')
media = titanic['Age'].mean()
desvio_padrao = titanic['Age'].std()

x=titanic.dropna() # esclue as nulas 
#print(x.isna().head(15))
incluir = titanic["Age"].fillna(titanic["Age"].mean())
#print(incluir.head(15))
primeira_classe = titanic[(titanic["Pclass"] == 1)|(titanic["Pclass"] == 2)]

mulheres = titanic[titanic["Sex"] == "female"]
is_live = ((titanic["Pclass"] == 1) & (titanic["Survived"] == 1)|(titanic["Pclass"] == 3) & (titanic["Survived"] == 0))
print(titanic[is_live].head)
love = ((titanic["Sex"] == "female") & (titanic["Age"] == 29) & (titanic["Pclass"] == 2) & (titanic["Name"] ==) )