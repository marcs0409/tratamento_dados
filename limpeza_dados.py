import pandas as pd

df = pd.read_csv('clientes.csv')

pd.set_option('display.width', None)
print(df.head())

# Remover dados
df.drop('pais', axis=1, inplace=True) # Coluna
df.drop(2, axis=0, inplace=True) # Linha (apenas para teste, não remova em produção)

# Normalizar campos de texto
df['nome'] = df['nome'].str.title()
df['endereco'] = df['endereco'].str.lower()
df['estado'] = df['estado'].str.strip().str.upper()

# Converter tipos de dados
df['idade'] = df['idade'].astype('int64')

# Tratar valores nulos (ausentes)
df_fillna = df.fillna(0) # Substituir valores ausentes por zero
df_dropna = df.dropna() # Remover linhas com valores ausentes
df_dropna4 = df.dropna(thresh=4) # Remover linhas com menos de 4 valores não nulos
df = df.dropna(subset=['cpf']) # Remover linhas com valores ausentes na coluna 'cpf'

print('Valores nulos:\n', df.isnull().sum())
print('Qtd de registros nulos com fillna: ', df_fillna.isnull().sum().sum())
print('Qtd de registros nulos com dropna: ', df_dropna.isnull().sum().sum())
print('Qtd de registros nulos com dropna4: ', df_dropna4.isnull().sum().sum())
print('Qtd de registros com CPF nulo: ', df.isnull().sum().sum())

df.fillna({'estado': 'Desconhecido'}, inplace=True)
df['endereco'] = df['endereco'].fillna('Endereço não informado')
df['idade_corrigida'] = df['idade'].fillna(df['idade'].mean()) # Caso idade seja nulo, adiciona um valor médio

# Tratar formato dos dados
df['data_corrigida'] = pd.to_datetime(df['data'], format='%d/%m/%Y', errors='coerce')

# Tratar dados duplicados
print('Qtd registros atual: ', df.shape[0])
df.drop_duplicates()
df.drop_duplicates(subset='cpf', inplace=True)
print('Qtd registros removendo duplicados: ', len(df))

print('Dados limpos:\n', df)

# Salvar dataframe
df['data'] = df['data_corrigida']
df['idade'] = df['idade_corrigida']

df_salvar = df[['nome', 'cpf', 'idade', 'data', 'endereco', 'estado']]
df_salvar.to_csv('clientes_limpos.csv', index=False)

print('Novo dataframe: \n', pd.read_csv('clientes_limpos.csv'))