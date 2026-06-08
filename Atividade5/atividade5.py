import pandas as pd

df = pd.read_csv("estoque.csv")

df_filtrado = df[df["Preco_Unitario"] > 500]

print(df_filtrado)

df_filtrado.to_csv("hardware_alto_custo.csv", index=False)

