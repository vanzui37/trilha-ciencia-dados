#Processo de EDA = importação de dados, compreender o quadro geral, preparação dos dados, compreensão das variaveis, estudo das relaçoes entre as variaveis, debate sobre resultados.

import pandas as pd
import numpy as np
import seaborn as sns   

df=pd.read_csv("dados.csv")

# print(df.head()) # Exibe as primeiras linhas do DataFrame para ter uma visão geral dos dados.
# print(df.info()) # Exibe informações sobre o DataFrame, como o número de entradas, o número de colunas, os tipos de dados e a quantidade de valores não nulos em cada coluna.
# print(df.describe()) # Exibe estatísticas descritivas para as colunas numéricas do


# print(df.dtypes)    
# print(df[df['year'] == 2017]) # Exibe as primeiras linhas do DataFrame onde a coluna 'year' é igual a 2017.
# print(df[df['year'] == 2017].describe()) # Exibe estatísticas descrit ivas para as colunas numéricas do DataFrame onde a coluna 'year' é igual a 2017.     

duplicados = df.duplicated() # Verifica se há linhas duplicadas no DataFrame e retorna uma série booleana indicando quais linhas são duplicadas.
print(duplicados) # Exibe a série booleana indicando quais linhas são duplicadas.
print(df[duplicados]) # Exibe as linhas do DataFrame que são duplicadas.

print(len(df)) # Exibe o número total de linhas no DataFrame antes de remover os duplicados.
df.drop_duplicates(keep='last', inplace=True) # Remove as linhas duplicadas do DataFrame, mantendo a última ocorrência de cada linha duplicada e modificando o DataFrame original.
print(len(df)) # Exibe o número total de linhas no DataFrame após remover os duplicados.

print(f"Linhas com valores nulos antes da limpeza: {df.isnull().sum().sum()}")
df.dropna(inplace=True)
print(f"Linhas com valores nulos após a limpeza: {df.isnull().sum().sum()}")
print(f"Total de linhas após remover duplicados e nulos: {len(df)}")

print(df)

df = df.rename(columns={'country': 'pais', 'year': 'ano', 'suicides_no': 'suicidios', 'population': 'populacao'})
print(df.head(5)) # Exibe as primeiras linhas do DataFrame para verificar as alterações feitas nos nomes das colunas.

sorted_df = df.sort_values(by='ano') # Ordena o DataFrame com base na coluna 'ano' em ordem crescente.
print(sorted_df.head(5)) # Exibe as primeiras linhas do DataFrame ordenado para verificar a ordenação.

# Agrupa os dados por país e calcula estatísticas de suicídios
grouped_by_country = df.groupby('pais')['suicidios'].agg(['sum', 'mean', 'count'])
print(grouped_by_country)

# Agrupa por ano e país
grouped_by_year_country = df.groupby(['ano', 'pais'])['suicidios'].sum()
print(grouped_by_year_country)








