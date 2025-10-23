
maior_numero = float('-inf')  # Representa o menor número possível

# Laço para pedir 5 números ao usuário
for i in range(5):
    numero = float(input(f"Digite o {i+1}º número: "))
    
    # Verifica se o número atual é maior que o maior até agora
    if numero > maior_numero:
        maior_numero = numero

# Exibe o maior número digitado
print(f"O maior número digitado foi: {maior_numero}")
