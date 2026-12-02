import psutil
import os
import requests


tema = os.environ.get("NTFY_TOPIC")
porcentaje_ram = psutil.virtual_memory().percent
porcentaje_disco = psutil.disk_usage('/').percent
porcentaje_cpu = psutil.cpu_percent(interval=1)


def revisar(nombre, porcentaje):
    print(f"Uso de {nombre}: {porcentaje:.1f}%")
    if porcentaje > 80 and tema:
        requests.post(f"https://ntfy.sh/{tema}", data=f"Uso de {nombre} alto: {porcentaje:.1f}%", timeout=10)


revisar("RAM", porcentaje_ram)
revisar("DISCO", porcentaje_disco)
revisar("CPU", porcentaje_cpu)
