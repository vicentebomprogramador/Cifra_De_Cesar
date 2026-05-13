alfabeto = "abcdefghijklmnopqrstuvwxyz"

def cifra_cesar(texto, chave):
    resultado = ""

    for letra in texto:
        if letra.lower() in alfabeto:
            posicao = alfabeto.index(letra.lower())
            nova_posicao = (posicao + chave) % 26
            nova_letra = alfabeto[nova_posicao]

            if letra.isupper():
                resultado += nova_letra.upper()
            else:
                resultado += nova_letra
        else:
            resultado += letra  

    return resultado

while True:
 mensagem = input("Digite a mensagem: ")
 chave = int(input("Digite a chave: "))


 print("Mensagem criptografada:", cifra_cesar(mensagem, chave))       