numero_multiplicado = int(input("Digite o numero e eu lhe direi sua tabuada:"))

print(f"Essa é a tabuada do {numero_multiplicado}")

for a in range(1, 11):
    resultados = a * numero_multiplicado
    print(f"{a} X {numero_multiplicado} = {resultados}")
