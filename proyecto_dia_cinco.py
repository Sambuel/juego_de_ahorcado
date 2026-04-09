from random import choice
import string
## lista de las palabras que se van a adivinar
palabras = ["perla","mochila","perro","guitarra","azucar","escuela","agua","computadora","jirafa","tacos","otorrinolaringologo","sol","llavero","esternocleidomastoideo","llaves","pez"]

## primera funcion que sirve para devolver una palabra al azar
def secretas(mi_lista_palabras):
    return choice(mi_lista_palabras)

## segunda funcion sirve que por cada letra que tenga su guion ejemplo si la palabra tiene 5 letras tendra 5 guiones
def espacios(palabra):
    lista = []
    lista_letras = []
    for letra in palabra:
        lista.append("-") ## el append de cada letra se agrega a la variable lista
        lista_letras.append(letra)
    return lista,lista_letras

## Tercera funcion que es donde ocurre mas la logica, donde hay dos ciclos un for y un while
## El while valida que mientras las vidas sean a lo opuesto de seis se ejecuta en loop lo que hay en ello junto con el input
## el for itera con ayuda del enumerate el indice y el valor del parametro palabra y verifica si letra es exactamente igual a el valor
## y si es asi agrega el valor de la letra en el indice del parametro guiones
def pedir_letra(palabra,guiones,palabra_guiones):
    vidas = 6
    while vidas != 0 :
        letra = input("Ingrese una letra: ").lower().strip(string.punctuation)
        for indice, valor in enumerate(palabra):
            if letra == valor:
                guiones[indice] = letra
        print(guiones)
## condicionales del juego
        if guiones == palabra_guiones:
            print(f"GANASTEEE, TU PALABRA ES: ")
            print(palabra)
            break ## break para parar la ejecucion

        ## si la letra que puso el usuario no esta en la palabra se le resta o quita un punto o vida a la variable vida
        if letra not in palabra:
            vidas -= 1
            print(f"Te equivocaste te quedan {vidas} vidas")
        ## si las vidas son 0 se para el programa
        if vidas == 0:
            print(f"perdiste la palabra era: {palabra} ")




palabra_secreta = secretas(palabras)
guiones,palabras_guiones = espacios(palabra_secreta)
letra = pedir_letra(palabra_secreta,guiones,palabras_guiones)