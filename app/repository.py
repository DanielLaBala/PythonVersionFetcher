from models.date import Date
from models.version_data import VersionData

file = "data/datos.csv"

versiones = {}

def add(key: str, version: VersionData):
    versiones[key] = version

def get(key) -> VersionData:
    if key in versiones:
        return versiones[key]
    else:
        return None

def load():
    with open(file, "r") as f:
        extract_data(f)
        

def extract_data(file):
    lineas = file.readlines()
    for linea in lineas:
        linea_separada = linea.split(",")
            
        version_key = linea_separada[0]
        day_lanzamiento = linea_separada[1]
        month_lanzamiento = linea_separada[2]
        year_lanzamiento = linea_separada[3]
        day_directo = linea_separada[4]
        month_directo = linea_separada[5]
        year_directo = linea_separada[6].strip()

        fecha_lanzamiento = Date(day=day_lanzamiento, month=month_lanzamiento, year=year_lanzamiento)
        fecha_directo = Date(day=day_directo, month=month_directo, year=year_directo)

        version = VersionData(fecha_lanzamiento=fecha_lanzamiento, fecha_directo=fecha_directo)

        add(key=version_key, version=version) 