import pandas as pd 

# O "dados" serve para armazenar as informações 
dados = {
    "ID_Livro": [23, 24, 25, 26, 27],
    "Título": ["A cor dos teus olhos", "O Alquimista", "1984", "Dom Casmurro", "A Revolução dos Bichos"],
    "Autor/a": ["Sofia", "Paulo", "George", "Machado", "Orwell"],
    "Quantidade": [6, 8, 10, 4, 9]
}

# Converção para DataFrame
df = pd.DataFrame(dados)

# Virando CSV 
df.to_csv("inventario_biblioteca.csv", index=False)

print("Arquivo inventario_biblioteca.csv criado com sucesso")
