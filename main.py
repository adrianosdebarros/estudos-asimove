# Desafio - crie um programa que:
# - Pede pelo seu nome e idade
# - Dá oi para você
# - Conta quantas letras seu nome possui
# - Fala quantos anos você terá daqui a 5 anos

nome = input("Qual é o seu nome? ")
idade = int(input("Qual é a sua idade? "))
print(f"Olá, {nome}! Você tem {idade} anos.")
print(f"Seu nome tem {len(nome)} letras.")
print(f"Daqui a 5 anos, você terá {idade + 5} anos.")