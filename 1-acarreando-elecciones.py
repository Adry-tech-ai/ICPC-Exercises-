while True:
    # a, b = input().split()
    a, b = "3 594".split()
    #a = "3"  b = "594"

    if a == "0" and b == "0":
        break

    longitud = max(len(a), len(b)) #3
    a = a.zfill(longitud) 
    b = b.zfill(longitud) 

    acarreo = 0
    contador = 0

    for i in range(longitud - 1, -1, -1):
        suma = int(a[i]) + int(b[i]) + acarreo

        if suma >= 10:
            contador += 1
            acarreo = 1
        else:
            acarreo = 0

    if contador == 0:
        print("No carry operation.")
    elif contador == 1:
        print("1 carry operation.")
    else:
        print(f"{contador} carry operations.")