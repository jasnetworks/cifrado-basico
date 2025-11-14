def cifrar_cesar(texto, clave):
    resultado = ""
    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            resultado += chr((ord(char) - base + clave) % 26 + base)
        else:
            resultado += char
    return resultado

def descifrar_cesar(texto, clave):
    return cifrar_cesar(texto, -clave)

if __name__ == "__main__":
    mensaje = input("Texto a cifrar: ")
    clave = int(input("Clave (número): "))

    cifrado = cifrar_cesar(mensaje, clave)
    print("Cifrado:", cifrado)

    print("Descifrado:", descifrar_cesar(cifrado, clave))
