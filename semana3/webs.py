import requests
import os
import json


from datetime import datetime


tema = os.environ.get("NTFY_TOPIC")


with open("webs.json") as fichero:
    webs = json.load(fichero)


def mandar_mensaje(mensaje):
    if tema:
        requests.post(f"https://ntfy.sh/{tema}", data=mensaje, timeout=10)


def revisar_webs():
    for web in webs:
        url = web["url"]
        nombre = web["nombre"]
        try:
            respuesta = requests.get(url, timeout=5)
            print(f"web {nombre} ({url}) responde con codigo {respuesta.status_code}")
            if respuesta.status_code != 200:
                escribir_log(f"web {nombre} ({url}) responde con {respuesta.status_code}")
                mandar_mensaje(f"web {nombre} ({url}) responde con {respuesta.status_code}")
        except requests.RequestException as e:
            escribir_log(f"web {nombre} ({url}) no responde: {e}")
            mandar_mensaje(f"web {nombre} ({url}) no responde: {e}")


def escribir_log(mensaje):
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("webs.log", "a") as fichero:
        fichero.write(f"{fecha} - {mensaje}\n")


revisar_webs()
