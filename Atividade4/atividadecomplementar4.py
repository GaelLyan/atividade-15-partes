import pandas as pd 

df = pd.DataFrame({
    "Regioes": ["Espirito Santo", "Para", "Maranhao", "Alagoas", "Piaui"],
    "Clientes_Ativos": [40, 35, 12, 25, 37]
})

df["Custo_Total_R$"] = (df["Clientes_Ativos"] * 15 + 80)

print(df)

df.to_csv("custo_total.csv", index=False)
