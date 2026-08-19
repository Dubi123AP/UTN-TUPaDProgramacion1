#Actividad 1:
#RECORDAR QUE CTRL+C ES PARA PARAR LOS BUCLES INFINITOS
#CTRL+Z es para deshacer
nombre= input("Ingrese nombre del cliente: ").title()
while not nombre.isalpha(): #isalpha es para las letras y da verdadero o falso dependiendo
    if nombre == "" or nombre == " ": #verificando que no me envien vacio o nada
        print("\nError, ingreso un nombre vacio.") 
    else:
        print("\nError, el nombre debe de contener solo letras.")
    nombre= input("Vuelva a ingresar nombre del cliente: ").title() #(recordar)No es necesario copiar esto al if por que si o si debe de leerlo por ser consecutivo

cantidad_de_productos= input("Ingrese cantidad de productos a comprar: ")
while not cantidad_de_productos.isdigit() or int(cantidad_de_productos) <=0:
    print("\nError, debe de ingresar unicamente numeros enteros: ")
    cantidad_de_productos= input("Vuelva a ingresar la cantidad de productos de la compra: ")

cantidad_de_productos=int(cantidad_de_productos) #RECORDAR LO DE LOS STR Y QUE TENGO QUE PONER INT (repasa como ubicar)
acumulado_sin_descuento=0
acumulado_con_descuento=0
total_ahorrado=0
for i in range (1, cantidad_de_productos +1): #Recordar no poner "," si lo que quiero es que haga una vuelta mas por que no lo toma y hace menos
    precio_del_producto=input(f"Ingrese el precio del {i}° producto: ")
    while not precio_del_producto.isdigit() or int(precio_del_producto) <=0:
        print("\nError, solo se aceptan numeros enteros y mayores a 0.")
        precio_del_producto=input(f"Ingrese el precio del {i}° producto: ")
        continue
    precio_del_producto=int(precio_del_producto)
    descuento=input("Tienes descuento en este producto (S/N)?: ").upper()
    while descuento != "S" and descuento != "N":
        print("\nError, por favor responda S o N. ")
        descuento=input("Tienes descuento en este producto (S/N)?: ").upper()
        
    if descuento == "S": #NOta para mi del futuro: sufro, lo de abajo es para aplicar un descuento del 10% a la vez que igual tengo que sumar a los acumuladores (no olvidar) (NO LO TOQUES MAS YA ESTA BIEN, si algo falla no es esto)
        acumulado_sin_descuento+= precio_del_producto
        descuento_aplicado= precio_del_producto * 0.10
        total_ahorrado+= descuento_aplicado
        acumulado_con_descuento+= (precio_del_producto - descuento_aplicado) 
    else:
        acumulado_sin_descuento+= precio_del_producto
        acumulado_con_descuento+= precio_del_producto

print("\n===========================================")
print(f"Nombre del cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_de_productos}")
print(f"Total sin descuentos: ${acumulado_sin_descuento}")
print(f"Total con descuentos: ${acumulado_con_descuento:.2f}")
print(f"Ahorro: ${total_ahorrado:.2f}")
promedio= float(acumulado_con_descuento / cantidad_de_productos)
print(f"Promedio por producto: ${promedio:.2f}")
print("===========================================")

#Actividad 2
usuario_correcto="alumno"
clave_correcta="python123"
intentos=1
acceso= False
while intentos <= 3:
    usuario= input(f"Intento {intentos}/3- Usuario: ")
    clave= input("Clave: ")
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso=True
        break
    else:
        print("Error: Credenciales invalidas.")
        intentos+=1
if not acceso == True:
    print("Cuenta Bloqueada")

else:
    while acceso == True:
        print("\n1)-Estado 2)-Cambiar Clave 3)-Mensaje 4)-Salir ")
        opcion=input("Opcion: ")
        if not opcion.isdigit(): 
            print("Error, ingrese un numero valido.")
            continue
        opcion= int(opcion)
        if opcion <1 or opcion >4:
            print("Error: Opcion fuera de rango.")
            continue
        if opcion == 1:
            print("Estado: Inscripto.")
        elif opcion == 2:
            posible_clave=input("Ingrese nueva clave (minimo 6 caracteres): ")
            while len(posible_clave) <6:
                print("Error: minimo 6 caracteres. ")
                posible_clave=input("Ingrese nueva clave: ")
                continue
            intento_posible_clave=input("Confirma tu nueva clave: ")
            if posible_clave == intento_posible_clave:
                clave_correcta= posible_clave
                print("Clave actualizada con exito.")
            else:
                print("Error: las claves no coinciden.")
                continue
        elif opcion == 3:
            print("-Sin lluvia no hay flores")
        else:
            break
        
print("Sesion terminada.")

#Actividad 3
nombre=""
lunes_1=""
lunes_2=""
lunes_3=""
lunes_4=""
martes_1=""
martes_2=""
martes_3=""


operador=input("Ingrese nombre del operador: ")
while not operador.isalpha():
    print("Error: solo se aceptan letras.")
    operador=input("Ingrese nombre del operador: ")
    continue
salir=False
while salir == False:
    print("\n1)-Reservar turno 2)-Cancelar turno 3)-Ver agenda del día 4)-Ver resumen general 5)-Cerrar sistema")
    eleccion=input("Opcion: ")
    if not eleccion.isdigit(): #lo mismo que en la Actividad anterior
        print("Error, ingrese un numero valido.")
        continue
    eleccion= int(eleccion) #lo paso de str a numero cuando ya verifico que son solo numeros
    if eleccion <1 or eleccion >5:
        print("Error: Opcion fuera de rango.")
        continue
    if eleccion== 1: #RESERVAR TURNOOOOOO
        print("Cupos: 1)-Lunes 2)-Martes")
        dia=input("Seleccione el dia: ")
        if not dia.isdigit():  #VIENDO QUE DEN NUMERO
            print("Error, ingrese un numero valido.")
            continue
        dia= int(dia) #VERIFICADO QUE ES NUMERO
        if dia<1 or dia >2: ## checkeo del rango
            print("Error: Opcion fuera de rango.")
            continue
        if dia == 1: #LUNESSSS RESERVA DIA LUNES
            nombre=input("Ingrese nombre: ") #YA ES LUNES AHORA ES NOMBRE
            while not nombre.isalpha(): #VIENDO QUE EL NOMBRE SEA LETRAS
                print("Error: solo se aceptan letras.")
                nombre=input("Ingrese nombre: ")
                continue #LIMBO HASTA QUE PONGAN LETRAAS
            if nombre == lunes_1 or nombre == lunes_2 or nombre == lunes_3 or nombre == lunes_4:
                print("Error: esta persona ya tiene turno ese dia")
                continue #CHECKEO DE QUE ESA PERSONA NO ESTE GUARDADA EN ESOS DIAS
            if  lunes_1 == "":
                lunes_1 = nombre
                print("Turno reservado correctamente para el Lunes.")
                continue
            elif lunes_2 == "":
                lunes_2 = nombre
                print("Turno reservado correctamente para el Lunes.")
                continue
            elif lunes_3 == "":
                lunes_3 = nombre
                print("Turno reservado correctamente para el Lunes.")
                continue
            elif lunes_4 == "":
                lunes_4 = nombre
                print("Turno reservado correctamente para el Lunes.")
                continue
            else:
                print("Error: No hay cupos disponibles ese dia")
        elif dia == 2: #MARTES RESERVA MARTES
            nombre=input("Ingrese nombre: ") #MARTES YA CONFIRMADO AHORA NOMBRE
            while not nombre.isalpha(): #VIENDO QUE EL NOMBRE SEA LETRAS
                print("Error: solo se aceptan letras.")
                nombre=input("Ingrese nombre: ")
                continue #LIMBO HASTA QUE PONGAN LETRAAS
            if nombre == martes_1 == nombre or martes_2 == nombre or martes_3 == nombre:
                print("Error: esta persona ya tiene turno ese dia")
                continue #CHECKEO DE QUE ESA PERSONA NO ESTE GUARDADA EN ESOS DIAS
            if  martes_1 == "":
                martes_1= nombre
                print("Turno reservado correctamente para el Martes.")
                continue
            elif martes_2 == "":
                martes_2 = nombre
                print("Turno reservado correctamente para el Martes.")
                continue
            elif martes_3 == "":
                martes_3 = nombre
                print("Turno reservado correctamente para el Martes.")
                continue
            else:
                print("Error: No hay cupos disponibles ese dia")

    elif eleccion == 2: #CANCELAR TURNOOOOOOOO
        print("Turnos: 1)-Lunes 2)-Martes")
        dia=input("Seleccione el dia del turno que quiere cancelar: ")
        if not dia.isdigit(): 
            print("Error, ingrese un numero valido.")
            continue
        dia= int(dia)
        if dia <1 or dia >2:
            print("Error: Opcion fuera de rango.")
            continue
        if dia == 1: #lo de arriba es para verificar lo de ser numeros y en rango
            nombre=input("Ingrese nombre: ") #esto ya es verificado del dia lunes para abajo
            while not nombre.isalpha():
                print("Error: solo se aceptan letras.")
                nombre=input("Ingrese nombre: ")
                continue #Limbo de ingresar letras
            #Ahora si ya 
            if nombre == lunes_1:
                lunes_1=""
                print("Turno cancelado.")
            elif nombre == lunes_2:
                lunes_2=""
                print("Turno cancelado.")
            elif nombre == lunes_3:
                lunes_3=""
                print("Turno cancelado.")
            elif nombre == lunes_4:
                lunes_4="" 
                print("Turno cancelado.")
            else:
                print("Esa persona no esta registrada en los turnos del Lunes.")
#NO RECUERDO SI LO HICE BIEN (CREO QUE SI, TENGO SUENIO, VERIFICAR MANANA) ((NO CONFUNDIR CON LOS OTROS MARTES o el lunes ESTO ES DE CANCELAR TURNO))
        if dia == 2:
            nombre=input("Ingrese nombre: ") #esto ya es verificado del dia MARTES Para abajo
            while not nombre.isalpha():
                print("Error: solo se aceptan letras.")
                nombre=input("Ingrese nombre: ")
                continue #Limbo de ingresar letras
            #Ahora si ya 
            if nombre == martes_1:
                martes_1=""
                print("Turno cancelado.")
                continue
            elif nombre == martes_2:
                martes_2 = ""
                print("Turno cancelado.")
                continue
            elif nombre == martes_3:
                martes_3 = ""
                print("Turno cancelado.")
                continue
            else:
                print("Error: No hay cupos registrados con ese nombre")

#VER AGENDA DEL DIA
    elif eleccion == 3:
        print("=================")
        print("Lunes: ") #LKOS DEL LUNES
        if lunes_1 =="":
            print ("Turno N1: (Vacio) ")
        else:
            print(f"Turno N1: {lunes_1} ")
        if lunes_2 == "":
            print("Turno N2: (Vacio)")
        else:
            print(f"Turno N2: {lunes_2}")
        if lunes_3 == "":
            print("Turno N3: (Vacio)")
        else:
            print(f"Turno N3: {lunes_3}")
        if lunes_4 == "":
            print("Turno N4: (Vacio)")
        else: 
            print(f"Turno N4: {lunes_4}")

        print("=================")
#LOS DEL MARTES 
        print("Martes: ")
        if martes_1 =="":
            print ("Turno N1: (Vacio) ")
        else:
            print(f"Turno N1: {martes_1} ")
        if martes_2 == "":
            print("Turno N2: (Vacio)")
        else:
            print(f"Turno N2: {martes_2}")
        if martes_3 == "":
            print("Turno N3: (Vacio)")
        else:
            print(f"Turno N3: {martes_3}")
        print("=================")

        #RESUMEN GENERAL (opcion 4) PARA ABAJOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO

    elif eleccion == 4: #VER RESUMEN GENERAL======
        turnos_disponibles_M=0 #Los contadoresx puestos aca por que si no, no se reinician si los pongo arriba del todo. se suman y no muestran el verdadero actual
        no_disponibles_M=0
        ocupados_lunes=0
        cupos_lunes=0
        print("Lunes: ") #LOS DEL LUNES
        if lunes_1 =="":
            cupos_lunes+=1
        else:
            ocupados_lunes+=1
        if lunes_2 == "":
            cupos_lunes+=1
        else:
            ocupados_lunes+=1
        if lunes_3 == "":
            cupos_lunes+=1
        else:
            ocupados_lunes+=1
        if lunes_4 == "":
            cupos_lunes+=1
        else: 
            ocupados_lunes+=1
        print(f"Turnos Ocupados: {ocupados_lunes} Turnos Disponibles: {cupos_lunes}")
        #MARTES DE RESUMEN GENERAL
        print("Martes: ")
        if martes_1 =="":
            turnos_disponibles_M+=1
        else:
            no_disponibles_M+=1
        if martes_2 == "":
            turnos_disponibles_M+=1
        else:
            no_disponibles_M+=1
        if martes_3 == "":
            turnos_disponibles_M+=1
        else:
            no_disponibles_M+=1
        print(f"Turnos Ocupados: {no_disponibles_M} Turnos Disponibles: {turnos_disponibles_M}" )
        if no_disponibles_M > ocupados_lunes:
            print (f"Dia con mas turnos: Martes ({no_disponibles_M})")
        elif no_disponibles_M < ocupados_lunes:
            print(f"Dia con mas turnos: Lunes ({ocupados_lunes})")
        else:
            print("Los dias estan empatados con la cantidad de turnos cupados")
#Se elige la opcion de Salida
    elif eleccion == 5:
        salir= True
#Fuera FIN
print("Sistema cerrado.")

#Actividad 4==============================================
energia = 100 
tiempo = 12 
cerraduras_abiertas = 0 
alarma = False 
codigo_parcial = "" 
bloqueo=False #despues cheackear si lo de la alarma es lo mismo. NO LO ES. PODES SEGUIR JUGANDO CONLA ALARMA ENCENDIDA PERO PERJUDICXA
intentos=0

nombre= input("Ingrese su nombre: ").title()
while not nombre.isalpha():
    print("Error: El nombre debe de contener unicamente letras")
    nombre=input("Ingrese su nombre: ").title()
    continue
print(f"\n{nombre}, sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados." 
" Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás. ")

while energia >0 and tiempo > 0 and cerraduras_abiertas <3 and bloqueo == False:
    print("\n1)-Forzar Cerradura 2)-Hackear Panel 3)-Descansar ")
    eleccion=input("Opcion: ")
    while not eleccion.isdigit():
        print("Error: Uso de caracteres no validos, ingrese numero valido")
        print("\n1)Forzar Cerradura 2)Hackear Panel 3)Descansar ")
        eleccion=input("Opcion: ")
        continue
    eleccion=int(eleccion) #ya validado a numero y no str por que ya es seguro y ahora abajo veo el rango
    if alarma == True and tiempo <=3 and cerraduras_abiertas < 3:
        bloqueo=True
    if eleccion < 1 or eleccion >3:
        print("Error: Opcion fuera de rango.")
        continue
    if eleccion == 1:
        energia -=20
        tiempo-=2
        intentos+=1
        print("Energia -20, Tiempo -2")
        if intentos < 3:
            if energia <40:
                filler=input("Riesgo de alarma: Elige un numero (1-3)")
                while not filler.isdigit():
                    print("Error: Caracter no valido.")
                    filler=input("Riesgo de alarma: Elige un numero (1-3)") #lo llame filler por que no sabia como llamar a la variable para no confundirla con "eleccion" y ya avance tanto que ya decidi dejarlo por que total lo entiendo
                    continue
                filler=int(filler)
                if filler <1 or filler >3:
                    print("Error: Fuera de rango.")
                if filler == 1:
                    cerraduras_abiertas+= 1
                    print(f"Abriste una cerradura. Cerraduras restantes {cerraduras_abiertas}/3")
                elif filler == 2:
                    cerraduras_abiertas+= 1
                    print(f"Abriste una cerradura. Cerraduras restantes {cerraduras_abiertas}/3")
                else:
                    alarma=True
                    print("Alarma activada. La cerradura se trabo (no abre)")
                #OJO BORE UN CONTINUE, VER SI AFECTA
        #todavia no hice la trampa de bloquep por tercera vez seguida de spamear (creo o tecnicamente este es el bloqueo).
        elif intentos >= 3:
            alarma = True #todavia no se que hacer con alarma pero por ahora sigo en el bucle peo sin que me dif=ga nada y no me impime nADA
            print("Alarma activada. La cerradura se trabo (no abre)")
            #OJO DUDOSO (PROBAR SPAM PARA ARRIBA)

    elif eleccion == 2: #HACKEO HACKEO PARA ABAJO
        energia-=10
        tiempo-=3
        for paso in range ( 1, 5):
            codigo_parcial+= "A"
            print (f"Hackeando... paso {paso}/4")
        print("Energia -10 Tiempo -3")
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas+=1
            print(f"Abriste una cerradura. Cerraduras restantes {cerraduras_abiertas}/3")

    elif eleccion == 3: #OPCION DESCAnsar 
        tiempo -=1
        print("Tiempo -1")
        if energia < 100:
            energia+=15
            if alarma == True:
                energia-=10 
                print("Energia +5")
            else:
                print("Energia +15")
        elif energia >= 100:
            energia=100
            print("Maximo de energia alcanzado (100)")
            
#CONDICNIONES FILANES:
if cerraduras_abiertas == 3:
    print("\nVICTORIA. Lograste abrir las tres cerraduras, felicidades.")
elif energia <= 0 or tiempo <= 0:
    print("\nDERROTA. Te quedaste sin tiempo/energia. ")
elif bloqueo == True:
    print ("\nDERROTA (bloqueo)")

#Ejercicio 5 La arena del gladiador================================================
# Custom
print("---BIENVENIDO A LA ARENA---")
nombre=input("Nombre de Gladiador: ").title()
while not nombre.isalpha():
    print("Error: Solo se permiten letras. ")
    nombre=input("Nombre de Gladiador: ").title()
    continue
#Inicializacion de Estadisticas

Vida_del_Gladiador= 100 
Vida_del_Enemigo=100  
Pociones_de_Vida= 3  
Daño_base_ataque_pesado= 15 
Daño_base_del_enemigo= 12
Turno_Gladiador = True 

#El Ciclo de COMBATE
#APRENDI QUE TAB AYUDA A MOVER LO SELECCIONADO UNA IDENTACION A LA DERECHA!!!!!! TAB MI HEROE (NO OLVIDAR) 
print("===INICIO DEL COMBATE===")
while Vida_del_Enemigo > 0 and Vida_del_Gladiador >0: 
    if Turno_Gladiador== True:
        print(f"{nombre} HP:({Vida_del_Gladiador}) VS Enemigo HP:({Vida_del_Enemigo}) | Pociones: {Pociones_de_Vida}")
        print("Elige accion: ")
        print("1)-Ataque pesado 2)-Rafaga Veloz 3)-Curar")
        eleccion=input("Opcion: ")
        while not eleccion.isdigit():
            print("Error: Caracter no valido.\n")
            print("1)-Ataque pesado 2)-Rafaga Veloz 3)-Curar")
            eleccion=input("Opcion: ")
        eleccion=int(eleccion)
        if eleccion <1 or eleccion >3:
            print("Error: Opcion fuera de rango.")
            continue
        if eleccion == 1:
            if Vida_del_Enemigo >20:
                Vida_del_Enemigo -= Daño_base_ataque_pesado
                print(f"> ¡Atacaste al enemigo por {Daño_base_ataque_pesado} puntos de daño!")
                Turno_Gladiador = False
            else:
                golpe_critico= float(Daño_base_ataque_pesado * 1.5)
                Vida_del_Enemigo -= golpe_critico
                print(">> ¡Golpe Critico!")
                print(f"> ¡Atacaste al enemigo por {golpe_critico:.2f} puntos de daño!")
            Turno_Gladiador= False

        elif eleccion == 2:
            for i in range(1, 4):
                Vida_del_Enemigo -= 5
                print("> Golpe conectado por 5 de daño")
            Turno_Gladiador = False

        elif eleccion == 3: #ELECCION 333333
            if Pociones_de_Vida > 0:
                Vida_del_Gladiador += 30
                Pociones_de_Vida -= 1
                print("> Vida: +30  Pociones de vida: -1")
                Turno_Gladiador = False
            else:
                print("> ¡No quedan pociones!")
                Turno_Gladiador = False
#TURNO DEL ENEMIGO-------------------
    else:
        Vida_del_Gladiador-=12
        print(">> ¡El enemigo te atacó por 12 puntos de daño!")
        print("=== NUEVO TURNO ===")
        Turno_Gladiador=True
if Vida_del_Gladiador >0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.\n")
elif Vida_del_Gladiador < 0:
    print("\nDERROTA. Has caído en combate.\n")