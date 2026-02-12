import pandas as pd
import numpy as np

#Função para conversão para datetime
def converter_coluna_date(df, coluna='Date'):
    print ("\n--- Iniciando conversão da coluna Date para datetime ---")
    try:
        df[coluna] = pd.to_datetime(df[coluna], format='%Y/%m/%d')
        print ("\nConversão realizada com sucesso!")
    except Exception as e:
        print ("\nErro durante a conversão das datas: ")
        print (e)
    return df

#Leitura de arquivo CSV com Pandas, atribuindo a uma variável
dados = pd.read_csv (
    'dados.csv',
    sep= ';',
    engine= 'python',
    encoding= 'utf-8'
)

#Verificar se os dados foram importados
print ("\n--- Informações gerais sobre o conjunto de dados ---")
dados.info()

print ("\n--- Primeiras 5 linhas ---")
print (dados.head(5))

print ("\n--- Últimas 5 linhas ---")
print (dados.tail(5))

#Nova variável com cópia dos dados
dados_limpos = dados.copy()

#Tratamento de valores nulos em "Calories"
print ("\n--- Substituindo valores nulos em Calories por 0 ---")
dados_limpos.fillna({'Calories': 0}, inplace=True)
print (dados_limpos)

#Tratamento da coluna "Date"
print ("\n--- Substituindo valores nulos de Date por 1900/01/01 ---")
dados_limpos.fillna({'Date': '1900/01/01'}, inplace=True)
print (dados_limpos)

#Chamada para a função de conversão para datetime
dados_limpos = converter_coluna_date(dados_limpos)

#Tratamento do erro de formato de data
print ("\n--- Substituindo 1900/01/01 por NaN ---")
dados_limpos['Date'] = dados_limpos['Date'].replace('1900/01/01', np.nan)
print(dados_limpos)

#Chamada para a função de conversão para datetime
dados_limpos = converter_coluna_date(dados_limpos)

#Correção do valor 20201226
print ("\n--- Corrigindo valor 20201226 ---")
dados_limpos['Date'] = dados_limpos['Date'].replace('20201226', '2020/12/26')
print (dados_limpos.loc[26])

#Chamada para a função de conversão para datetime
dados_limpos = converter_coluna_date(dados_limpos)

#Troca de aspas simples para duplas
print ("\n--- Trocando aspas simples por duplas ---")
dados_limpos['Date'] = dados_limpos['Date'].str.replace("'", "", regex=False)
print (dados_limpos['Date'].head())

#Chamada para a função de conversão para datetime
dados_limpos = converter_coluna_date(dados_limpos)

#Tratamento da coluna Calories
print ("\n--- Convertendo Calories para numérico ---")
dados_limpos['Calories'] = pd.to_numeric(dados_limpos['Calories'], errors='coerce')
print ("Tipo após a conversão: ", dados_limpos['Calories'].dtype)

#Remoção de registros nulos
print ("\n--- Removendo registros com valores nulos ---")
dados_limpos = dados_limpos.dropna()

#Remoção de dados duplicados
print ("\n--- Removendo registros duplicados ---")
dados_limpos = dados_limpos.drop_duplicates(subset='ID', keep='first')

#Conjunto de dados finalizado
print ("\n--- Conjunto de dados finalizado ---")
print (dados_limpos)