
personas = [
     ["Pepe",5,7,20,9,7],
     ["jose",6,3,2,1,1],
     ["maria",6,7,29,3,2],
     ["rodrigo",5,4,1,9,7]
 ]
def calcular_horas(horas):
    total=sum(horas)
    
    if total>40:
        clasificacion = "Exceso de horas"
    else:
        clasificacion = "Horas normales"
    return total, clasificacion
for persona in personas:
    nombre = persona[0]
    horas = persona[1:]
    total_horas, clasificacion = calcular_horas(horas)
    
    
    print(f"{nombre}: Total de horas: {total_horas}, Clasificación: {clasificacion}")