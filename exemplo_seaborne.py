import seaborn as sns
import matplotlib.pyplot as plt

# titanic = sns.load_dataset('titanic') # Carrega o conjunto de dados "titanic" usando a função load_dataset da biblioteca seaborn e armazena o DataFrame resultante na variável titanic.

# df_por_sexo = titanic.groupby('sex')['survived'].sum() # Agrupa os dados do DataFrame titanic pelo sexo
# plt.figure(figsize=(8, 6)) # Define o tamanho da figura do gráfico para 8 polegadas de largura e 6 polegadas de altura.
# sns.barplot(x=df_por_sexo.index, y=df_por_sexo.values) # Cria um gráfico de barras usando a função barplot da biblioteca seaborn, onde o eixo
# plt.show() # Exibe o gráfico na tela.

# plt.figure(figsize=(8, 6)) # Define o tamanho da figura do gráfico para 8 polegadas de largura e 6 polegadas de altura.
# sns.histplot(data=titanic, x='age', hue='survived', multiple='stack') # Cria um histograma usando a função histplot da biblioteca seaborn, onde os dados são agrupados pela coluna 'age' do DataFrame titanic, e as barras são coloridas de acordo com a coluna 'survived', empilhando as barras para mostrar a distribuição de sobreviventes e não sobreviventes em relação à idade.

# plt.show() # Exibe o gráfico na tela.

voos = sns.load_dataset('flights') # Carrega o conjunto de dados "flights" usando a função load_dataset da biblioteca seaborn e armazena o DataFrame resultante na variável voos.
voos = voos.pivot(index='month', columns='year', values='passengers') # Transforma o DataFrame voos em um formato de tabela dinâmica (pivot) onde as linhas são indexadas pelos meses, as colunas são indexadas pelos anos e os valores correspondem ao número de passageiros.
plt.figure(figsize=(10, 6)) # Define o tamanho da figura do gráfico para 10 polegadas de largura e 6 polegadas de altura.
sns.heatmap(voos, annot=True, fmt='d', cmap='YlGnBu') # Cria um mapa de calor (heatmap) usando a função heatmap da biblioteca seaborn, onde os dados são representados pela tabela dinâmica voos, com os valores anotados dentro das células (annot=True), formatados como inteiros (fmt='d') e utilizando a paleta de cores 'YlGnBu'.
plt.title('Número de Passageiros por Mês e Ano') # Adiciona um título ao gráfico.
plt.show() # Exibe o gráfico na tela.   
