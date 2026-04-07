import hashlib

"/* ponemos un hash */"

while True:
    hash_file = input("Ingrese el hash en sha256: ").strip().lower()
    if len(hash_file) == 64:
        break
    else:
        print("El hash es invalido! debe ser sha256 con 64 carácteres.")


"/* le pedimos al usuario que ingrese donde se encuentra el diccionario */"

dic_file = input("Ingrese la dirección del archivo del diccionario: ")

"/* despues leemos cada palabra que tiene el diccionario*/ "

with open(dic_file, 'r') as file:
    "/* recorremos cada linea del archivo diccionario */"
    "/* el line strip nos elimina espacios en blanco despues o antes del texto o palabra */"
    diccionario = [line.strip() for line in file]
    
    "/* por cada palabra del diccionario calculame el hash */"
    for password in diccionario:

        "/* aca hasheamos cada palabra en sha256 */"
        hash_calculado = hashlib.sha256(password.encode()).hexdigest()

        "/* si el hash calculado coincide con el hash de arriba lo encontramos */"
        if hash_calculado == hash_file:

            print("/* La contraseña original es: " + password)
            break

    else:
        print("/* La contraseña no se encuentra en el diccionario")