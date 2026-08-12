while True:
    iterador = int(input())
    lista_partidos = []
    lista_final = []
    max = 0
    
    if iterador == 0:
        break
    
    for i in range(iterador):
        lista_partidos.append(input())
        if len(lista_partidos[i]) > max :
            max = len(lista_partidos[i])
    
    for partido in lista_partidos:
        lista_final.append(partido.rjust(max))
        
    for partido in lista_final:
        print(partido)