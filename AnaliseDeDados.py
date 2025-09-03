import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette('viridis')


# Leitura do primeiro arquivo
df_games = pd.read_csv("video_game_sales_sample.csv")
print("Primeiras linhas do dataset de jogos:")
print(df_games.head())

# Informações gerais do dataset
print("\nInformações do dataset de jogos:")
print(df_games.info())


# Seleção de colunas para análise
df_selected = df_games[['Name', 'Platform', 'Genre', 'Global_Sales', 'Critic_Score']]
print("\nDataset selecionado com as colunas mais relevantes:")
print(df_selected.head())


# Leitura do segundo arquivo
df_platforms = pd.read_csv("platform_info.csv")
print("\nDataset de plataformas:")
print(df_platforms.head())


# Merge dos dois
df_merged = pd.merge(df_selected, df_platforms, on='Platform', how='left')
print("\nDataset após o merge com informações de plataforma:")
print(df_merged.head())


# Criação da nova coluna de análise
df_merged['Weighted_Score'] = df_merged['Critic_Score'] * df_merged['Global_Sales']
print("\nDataset com a coluna 'Weighted_Score' adicionada:")
print(df_merged.head())



# Agrupamento por gênero e Análise de vendas médias
genre_sales = df_merged.groupby('Genre')['Global_Sales'].mean().sort_values(ascending=False)
print("\nMédia de vendas globais por gênero:")
print(genre_sales)


# Gráfico de barras: vendas médias por gênero
plt.figure(figsize=(10,6))
genre_sales.plot(kind='bar')
plt.title('Média de Vendas Globais por Gênero')
plt.xlabel('Gênero')
plt.ylabel('Vendas Globais Médias (milhões)')
plt.xticks(rotation=45)
plt.show()
# Interpretação: Mostra quais gêneros têm maior média de vendas globais.


# Criação do Gráfico de Dispersão: Relação entre nota da crítica e vendas globais
plt.figure(figsize=(10,6))
sns.scatterplot(data=df_merged, x='Critic_Score', y='Global_Sales', hue='Platform', s=100)
plt.title('Relação entre Nota da Crítica e Vendas Globais')
plt.xlabel('Nota da Crítica')
plt.ylabel('Vendas Globais (milhões)')
plt.show()
# Interpretação: Permite observar se jogos com maiores notas críticas tendem a vender mais.