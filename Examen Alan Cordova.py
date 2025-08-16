#Alan Cordova 250199
#se realizaran votaciones en un grupo de 15 personas, cada persona vota por un candidato
#se mostrara la informacion de mayor a menor, el que mas votos tenga sera el ganador
#variables/contadores 
suma = 0 
alumnos = 0
votosH = 0
votosP = 0
votosL = 0

print("H para Hugo, P para Paco y L para Luis")

while alumnos < 15:
    voto = input(f"Para quien es tu voto? ").upper()
    if voto == "H":
        votosH += 1
        alumnos += 1
    elif voto == "P":
        votosP += 1
        alumnos += 1
    elif voto == "L":
        votosL += 1
        alumnos += 1
    else:
        print("Realiza de nuevo tu eleccion, dato erroneo")
        print("")

# Caso de empate triple
if votosH == votosP and votosP == votosL:
    print(f"Empate triple: Hugo, Paco y Luis con {votosH} votos")
else:
   
    if votosH > votosP and votosP > votosL:
        print(f"Jefe Hugo ({votosH}) porcentaje de votos {votosH/15 *100}")
        print(f"Tesorero Paco ({votosP}) porcentaje de votos {votosP/15 *100}")
        print(f"gracias Luis ({votosL}) porcentaje de votos {votosL/15 *100}")
    elif votosH > votosL and votosL > votosP:
        print(f"jefe Hugo ({votosH}) porcentaje de votos {votosH/15 *100}")
        print(f"tesorero Luis ({votosL}) porcentaje de votos {votosL/15 *100}")
        print(f"gracias Paco ({votosP}) porcentaje de votos {votosP/15 *100}")
    elif votosP > votosH and votosH > votosL:
        print(f"jefe Paco ({votosP}) porcentaje de votos {votosP/15 *100}")
        print(f"tesorero Hugo ({votosH}) porcentaje de votos {votosH/15 *100}")
        print(f"gracias Luis ({votosL}) porcentaje de votos {votosL/15 *100}")
    elif votosP > votosL and votosL > votosH:
        print(f"jefe Paco ({votosP}) porcentaje de votos {votosP/15 *100}")
        print(f"tesorero Luis ({votosL}) porcentaje de votos {votosL/15 *100}")
        print(f"gracias Hugo ({votosH}) porcentaje de votos {votosH/15 *100}")
    elif votosL > votosH and votosH > votosP:
        print(f"Jefe Luis ({votosL}) porcentaje de votos {votosL/15 *100}")
        print(f"tesorero Hugo ({votosH}) porcentaje de votos {votosH/15 *100}")
        print(f"gracias Paco ({votosP}) porcentaje de votos {votosP/15 *100}")
    elif votosL > votosP and votosP > votosH:
        print(f"jefe Luis ({votosL}) porcentaje de votos {votosL/15 *100}")
        print(f"tesorero Paco ({votosP} porcentaje de votos {votosP/15 *100})")
        print(f"gracias Hugo ({votosH} porcentaje de votos {votosH/15 *100})")
















