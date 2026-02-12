import pandas as pd

#Microatividade 1
#Leitura de arquivo CSV com Pandas
dados = pd.read_csv (
    'dados.csv',
    sep= ';',
    engine= 'python',
    encoding= 'utf-8'
)

print (dados)

#Microatividade 2
#Criação de um subconjunto de dados
subconjunto = dados[['Date', 'Duration', 'Calories']]

print ("\n--- Subconjunto de dados ---")
print (subconjunto)

#Microatividade 3
#Configuração do número máximo de linhas exibidas
pd.options.display.max_rows = 9999

print ("\n--- Conjunto de dados completos (com max_rows = 9999) ---")
print (dados.to_string())

#Microatividade 4
#Exibir as primeiras e últimas N linhas do conjunto de dados
print ("\n--- Primeiras 10 linhas do conjunto de dados ---")
print (dados.head(10))

print ("\n--- Últimas 10 linhas do conjunto de dados ---")
print (dados.tail(10))

#Microatividade 5
#Exibir informações gerais sobre o conjunto de dados
print ("\n--- Informações gerais do conjunto de dados ---")
dados.info()

print ("\n--- Dimensões do DataFrame ---")
print (f"Total de linhas: {dados.shape[0]}")
print (f"Total de colunas: {dados.shape[1]}")

print ("\n--- Quantidade de dados nulos por coluna ---")
print (dados.isnull().sum())

print ("\n--- Tipos de dados de cada coluna ---")
print (dados.dtypes)

print ("\n--- Memória utilizada pelo conjunto de dados ---")
memoria = dados.memory_usage(deep=True).sum()
print (f"Total usada: {memoria} bytes (~{memoria/1024:.2f} KB)")