from extranjeria import *



def test_lee_datos_extranjeria():
    print("leyendo archivos...")
    print(f"se han leído {len(lector)} archivos")
    print (lector)
   

if __name__ == "__main__":
    lector = lee_datos_extranjerias(r"data\extranjeriaSevilla.csv")
    test_lee_datos_extranjeria()
print("--------------------------------------------------------------------------------------------------------")
def test_secciones_distritos_con_extranjeros_nacionalidades():
    informacion = secciones_distritos_con_extranjeros_nacionalidades(lector, {'MARRUECOS', 'ANGOLA'})
    print("Leyendo datos...")
    print(f"Se han leído {len(informacion)} datos")
    print(informacion)

if __name__ == "__main__":
    test_secciones_distritos_con_extranjeros_nacionalidades()

print("--------------------------------------------------------------------------------------------------------")

def test_total_extranjeros_por_pais():
    informacion = total_extranjeros_por_pais(lector)
    print("Ajustando diccionario...")
    print("leyendo archivos...")
    print(informacion)

if __name__ == "__main__":
    test_total_extranjeros_por_pais()

print("--------------------------------------------------------------------------------------------------------")

def test_top_n_extranjeria():
    informacion = top_n_extranjeria(lector, 5)
    print("leyendo datos...")
    print(f"los 3 países con mas extranjeros en Sevilla son: {informacion}")

if __name__ == "__main__":
    test_top_n_extranjeria()

print("--------------------------------------------------------------------------------------------------------")

def test_barrio_mas_multicultural():
    informacion = barrio_mas_multicultural(lector)
    print(f"El barrio más multicultural de Sevilla es {informacion}")

if __name__ == "__main__":
    test_barrio_mas_multicultural()

print("--------------------------------------------------------------------------------------------------------")

def test_barrio_con_mas_extranjeros():
    info1 = barrio_con_mas_extranjeros(lector, "hombres")
    info2 = barrio_con_mas_extranjeros(lector, "mujeres")
    print(f"el barrio con mas mujeres extranjeras es {info2}")
    print(f"el barrio con mas hombres extranjeros es {info1}")

if __name__ == "__main__":
    test_barrio_con_mas_extranjeros()