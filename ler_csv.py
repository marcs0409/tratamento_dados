import pandas as pd

# Load the CSV file into a DataFrame
df = pd.read_csv('C:/Users/marcs/Downloads/clientes.csv', sep=',')

# Display the first few rows
# Configure pandas to show all rows and columns without truncation
pd.set_option('display.max_rows', None)      # No limit on rows
pd.set_option('display.max_columns', None)   # No limit on columns
pd.set_option('display.max_colwidth', None)  # No limit on column width
pd.set_option('display.width', None)         # Auto-detect terminal width

# Read the CSV
df = pd.read_csv('C:/Users/marcs/Downloads/clientes.csv')

# Print the entire DataFrame
print(df)