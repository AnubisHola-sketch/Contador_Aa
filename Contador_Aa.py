while True:
    palabra= input("Ingrese una palabra: ")
    contador=0
    for letra in palabra:
        if letra.lower() in "a":
            contador += 1
    print("La letra 'a' aparece", contador, "veces en la palabra ingresada.")