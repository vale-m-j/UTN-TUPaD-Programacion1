# EJERCICIO 1

# Pido el nombre del cliente
nombre = input("Cliente: ").strip()

# Valido que el nombre no este vacio y solo contenga letras
while nombre == "" or not nombre.isalpha():
    print("Error: ingresa un nombre no vacio y solo con letras")
    nombre = input("Cliente: ").strip()

# Pedimos la cantidad de productos como string
cantidad_str = input("Ingresa la cantidad de productos: ").strip()

while not cantidad_str.isdigit() or int(cantidad_str) == 0:
    print("Error: ingresa un numero entero positivo mayor a cero")
    cantidad_str = input("Ingresa la cantidad de productos: ").strip()

cantidad_int = int(cantidad_str)
total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad_int + 1):
    # Validad que el precio fuera un entero positivo
    precio_str = input(f"Producto {i} - Precio: ").strip()
    
    while not precio_str.isdigit() or int(precio_str) <= 0:
        print("Error: el precio debe ser un entero positivo")
        precio_str = input(f"Producto {i} - Precio: ").strip()
        
    # Convertir a int una vez validado
    precio_int = int(precio_str)
    
    # Preguntamos si aplico descuento
    desc = input("Descuento (S/N): ").strip().lower()
    
    # Valido que solo ingreso s o n
    while desc != "s" and desc != "n":
        print("Error: Ingrese S para si o N para no")
        desc = input("Descuento (S/N): ").strip().lower()
        
    # Sumatoria de los precios sin descuento
    total_sin_descuento += precio_int
    
    # Si la respuesta es si aplico el 10% de descuento
    # Sino dejo el precio original
    if desc == "s":
        precio_final = precio_int * 0.9
    else:
        precio_final = precio_int
        
    total_con_descuento += precio_final
    
    print(f"Producto {i} - Precio: ${precio_final}")

# Calculos finales
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_int

print()
print(f"Total sin descuento: ${total_sin_descuento:.2f}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio: ${promedio:.2f}")

print ()

# EJERCICIO 2

# Datos para el ejercicio
usuario_valido = "alumno"
clave_valida = "python123"

# Ingreso con intentos
intentos = 1
ingreso_exitoso = False

while intentos <= 3:
    print("Intento", intentos, "de 3")
    user = input("Usuario: ")
    password = input("Clave: ")

    if user == usuario_valido and password == clave_valida:
        print("Acceso concedido.")
        ingreso_exitoso = True
        break
    else:
        print("Error: credenciales inválidas.")
        print() 
        intentos = intentos + 1

# Menú de acciones
if ingreso_exitoso == False:
    print("Cuenta bloqueada")
else:
    opcion = ""
    while opcion != "4":
        print("--- MENÚ DEL CAMPUS ---")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mensaje motivacional")
        print("4. Salir")
        
        opcion = input("Elija una opción: ")

        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        else:
            if int(opcion) < 1 or int(opcion) > 4:
                print("Error: opción fuera de rango.")
            
            # Opciones del menú
            elif opcion == "1":
                print("Estado: Inscripto")
            
            elif opcion == "2":
                nueva = input("Nueva clave (mínimo 6 caracteres): ")
                if len(nueva) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirma = input("Confirme la nueva clave: ")
                    if nueva == confirma:
                        clave_valida = nueva
                        print("Clave actualizada correctamente.")
                    else:
                        print("Error: las claves no coinciden.")
            
            elif opcion == "3":
                print("Frase: 'No te detengas hasta que te sientas orgulloso'.")
            
            elif opcion == "4":
                print("Saliendo del campus...")
        
        print() 

# EJERCICIO 3

# Inicialización de turnos
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

# Nombre del operador
operador = input("Ingrese su nombre: ")
while not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ")

# Menú
opcion = "0"

while opcion != "5":
    print("\n--- MENÚ ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Seleccione una opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        opcion = input("Opción inválida. Intente nuevamente: ")

    # Reservar 
    if opcion == "1":
        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        while dia != "1" and dia != "2":
            dia = input("Día inválido. Ingrese 1 o 2: ")

        nombre = input("Ingrese nombre del paciente: ")
        while not nombre.isalpha():
            nombre = input("Error. Solo letras: ")

        if dia == "1":
            # verificar repetidos
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Ese paciente ya tiene turno en Lunes.")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay cupos disponibles en Lunes.")

        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ese paciente ya tiene turno en Martes.")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay cupos disponibles en Martes.")

    # Cancelar
    elif opcion == "2":
        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        while dia != "1" and dia != "2":
            dia = input("Día inválido. Ingrese 1 o 2: ")

        nombre = input("Ingrese nombre a cancelar: ")
        while not nombre.isalpha():
            nombre = input("Error. Solo letras: ")

        encontrado = False

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                encontrado = True
            elif lunes2 == nombre:
                lunes2 = ""
                encontrado = True
            elif lunes3 == nombre:
                lunes3 = ""
                encontrado = True
            elif lunes4 == nombre:
                lunes4 = ""
                encontrado = True

        else:
            if martes1 == nombre:
                martes1 = ""
                encontrado = True
            elif martes2 == nombre:
                martes2 = ""
                encontrado = True
            elif martes3 == nombre:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado.")
        else:
            print("No se encontró ese nombre.")

    # Ver agenda
    elif opcion == "3":
        dia = input("Ingrese día (1=Lunes, 2=Martes): ")

        while dia != "1" and dia != "2":
            dia = input("Día inválido. Ingrese 1 o 2: ")

        if dia == "1":
            print("\nAgenda Lunes:")
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        else:
            print("\nAgenda Martes:")
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    # Resúmen
    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\nResumen:")
        print("Lunes -> Ocupados:", ocupados_lunes, "Disponibles:", 4 - ocupados_lunes)
        print("Martes -> Ocupados:", ocupados_martes, "Disponibles:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Hay empate entre ambos días.")

print("Sistema cerrado.")

print()

# EJERCICIO 4

# Variables Iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

# Nombre
nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    nombre = input("Error: Ingrese solo letras: ")

print("Bienvenido agente", nombre)

# Juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print("\nEnergia:", energia, "| Tiempo:", tiempo, "| Cerraduras:", cerraduras_abiertas)
    print("Codigo:", codigo_parcial)

    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Opcion invalida: ")

    # Forzar
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            print("La cerradura se trabo. Se activo la alarma.")
            alarma = True
        else:
            if energia < 40:
                num = input("¡Riesgo! Ingrese numero (1-3): ")
                while not num.isdigit() or int(num) < 1 or int(num) > 3:
                    num = input("Ingrese 1, 2 o 3: ")

                if int(num) == 3:
                    print("¡Se activo la alarma!")
                    alarma = True

            if not alarma:
                cerraduras_abiertas += 1
                print("Abriste una cerradura")

    # Hackear
    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando...")
        for i in range(4):
            print("Paso", i+1)
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("Se abrio una cerradura con el codigo")
                codigo_parcial = ""

    # Descansar
    elif opcion == "3":
        tiempo -= 1
        racha_forzar = 0

        energia += 15

        if alarma:
            energia -= 10
            print("La alarma molesta el descanso")

        if energia > 100:
            energia = 100

        print("Descansaste. Energia:", energia)

    # Bloqueo
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado. Perdiste.")
        break

# Final
print("\nResultado:")

if cerraduras_abiertas == 3:
    print("GANASTE")
elif energia <= 0:
    print("Perdiste por energia")
elif tiempo <= 0:
    print("Perdiste por tiempo")
else:
    print("Perdiste por alarma")

# EJERCICIO 5

# Bienvenido
print("---BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Variables
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_jugador = 15
danio_enemigo = 12
turno_jugador = True

print("\n=== INICIO DEL COMBATE ===")

# Combate
while vida_jugador > 0 and vida_enemigo > 0:

    if turno_jugador:
        print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("Elige acción:")
        print("1) Ataque Pesado")
        print("2) Rafaga Veloz")
        print("3) Curar")

        opcion = input("Opcion: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: Ingrese un numero valido.")
            opcion = input("Opcion: ")

        # Ataque pesado
        if opcion == "1":
            if vida_enemigo < 20:
                danio = danio_jugador * 1.5
                print("¡Golpe critico!")
            else:
                danio = danio_jugador

            vida_enemigo -= danio
            print(f"Atacaste al enemigo por {danio} de daño")

        # Ráfaga veloz
        elif opcion == "2":
            print(">> ¡Inicias una rafaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        # Curar
        elif opcion == "3":
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1

                if vida_jugador > 100:
                    vida_jugador = 100

                print("Te curaste 30 de vida")
            else:
                print("¡No quedan pociones!")

        turno_jugador = False

    # Turno enemigo
    else:
        vida_jugador -= danio_enemigo
        print(">> ¡El enemigo te ataco por 12 puntos!")
        turno_jugador = True
        print("\n=== NUEVO TURNO ===") 

# Resultado final
print("\n--- FIN DEL COMBATE ---")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caido en combate.") 