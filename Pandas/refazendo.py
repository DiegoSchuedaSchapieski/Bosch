import pandas as pd
import warnings

warnings.filterwarnings('ignore')
titanic = pd.read_csv("titanic.csv")

#Exercicio 1
pessoas = titanic.groupby("Sex").count() # ele vai agrupar os conteúdos da tabela 'sex' e apartir dela vai nos informar os valores das demais tabelas, utilizando os valores da coluna sex, como referencia
pessoas['vivos'] = titanic.groupby(titanic.Sex[titanic['Survived'] == 1])['Survived'].count() # nesse caso, estamos fazendo uma coluna nova, pessosas é a tabela e vivos vai ser o nome da atividade usamos o groupby para agrupar, o próximo é a tabela que desejamos agrupar e por fim, a última tabela é onde será inserida o filtro
#print(pessoas['vivos']) Quando queremos printar, daí refenciamos o dataframe e depois a coluna utilizando o []

# pessoas['mortos'] = titanic.groupby(titanic.Sex[titanic['Survived'] == 0])['Survived'].count()

#pessoas['media_idade'] = titanic.groupby('Sex')['Age'].mean()
#Aqui estamos utilizando o groupby para agrupar a coluna sex, utlizamos a coluna Age como filtro e o mean() serve para descobrirmos a média

# #print(pessoas[['vivos','mortos','media_idade']])
#quando queremos referenciar mais de uma coluna, colocamos entre[[]]
# #Exercicio 2

# train = pd.read_csv("train.csv")

# homens = (train.Sex[train['Sex'] == "male"].count() / len(train)) * 100
#Aqui criamos o homem, estamos referenciando a coluna Sex e aplicando o filtro utilizando a mesma, no caso filtrando tudo que seja diferente de male, após isso, fazemos um count, para contar todos que atendem ela e dividimos pelo numero total de linhas ultilizando o len(train), a diferença de len e count é que o Len conta tudo, já o count, conta apartir do filtro e multiplicamos por 100 para saber a porcentagem
# mulheres = (train.Sex[train['Sex'] == "female"].count() / len(train)) * 100
# #print(f"Homens no titanic {homens:.2f}")
# #print(f"mulheres no titanic {mulheres:.2f}")

# #Exercicio 3

cats = pd.read_csv("cat_breeds_clean.csv", sep=";")

# angora = cats.Breed[cats['Breed'] == "Angora"].count()

# Europa = cats.Country[(cats['Country']== "France") | (cats['Country'] == "UK") | (cats['Country'] == "Germany")].count()
# aqui estamos aplicando como vimos anteriormente, utilizamos a Country como referncia e ele mesma como filtro, mas nesse caso usamos o || que é igual ao or
# Ruivos = cats.Country[(cats['Fur_colour_dominant'] == 'red/cream')].count()
razao = (cats['Body_length']) / (cats['Weight'])
print(razao)
# aqui usamo duas tabelas e dividimos elas
# print(razao)
