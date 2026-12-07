#!/usr/bin/env python3
# Proyecto Final Sistemas Operativos - ICC331
# App que muestra ID, nombre y correo de los integrantes

import socket

integrantes = [
    ("10159994", "Oscar Nunez", "oxpr0001@ce.pucmm.edu.do"),
    ("10159172", "Wagner Peter", "wxpc0004@ce.pucmm.edu.do"),
]

print("=" * 45)
print(" Proyecto Final Sistemas Operativos ICC331")
print(" Ejecutando en el equipo:", socket.gethostname())
print("=" * 45)

for matricula, nombre, correo in integrantes:
    print(" ID:     ", matricula)
    print(" Nombre: ", nombre)
    print(" Correo: ", correo)
    print("-" * 45)
