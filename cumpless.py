from db import obtener_cumpleaneros
from template import generar_html
from email_sender import enviar_correo


def ejecutar():

    usuarios = obtener_cumpleaneros()

    if not usuarios:
        print("No hay cumpleaños hoy")
        return

    for nombre, correo in usuarios:

        html = generar_html(nombre)
        enviar_correo(correo, nombre, html)


if __name__ == "__main__":
    ejecutar()