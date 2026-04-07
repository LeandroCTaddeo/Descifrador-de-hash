# SHA-256 Hash Cracker (Dictionary Attack)

## Descripción

Este proyecto consiste en una herramienta desarrollada en Python que permite realizar un ataque de diccionario sobre un hash SHA-256, con el objetivo de recuperar la contraseña original si se encuentra dentro de una lista de palabras.

El programa solicita al usuario un hash SHA-256 válido y un archivo de diccionario, y luego compara el hash de cada palabra hasta encontrar una coincidencia.

Este tipo de técnica es utilizada en análisis de seguridad para evaluar la fortaleza de contraseñas y la exposición ante ataques de fuerza bruta o diccionario.

---

## Funcionamiento

1. El usuario ingresa un hash en formato SHA-256.
2. El programa valida que el hash tenga 64 caracteres.
3. Se solicita la ruta de un archivo de diccionario.
4. El script lee cada palabra del archivo.
5. Para cada palabra:
   - Calcula su hash SHA-256
   - Lo compara con el hash ingresado
6. Si hay coincidencia, se muestra la contraseña original.

---

## Tecnologías utilizadas

- Python 3
- Librería estándar:
  - `hashlib`

---
