"""Comprueba los dos libros y las exportaciones del ejercicio. Solo usa Python 3.10+."""

import csv
import json
import math
import re
import statistics
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "datos"


def exigir(condicion, motivo):
    if not condicion:
        raise ValueError(motivo)


def leer_csv(ruta):
    with (DATOS / ruta).open(encoding="utf-8-sig", newline="") as archivo:
        return list(csv.reader(archivo))


def comprobar_libro(nombre, casos, mapa, resuelto):
    """Lee el paquete XLSX sin volver a guardarlo para conservar el lienzo de Copilot."""
    with ZipFile(RAIZ / "excel" / nombre) as libro:
        exigir(libro.testzip() is None, f"{nombre} está dañado")

        def xml(ruta):
            return ET.fromstring(libro.read("xl/" + ruta + ".xml"))

        cadenas = ["".join(s.itertext()) for s in xml("sharedStrings")]

        def valor(celda):
            v = celda.findtext("{*}v", "")
            return cadenas[int(v)] if celda.get("t") == "s" else v

        inicio = xml("worksheets/sheet1")
        mensaje = valor(inicio.find('.//{*}c[@r="B7"]'))
        guia = (RAIZ / "README.md").read_text(encoding="utf-8")
        exigir(bool(mensaje) and mensaje in guia, f"Revisar el mensaje de {nombre}")
        for i, tabla, rango in [(1, "Casos", "A5:L14591"), (2, "Mapa", "N5:P38")]:
            t = xml(f"tables/table{i}")
            exigir((t.get("name"), t.get("ref")) == (tabla, rango), f"Revisar {tabla}")

        with libro.open("xl/worksheets/sheet2.xml") as hoja:
            vistas = set()
            for _, fila in ET.iterparse(hoja, events=["end"]):
                if not fila.tag.endswith("}row"):
                    continue
                n = int(fila.get("r"))
                if 5 <= n <= 14591:
                    vistas.add(n)
                    celdas = {c.get("r")[:-len(str(n))]: valor(c) for c in fila.findall("{*}c")}
                    exigir([celdas[c] for c in "ABCDEFGHIJKL"] == casos[n - 5],
                           f"{nombre} difiere de casos.csv en la fila {n}")
                    if n <= 38:
                        exigir([celdas[c] for c in "NOP"] == mapa[n - 5],
                               f"{nombre} difiere de contornos.csv en la fila {n}")
                fila.clear()
            exigir(len(vistas) == len(casos), f"Faltan filas en {nombre}")

        wb = xml("workbook")
        hojas = [h.get("name") for h in wb.findall(".//{*}sheet")]
        esperadas = ["Inicio", "Base"] + (["EDA 2026"] if resuelto else [])
        exigir(hojas == esperadas, f"Revisar las hojas de {nombre}")
        if resuelto:
            refs = {n.text for n in wb.findall(".//{*}definedName")
                    if n.get("name", "").startswith("_xlchart")}
            exigir(refs == {"Base!A5:L14591", "Base!N5:P38"}, "Revisar vínculos del tablero")
            lienzo = xml("charts/chartEx1").findtext(".//{*}artifact", "")
            exigir("drawGrid" in lienzo and "drawMap" in lienzo, "No se encontró el lienzo")
    print(f"OK  {nombre} coincide con los CSV y el mensaje de la guía")


def semanas(filas):
    totales = [[0] * 6 for _ in range(26)]
    for fila in filas:
        for i, valor in enumerate(fila[3:9]):
            totales[int(fila[0]) - 1][i] += int(valor)
    consecutivas = 0
    for valores in totales:
        logs = [math.log1p(v) for v in valores[:5]]
        margen = 2.7764451051977987 * statistics.stdev(logs) / math.sqrt(5)
        limite = math.expm1(statistics.mean(logs) + margen)
        consecutivas = consecutivas + 1 if valores[5] > limite else 0
        yield valores[5], round(limite, 1), consecutivas


def main():
    casos = leer_csv("casos.csv")
    mapa = leer_csv("mapa/contornos.csv")
    exigir(len(casos) == 14587 and len(mapa) == 34, "Tamaño de las tablas inesperado")
    for archivo, resuelto in [("Practica_EDA.xlsx", False), ("EDA_Copilot.xlsx", True)]:
        comprobar_libro(archivo, casos, mapa, resuelto)

    nombres = {codigo: nombre for nombre, codigo, _ in mapa[1:]}
    exigir(len(nombres) == len(set(nombres.values())) == 33, "Revisar territorios")
    topo = json.loads((DATOS / "mapa/col_departamentos_inset_nacional.topojson").read_text())
    geometrias = topo["objects"]["master_departamentos_inset"]["geometries"]
    exigir(Counter(g["properties"]["divipola_dep"] for g in geometrias) ==
           Counter(nombres.keys()), "Los códigos del TopoJSON difieren de la tabla Mapa")
    for nombre, codigo, ruta in mapa[1:]:
        exigir(re.fullmatch(r"[0-9]{2}", codigo), f"Código inválido en {nombre}")
        exigir(re.fullmatch(r"(M\d+,\d+( \d+,\d+){2,}Z)+", ruta), f"Ruta inválida en {nombre}")
        exigir(all(int(x) <= 504 and int(y) <= 684 for x, y in re.findall(r"(\d+),(\d+)", ruta)),
               f"Coordenadas fuera del lienzo en {nombre}")

    edades = {f"{i} a {i+4}" for i in range(0, 80, 5)} | {"80 y más"}
    registros = casos[1:]
    claves = set()
    for i, fila in enumerate(registros, start=2):
        semana, nombre, edad = fila[:3]
        codigo = fila[-1]
        exigir(nombres.get(codigo) == nombre, f"Código inconsistente en la fila {i}")
        exigir(1 <= int(semana) <= 26 and edad in edades, f"Semana o edad inválida en la fila {i}")
        exigir(all(v.isdecimal() for v in fila[3:11]), f"Recuento inválido en la fila {i}")
        exigir(int(fila[8]) == int(fila[9]) + int(fila[10]), f"Total incorrecto en la fila {i}")
        claves.add((int(semana), codigo, edad))
    exigir(len(claves) == 26 * 33 * 17, "Faltan combinaciones o existen duplicados")
    print("OK  14.586 filas únicas, 33 territorios, 17 grupos de edad y 26 semanas")

    meta = [f for f in registros if f[-1] == "50"]
    menores = [f for f in meta if f[2] == "0 a 4"]
    exigir(list(semanas(registros))[-1] == (3890, 4214.5, 0), "Revisar total nacional")
    exigir(list(semanas(meta))[-1] == (143, 108.3, 3), "Revisar Meta")
    exigir(list(semanas(menores))[-4:] == [(40, 37.0, 1), (55, 38.8, 2),
                                            (67, 34.9, 3), (78, 34.8, 4)], "Revisar Meta de 0 a 4")
    exigir(next(f for f in menores if f[0] == "26")[9:11] == ["42", "36"], "Revisar pirámide")
    print("OK  Controles nacionales y del Meta, incluidos los límites de las semanas 23 a 26")


if __name__ == "__main__":
    main()
