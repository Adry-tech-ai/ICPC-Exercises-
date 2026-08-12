while True:
    entrada = input()
    if (entrada == "."):
        break
    
    for i in range(1,len(entrada)):
        if entrada[i] == entrada[0]:
            sub_cad = entrada[:i]
            break
    if sub_cad:
        res = entrada.count(sub_cad)
    else:
        res = 1
    print(res)