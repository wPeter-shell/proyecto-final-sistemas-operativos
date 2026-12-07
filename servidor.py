#!/usr/bin/env python3
# Servicio TCP - Proyecto Final Sistemas Operativos
# Oscar Nunez 10159994 y Wagner Peter

import os
import sys
import time
import socket
import signal
import logging

PUERTO = int(os.environ.get("PUERTO", "9090"))
LOG_FILE = os.environ.get("LOG_FILE", "/var/log/tcpservicio/acceso.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler(sys.stdout)]
)

corriendo = True
memoria = []

def manejar_senal(signum, frame):
    global corriendo
    nombre = signal.Signals(signum).name
    logging.info("Recibida senal %s, cerrando el servicio", nombre)
    corriendo = False

signal.signal(signal.SIGTERM, manejar_senal)
signal.signal(signal.SIGINT, manejar_senal)

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", PUERTO))
servidor.listen(5)
servidor.settimeout(1)
logging.info("Servicio iniciado, escuchando en el puerto %d", PUERTO)

while corriendo:
    try:
        cliente, direccion = servidor.accept()
    except socket.timeout:
        continue

    logging.info("Conexion desde %s:%d", direccion[0], direccion[1])
    try:
        datos = cliente.recv(1024)
        if not datos:
            logging.warning("Conexion de %s cerrada sin datos", direccion[0])
        else:
            texto = datos.decode(errors="replace").strip()
            logging.info("Datos de %s: %s", direccion[0], texto)

            # Pruebas para demostrar los limites de systemd
            if texto == "memoria":
                memoria.append("x" * (30 * 1024 * 1024))
                logging.warning("Prueba: usando %d MB extra", len(memoria) * 30)
            elif texto == "cpu":
                logging.warning("Prueba: usando CPU por 30 segundos")
                fin = time.time() + 30
                while time.time() < fin:
                    pass

            cliente.sendall(b"OK recibido\n")
    except Exception as e:
        logging.error("Error con el cliente %s: %s", direccion[0], e)
    finally:
        cliente.close()

servidor.close()
logging.info("Servicio detenido correctamente")
