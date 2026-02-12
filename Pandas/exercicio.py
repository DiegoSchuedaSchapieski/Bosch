import pandas as pd
import warnings

warnings.filterwarnings('ignore')
titanic = pd.read_csv("titanic1aula.csv")
pessoa = titanic.groupby("Sex").count()

pessoa['media'] = titanic.groupby(titanic.Sex)['Age'].mean()
pessoa['Vivos'] = titanic.groupby(titanic.Sex[titanic['Survived'] == 1])['Survived'].count() 
pessoa['Mortos'] = titanic.groupby(titanic.Sex[titanic['Survived'] == 0])['Survived'].count() 
#print(pessoa[['media','Vivos','Mortos']])

train = pd.read_csv("train.csv")
Homem = (train.Sex[train["Sex"] == "male"].count() / len(train)) * 100
Mulher = (train.Sex[train["Sex"] == "female"].count() / len(train)) * 100
#print(Homem, Mulher)

gatos = pd.read_csv("cat_breeds_clean.csv",sep=";")
Angora = gatos.Breed[gatos['Breed'] == 'Angora']
Angora = gatos.Breed[gatos['Breed'] == 'Angora'].count()
Euro = gatos.Country[(gatos['Country'] == 'UK') | (gatos['Country'] == 'France') | (gatos['Country'] == 'Germany')].count()
ruivos = gatos.Country[gatos['Fur_colour_dominant'] == "red/cream"].drop_duplicates()
razao = gatos.Body_length[gatos['Age_in_months'] > 6] / gatos.Weight[gatos['Age_in_months'] > 6]
Machos = gatos.loc[(gatos['Gender'] == "male"),['Breed','Age_in_months','Weight','Gender']]
soneca = (gatos.Sleep_time_hours[gatos['Breed'] == 'Ragdoll'] / 24 * 100)
comprimento = gatos.Body_length[gatos['Body_length']].sum()
sonequinha = gatos.Sleep_time_hours[gatos['Sleep_time_hours']].mean()
pesos = gatos.Weight[(gatos['Age_in_months'] >= 3) & (gatos['Age_in_months'] <= 12)].sum()
#razin = (gatos.Body_length((gatos['Country'] == 'EUA') | (gatos['Country'] == 'Canada')) & ((gatos['Fur_colour_dominant'] == 'white') | (gatos['Fur_colour_dominant'] == 'black')) / gatos.Age((gatos['Country'] == 'EUA') | (gatos['Country'] == 'Canada')) & ((gatos['Fur_colour_dominant'] == 'white') | (gatos['Fur_colour_dominant'] == 'black'))).mean()

terreno = pd.read_csv("dados.csv", encoding="latin1")

filtro = terreno[(terreno['quartos'] == 3) & (terreno['bairro'] == 'Tijuca') & (terreno['area'] >= 130)]


#print(filtro.min())

master = pd.read_csv("master.csv")
master["year"] = master["country-year"].str[:4]
master["country"] = master["country-year"].str[-4:]

master = master.drop(columns="HDI for year")

#print(master[(master["country"] == "Brazil") & (master["year"] == '1987') & (master["sex"] == "female") & (master["generation"] == "Boomers")])

gorjeta = pd.read_csv("tips.csv",sep=";")

gorjeta["gorjetas"] = round(gorjeta["tip"] / gorjeta["total_bill"] * 100, 2) 
#print(gorjeta["gorjetas"])
gorjeta["media_gorjeta"] = gorjeta["tip"].mean()
sexgorjetas = gorjeta.groupby('sex')['tip'].mean()
#print(gorjeta["gorjetas"].max())
#print(gorjeta["gorjetas"].count())
def genero_gorjetas(linha):
     if linha['sex'] == 'Male':
         if linha['tip'] < sexgorjetas[1]:
             return 'mal pagador'
         else:
             return 'bom pagador'
     elif linha['sex'] == 'Female':
         if linha['tip'] < sexgorjetas[0]:
             return 'mal pagador'
         else:
             return 'bom pagador'
         
nova_coluna = gorjeta.apply(genero_gorjetas, axis=1)
# maos_de_vaca = gorjeta.groupby(gorjeta.day[gorjeta["classificacao"] == "Mão de Vaca"]).count()
gorjeta['classificacao'] = nova_coluna

pior_dia = gorjeta.groupby(gorjeta.day[gorjeta['classificacao'] == 'mal pagador']).count()
print(pior_dia)

fum = gorjeta.groupby('classificacao')['smoker'].count()
print(fum)

especifico = gorjeta[(gorjeta['servings'] > 3) & (gorjeta['smoker'] == 'No') & (gorjeta['time'] == 'Dinner') & (gorjeta['day'] == 'Sat')]['tip'].mean()


print(especifico) 