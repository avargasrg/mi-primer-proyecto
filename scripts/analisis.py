import csv

with open("../datos/documentos.csv", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo, delimiter=";")

    estados = {}

    for documento in lector:
        estado = documento["Estado"]
        estados[estado] = estados.get(estado, 0) + 1

print("RESUMEN DE DOCUMENTOS")

for estado, cantidad in estados.items():
    print(estado, ":", cantidad)
