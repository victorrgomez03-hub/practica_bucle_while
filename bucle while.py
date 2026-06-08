# ESTRUCTURAS REPETITIVAS
while True:
    try:
        Temperatura= int(input("Ingrese temperatura en °C(Entero positivo)"))
        if Temperatura <=0:
           print("La temperatura debe ser positiva")
        elif Temperatura > 200:
           print("Alerta usuario enfriamento")
        elif Temperatura < 180: 
           print("Alerta usuario calentamiento")
        else:
           print("Usuario temperatua optima")
    except ValueError:
       print("Ingrese un numero entero")
    # DESEA SEGUIR
    try:
         seguir= int(input("¿Desea seguir?(1:si,0:no):"))
         if seguir not in[0,1]:
            break
         elif seguir !=1:
            print("Entrada invalida. programa terminado")
            break
    except ValueError:
       print("Error de entrada. programa terminado")
       break
    print("Monitoreo finalizado")




       


   




    
    
        
            
        








