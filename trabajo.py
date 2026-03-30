clave_correcta = "Python123" # guarda la contraseña valida.
intentos = 0 #inicia el contador.
acceso = False # supone inicalmente que el usuario npo ha ingresado.

# repite mientras haya menores de 3 intentos fallidos.
while intentos < 3:
    # solicita contraseña 
    clave_ingresada = input("Ingrese la contraseña")
    # compara si coincide la entrada con la clave valida.
    if clave_ingresada == clave_correcta:
        print ("Acesso permitido") # mostrar acceso permitido
        acceso = True # cambiar acesso a verdero 
        break # salir del ciclo 
    else: # si no coincide
        intentos += 1 # aumentar el contador en 1 intento 
        # informar intento fallido 
        print ("Contraseña incorrecta. Intento", intentos, "de 3")

    if acceso == False: # si al finalizar el bucle el acesso sigue en falso
        # informar acesso denegado
        print ("Acesso denegado. Ha superado el numero maximo de intentos")
