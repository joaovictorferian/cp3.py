temperaturas = [[28, 31, 34, 33],
                [25, 27, 29, 28],
                [32, 35, 36, 34],
                [24, 26, 25, 27]]

contador = 1
maiorRisco = 1
sala_risco = 0

for sala in temperaturas:
    temperaturaAntes = 0
    contadorRisco = 0
    for temperatura in sala:
        if temperatura >= 33:
            contadorRisco+=1
        temperaturaAntes += temperatura
        media = temperaturaAntes/len(sala)
    print(f"Sala {contador}: {media} \n Registros de risco: {contadorRisco}")
    if maiorRisco < contadorRisco:
        maiorRisco = contadorRisco
        sala_risco = contador
    contador+=1
    print()

print(f"A sala com maior risco é a: {sala_risco}")


