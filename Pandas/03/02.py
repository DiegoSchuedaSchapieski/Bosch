import pandas as pd
titanic = pd.read_csv("titanic.csv")
titanic['Age'] = titanic['Age'].fillna(titanic['Age'].mean())
#def parentes(linha):
    #return linha["SibSp"] + linha["Parch"]
#
# nova_coluna = titanic.apply(parentes, axis=1) 

def classificacao(linha):
    if linha["Age"] < 12:
        return "Criança"
    elif linha["Age"] >= 12 and linha["Age"] < 18:
        return "Adolecente"
    elif linha["Age"] >= 18  and linha["Age"] < 65:
        return "Adulto"
    else:
        return "idoso"

nova_coluna = titanic.apply(classificacao, axis=1)
titanic["Faixa_etaria"] = nova_coluna
#print(titanic.describe)
#print(titanic.head(20))

#titanic.to_csv("titanic1aula.csv",index=False)
#print("Morreram:")
#print(titanic.Survived[titanic["Survived"] == 0].count())
#print("Envelherecam:")
#print(titanic.Survived[titanic["Survived"] == 1].count())
