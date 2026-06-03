from flask import Flask, render_template, request, redirect

# --- Configuración de la aplicación ---
# crear la aplicación Flask
app = Flask(__name__)
# archivo donde se almacenan los datos
ARCHIVO = "baseDatos.txt"

# --- Funciones auxiliares ---
def leer_alumnos():

    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return [linea.strip() for linea in f if linea.strip()]



def guardar_alumnos(lista):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for alumno in lista:
            f.write(alumno + "\n")



def guardar_alumnos(lista):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for alumno in lista:
            f.write(alumno + "\n")