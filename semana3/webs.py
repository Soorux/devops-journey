import requests
import os


tema = os.environ.get("NTFY_TOPIC")


webs = [
    "https://soorux.github.io",
    "https://github.com",
    "https://una-que-no-existe.com",
]


def mandar_mensaje(mensaje):
    if tema:
        requests.post(f"https://ntfy.sh/{tema}", data=mensaje, timeout=10)


def revisar_webs():
    for url in webs:
        try:
            respuesta = requests.get(url, timeout=5)
            print(f"web {url} responde con codigo {respuesta.status_code}")
            if respuesta.status_code != 200:
                mandar_mensaje(f"web {url} responde con {respuesta.status_code}")
        except requests.RequestException as e:
            mandar_mensaje(f"web {url} no responde: {e}")


revisar_webs()
