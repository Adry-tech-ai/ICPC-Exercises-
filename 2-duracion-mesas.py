while(True):
    h1,m1,h2,m2 = input().split()
    h1,m1,h2,m2 = int(h1),int(m1),int(h2),int(m2)
    
    if (h1 == m1 == h2 == m2 == 0):
        break
    
    entrada = (h1 * 60) + m1
    salida = (h2 * 60) + m2 
    res = salida - entrada 
    
    if ( res < 0 ):
        res = res + 24 * 60
    elif ( res == 0 ):
        res = 24 * 60 
    
    duracion_horas = res // 60
    res = res % 60
    duracion_min = res % 60
    
    print(f"{duracion_horas} HORA (S) Y {duracion_min} MINUTO (S)")