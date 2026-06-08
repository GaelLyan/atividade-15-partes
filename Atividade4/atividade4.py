import pandas as pd

# Criando o DataFrame manualmente
df = pd.DataFrame({
    "Filial": ["Brasilia", "Sao Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba"],
    "Usuarios_Ativos": [10, 25, 18, 30, 12]
})

# Aplicando a função linear:
# Custo = 15 * Usuarios + 80
df["Custo_Total_R$"] = (df["Usuarios_Ativos"] * 15) + 80

# Exibindo no terminal
print(df)

# Exportando para CSV
df.to_csv("custo.csv", index=False)