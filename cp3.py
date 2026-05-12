temperaturas =[
    [28,31,34,33],
    [25,27,29,28],
    [32,35,36,34],
    [24,26,25,27]
]

maior_risco=0
critico = 0

for i in range(len(temperaturas)):
    sala = temperaturas[i]

    soma = 0
    registros_critico = 0
    for j in sala:
        soma += j

        if j >= 33:
            registros_critico += 1

    media = soma / len(sala)
    print(f"Sala: {i + 1}")
    print(f"Média: {media}")
    print(f"Registro Critico: {registros_critico}\n")

    if registros_critico > critico:
        critico = registros_critico
        maior_risco = i + 1

print(f"Sala com maior risco: Sala {maior_risco}")

