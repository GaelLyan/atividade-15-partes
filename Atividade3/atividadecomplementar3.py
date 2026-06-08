import pandas as pd 

df = pd.read_csv("funcionarios.csv")

df_filtrando = df[df["Salario"] > 5000]

print(df_filtrando)

df_filtrando.to_csv("funcionarios_salario_alto.csv", index=False)
