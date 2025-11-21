import csv
from typing import NamedTuple 
from typing import List
from datetime import datetime
from datetime import date


Ingrediente = NamedTuple("Ingrediente",
					[("nombre",str),
					 ("cantidad",float),
					 ("unidad",str)])
						 

Receta = NamedTuple("Receta", 
                    [("denominacion", str),
                     ("tipo", str),
                     ("dificultad", str),
                     ("ingredientes", List[Ingrediente]),
                     ("tiempo", int),
                     ("calorias", int),
                     ("fecha", date),
                     ("precio", float)])

def lee_recetas(fichero_csv):
    with open(fichero_csv, encoding='utf-8') as f:
        lector = csv.reader(f,delimiter=';')
        next(lector)
        recetas = []
        for denominacion, tipo, dificultad, ingredientes, tiempo, calorias, fecha, precio in lector:
            denominacion = str(denominacion)
            tipo = str(tipo)
            dificultad = str(dificultad)
            ingredientes = parsea_ingrediente(ingredientes)
            tiempo = datetime.strptime(tiempo, '%M').time
            calorias = int(calorias)
            fecha = datetime.strptime(fecha, '%d/%m/%Y').date
            precio = float(precio.replace(',','.'))
            tupla = Receta(denominacion, tipo, dificultad, ingredientes, tiempo, calorias, fecha, precio)
            recetas.append(tupla)
        return(recetas)
    

#pasta-200-gr,carne picada-250-gr,tomate frito-150-gr,cebolla-0.5-u,dientes ajo-4-u
def parsea_ingredientes(datos):
    lista = []
    if len(datos) == 0:
        return lista
    else:
        ingredie = datos.split(',')
        for a in ingredie:
            lista.append(a)
    return lista


def parsea_ingrediente(datos):
    lista = []
    if len(datos) == 0:
        return lista
    else:
        ingredie = datos.split('-')
        for a in ingredie:
            lista.append(a)
    return lista





'''
Ingrediente = NamedTuple("Ingrediente",
					[("nombre",str),
					 ("cantidad",float),
					 ("unidad",str)])
'''