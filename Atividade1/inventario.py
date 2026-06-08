import pandas as pd 

#Dicionário de dados
dados = {
    "ID_Equipamento": [101, 102, 103, 104, 105],
    "Processador": ["Intel i5", "Intel i7", "AMD Ryzen 5", "AMD Ryzen 7", "Intel i9"],
    "Memoria_RAM": [8, 16, 32, 16, 4],
    "Setor": ["RH", "Financeiro", "TI", "Marketing", "Atendimento"] 
}

#Convertendo para o DataFrame
df = pd.DataFrame(dados)

#Exportando para o csv - obs: sem o indice
df.to_csv("inventario.csv", index=False)

print("Arquivo inventario.csv criado com sucesso")
