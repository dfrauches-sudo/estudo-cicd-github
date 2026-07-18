import os

nome = os.environ.get("NOME")
print(f"Olá, {nome}! Este valor veio de um secret, lido dentro do Python.")
