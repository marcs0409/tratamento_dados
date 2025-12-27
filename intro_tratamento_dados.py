import pandas as pd

df = pd.read_csv('clientes.csv')

# Verificar os primeiros registros
print(df.head().to_string())

# Verifica os últimos registros
print(df.tail().to_string())

# Verificar o tamanho do dataset
print('Quantidade de linhas: ', df.shape)

# Verificar o tipo de dados de cada coluna
print('Tipagem: \n', df.dtypes)

# Checar valores nulos
print('Valores nulos: \n', df.isnull().sum())