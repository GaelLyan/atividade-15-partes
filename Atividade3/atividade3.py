import pandas as pd

# Lê o arquivo original
df = pd.read_csv("funcionarios.csv")

# Filtra funcionários com mais de 2 anos de empresa
df_filtrado = df[df["Tempo_Empresa_Anos"] > 2]

# Exibe no terminal
print(df_filtrado)

# Exporta para novo arquivo CSV
df_filtrado.to_csv("funcionarios_auditoria.csv", index=False)