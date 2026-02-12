import pandas as pd

titanic = pd.read_csv("titanic.csv")
titanic.dropna()

titanic = titanic[titanic["Sex"] == "female"]
titanic = titanic[titanic["Age"] == 29]
titanic = titanic[titanic["Pclass"] == 2]
titanic = titanic[titanic["Embarked"] == "S"]
titanic = titanic[titanic["Survived"] == 1]

print(titanic.head(5))

for i in titanic.index:
    if "Anne" in titanic.loc[i,"Name"]:
        viva = titanic.loc[i,"Name"]
        print(f"Sua estimada amada {viva} está vivaaa")
        break
    else:
        print("Baixe o tinder")
        
