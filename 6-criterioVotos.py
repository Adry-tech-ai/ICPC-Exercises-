num = int(input())
lista_votos = list(map(int, input().split()))
listafinal = []
for voto in lista_votos:
    voto = voto/100
    if voto >= 0.5:
        listafinal.append(voto)
        
listafinal.sort(reverse=True)
for fin in listafinal:
    print(f"{fin:.2f}")
