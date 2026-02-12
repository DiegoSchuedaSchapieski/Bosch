import pandas as pd
titanic = pd.read_csv("titanic1aula.csv")

Faixa = titanic.groupby('Faixa_etaria').drop("Nada").count()
total = Faixa["Porcentage"].sum()

for i in range(len(Faixa)):
    Faixa['Porcentagem'].iloc[i] = (f'{(Faixa{"Age"}.iloc[i] / total) * 100:.2f}%')
    
print(Faixa['Survived','Porcentagem'])

