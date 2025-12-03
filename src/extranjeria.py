import csv
from typing import NamedTuple
RegistroExtranjeria = NamedTuple(
    "RegistroExtranjeria", 
            [("distrito",str),
             ("seccion", str),
             ("barrio", str),
             ("pais",str),
             ("hombres", int),
             ("mujeres", int)
            ]
)

def lee_datos_extranjerias(ruta):
    res=[]
    with open(ruta, encoding='utf-8') as f:
        lector =csv.reader(f, delimiter= ',')
        next(lector)
        for distrito, seccion, barrio, pais, hombres, mujeres in lector:
            hombres = int(hombres)
            mujeres = int(mujeres)
            t= RegistroExtranjeria(distrito, seccion, barrio, pais, hombres, mujeres)
            res.append(t)
        return res

lector = lee_datos_extranjerias(r"data\extranjeriaSevilla.csv")

def numero_nacionalidades_distintas(registros):
    res = set()
    for a in registros:
        res.add(a.pais)
    return len(res)

def numero_nacionalidades_distintas2(registros):
    res = {a.pais for a in registros}
    return len(res)

#print(numero_nacionalidades_distintas2(lee_datos_extranjerias(r"data\extranjeriaSevilla.csv")))

def secciones_distritos_con_extranjeros_nacionalidades(registros, paises):
    res = ()
    lista = []
    for a in registros:
        tupla = (a.distrito, a.seccion)
        if a.pais in paises:
            lista.append(tupla)
    return sorted(lista, key=lambda x: x[0])
    

def total_extranjeros_por_pais(registros):
    diccionario = dict()
    for a in registros:
        if a.pais not in diccionario:
            diccionario[a.pais] = a.hombres + a.mujeres
        else:
            diccionario[a.pais] += a.hombres + a.mujeres
    return diccionario

def top_n_extranjeria(registros, n):
    lista = []
    paises = dict()
    for a in registros:
        if a.pais not in paises:
            paises[a.pais] = a.hombres + a.mujeres
        else:
            paises[a.pais] += a.hombres + a.mujeres
    for b,c in paises.items():
        lista.append((b,c))
    return sorted(lista, key=lambda x: x[1], reverse=True)[:n]

def barrio_mas_multicultural(registros):
    lista = []
    info = dict()
    for a in registros:
        if a.barrio not in info:
            info[a.barrio] = a.pais
        else:
            info[a.barrio] += a.pais
    for b, c in info.items():
        lista.append((b, c))
    return max(lista, key=lambda x: len(x[1]))[0]

def barrio_con_mas_extranjeros(registros, tipo):
    lista = []
    info = dict()
    for a in registros:
        if a.barrio not in info:
            info[a.barrio] = 0
        if tipo == None:
            info[a.barrio] += a.hombres + a.mujeres
        elif tipo == "mujeres":
            info[a.barrio] += a.mujeres
        elif tipo == "hombres":
            info[a.barrio] += a.hombres

    for b, c in info.items():
        lista.append((b, c))
    return max(lista, key=lambda x: x[1])[0]

def pais_mas_representado_por_distrito(registros):
    dic = dict()
    ayuda = funcion_auxiliar(lector)
    for distrito, conteos_por_pais in dic.items():
        pais_dominante = max(conteos_por_pais, key=conteos_por_pais.get)
        dic[distrito] = pais_dominante
    return dic

def funcion_auxiliar(registros):
    diccionario2 = dict()
    for a in registros:
        if a.distrito not in diccionario2:
            diccionario2[a.distrito] = {}
            diccionario2[a.distrito][a.pais] = 1
        else:
            diccionario = diccionario2[a.distrito].get(a.pais, 0)
            diccionario2[a.distrito][a.pais] = diccionario + 1
    
    return diccionario2

print(pais_mas_representado_por_distrito(lector))


      
    


