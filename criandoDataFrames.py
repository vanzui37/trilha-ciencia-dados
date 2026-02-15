#Preparação de dados - limpeza e transformação
import pandas as pd 

data = {
    'Nome': ['Alice Silva', 'Bob Santos', 'Charlie Costa', 'David Oliveira', 'Eve Pereira'],
    'Endereço': ['Rua A, 123', 'Rua B, 456', 'Rua C, 789', 'Rua D, 101', 'Rua E, 202'],
    'Data de Nascimento': ['1995-03-15', '1992-07-22', '1988-11-30', '1990-05-18', '1993-09-25'],
    'Data de Admissão': ['2020-01-10', '2019-06-15', '2021-03-20', '2020-08-05', '2022-01-12'],
    'Salário': [3500.00, 4200.00, 5000.00, 4800.00, 3800.00],
    'Cargo': ['Analista', 'Gerente', 'Diretor', 'Coordenador', 'Assistente']
}

df = pd.DataFrame(data)
print(df)

print(df['Data de Admissão'])

pd.read_csv('dados.csv')




















# data = {
#     'Nome': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
#     'Idade': [25, 30, 35, 40, 45],
#     'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Curitiba', 'Porto Alegre'] 
# }

# df = pd.DataFrame(data)
# # print(df)

# print(df['Idade']) #acessar a coluna 'Idade' do DataFrame   
# # print(df['Cidade']) #acessar a coluna 'Cidade' do DataFrame

# #acessando uma linha
# print(df.iloc[0]) #acessar a primeira linha do DataFrame

# print(df.loc[4, 'Nome']) #acessar a quinta linha do DataFrame (índice 4)


# serie = pd.Series([1, 2, 3, 4, 5])#estrutura de dados bidimensional em linhas e colunas, onde cada coluna pode conter um tipo de dado diferente (números, texto, etc.).
# print(serie)








