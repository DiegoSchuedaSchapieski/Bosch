import pandas as pd
titanic = pd.read_csv("titanic1aula.csv")

def relative(linha):
    
    if linha["SibSp"] >= 1 or linha["Parch"] >= 1:
        return 1
    else:
        return 0    
relatives = titanic.apply(relative, axis=1)
titanic["Parentes"] = relatives

family = titanic.Survived[(titanic["Survived"] == 0) & (titanic["Parentes"] == 1)].count()
print(f"Familia morta {family}")

orfao = titanic.Survived[(titanic["Survived"] == 0) & (titanic["Parentes"] == 0)].count()
print(f"orfao morto {family}")


homem = titanic.Sex[titanic["Sex"] == "male"].count()
print(f"homem: {homem}")


mulher = titanic.Sex[titanic["Sex"] == "female"].count()
print(f"mulher: {mulher}")


homem_vivo = titanic.Sex[(titanic["Sex"] == "male") & (titanic["Survived"] == 0)].count()
print(f"homem_vivo: {homem_vivo}")


mulher_viva = titanic.Sex[(titanic["Sex"] == "female") & (titanic["Survived"] == 0)].count()
print(f"mulher_viva: {mulher_viva}")

crianca = titanic.Faixa_etaria[titanic["Faixa_etaria"] == 'Criança'].count() / len(titanic) * 100
print(f"crianças: {crianca}")
adolecente = titanic.Faixa_etaria[titanic["Faixa_etaria"] == 'Adolecente'].count() / len(titanic) * 100
print(f"adolecente: {adolecente}")
adulto = titanic.Faixa_etaria[titanic["Faixa_etaria"] == 'Adulto'].count() / len(titanic) * 100
print(f"adulto: {adulto}")
idoso = titanic.Faixa_etaria[titanic["Faixa_etaria"] == 'idoso'].count() / len(titanic) * 100
print(f"idoso: {idoso}")

primeira_classe = titanic.Pclass[titanic["Pclass"] == 1].count() 
print(f"primeira_classe: {primeira_classe}")
segunda_classe = titanic.Pclass[titanic["Pclass"] == 2].count() 
print(f"segunda_classe: {segunda_classe}")
terceira_classe = titanic.Pclass[titanic["Pclass"] == 3].count() 
print(f"terceira_classe: {terceira_classe}")
primeira_classe2 = titanic.Pclass[(titanic["Pclass"] == 1) &(titanic["Survived"] == 0)].count() 
print(f"primeira_classe morta: {primeira_classe2}")

segunda_classe2 = titanic.Pclass[(titanic["Pclass"] == 2) & (titanic["Survived"] == 0)].count()
print(f"segunda_classe morta: {segunda_classe2}")

terceira_classe3 = titanic.Pclass[(titanic["Pclass"] == 3) & (titanic["Survived"] == 0)].count()

print(f"terceira_classe: {terceira_classe3}")
