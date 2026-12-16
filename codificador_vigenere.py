# Programa que utilizando uma chave informado pelo usuário, criptografa o texto presente em conteudo.txt utilizando cifra de Vigenére

from pathlib import Path

ALFABETO = "abcdefghijklmnopqrstuvwxyz"

texto_a_codificar = Path(r"C:\Users\Usuario\Desktop\AC_Kauã\Projetos\cifra_de_vigenere\texto_a_codificar.txt")

texto_codificado = Path(r"C:\Users\Usuario\Desktop\AC_Kauã\Projetos\cifra_de_vigenere\texto_codificado.txt")

texto_decodificado = Path(r"C:\Users\Usuario\Desktop\AC_Kauã\Projetos\cifra_de_vigenere\texto_decodificado.txt")


validacao_chave = False
erro = 0


while validacao_chave == False:


    chave = input("INSIRA A CHAVE DA CRIPTOGRAFIA: ")
    
    for caractere in chave:

        if caractere not in ALFABETO:
            erro += 1


    if erro == 0:
        validacao_chave = True

    if erro >= 1:
        print("CHAVE INVÁLIDA - CHAVES PODEM CONTER APENAS LETRAS")
        erro = 0


        
codificar_decodificar = input("Codificar = [1] Decodificar = [2] ")

while codificar_decodificar not in "12":
    print("OPÇÃO INVÁLIDA")
    codificar_decodificar = input("Codificar = [1] Decodificar = [2] ")



if int(codificar_decodificar) == 1:

    conteudo = texto_a_codificar
    destino = texto_codificado

if int(codificar_decodificar) == 2:

    conteudo = texto_codificado
    destino = texto_decodificado


# Abre o arquivo com o conteúdo para leitura e o converte em uma string
with open(conteudo, "r", encoding="utf-8") as arquivo:
    texto = arquivo.read()
    texto = texto.strip()


# Converte a chave e a string do texto para seus códigos númericos
def conversao_numerica_chave_texto(chave, texto):
    chave_numerica = []
    texto_numerico = []
    maiuscula = []
    for caracter in chave:
        numero = ALFABETO.index(caracter)
        chave_numerica.append(numero)

    for letra in texto:
        
        if letra.lower() not in ALFABETO:
            texto_numerico.append(letra)
            maiuscula.append(letra.isupper())
            continue
        
        if letra == " ":
            texto_numerico.append(" ")
            maiuscula.append(letra.isupper())
            continue

        maiuscula.append(letra.isupper())

        codigo = ALFABETO.index(letra.lower())
        
        texto_numerico.append(codigo)

    return chave_numerica, texto_numerico, maiuscula


# Aplica a regra de codificação ao texto numérico
def codificacao_vigenere(chave_numerica, texto_numerico, codificar_decodificar):
    contador = 0
    cifra_numerica = []
    
    for c in range(0, len(texto_numerico)):

        if texto_numerico[c] == " ":
            cifra_numerica.append(" ")
            continue
        
        if type(texto_numerico[c]) != int:
            cifra_numerica.append(texto_numerico[c])
            continue

        # Codifica somando o valor da chave ao do texto        
        if int(codificar_decodificar) == 1:
            cifra_numerica.append((chave_numerica[contador] + texto_numerico[c]) % 26)
            contador += 1
        
        # Decodifica subtraindo o valor da chave do texto
        if int(codificar_decodificar) == 2:
            cifra_numerica.append((texto_numerico[c] - chave_numerica[contador]) % 26)
            contador += 1

        if contador >= len(chave_numerica):
            contador = 0

    return cifra_numerica


def conversao_em_texto(cifra_numerica):
    contador = 0
    cifra = []
    
    for codigo in cifra_numerica:
        
        if type(codigo) != int:
            cifra.append(codigo)
            contador += 1
            continue
        
        if codigo == " ":
            cifra.append(" ")
            contador += 1
            continue
        
        letra = ALFABETO[codigo]

        if maiuscula[contador] == True:
            letra = letra.upper()
    
        
        cifra.append(letra)


        contador += 1


    return cifra


chave_numerica, texto_numerico, maiuscula = conversao_numerica_chave_texto(chave, texto)


cifra_numerica = codificacao_vigenere(chave_numerica, texto_numerico, codificar_decodificar)


cifra = conversao_em_texto(cifra_numerica)

titulo = "Dados da operação"
linha = "=-"*60

print(linha)
print(f"{titulo:^120}")
print(linha)
print(f"""
Chave = {chave}
Chave numérica = {chave_numerica}

Texto = {texto}
Texto numérico = {texto_numerico}

Cifra = {"".join(cifra)}
Cifra numérica {cifra_numerica}
""")
print(linha)


if codificar_decodificar == 1:

    print(f"Texto presente em {conteudo} foi criptografado e gravado em {destino}, utilizando a chave {chave}")

if codificar_decodificar == 2:

    print(f"Texto presente em {conteudo} foi descriptografado e gravado em {destino}, utilizando a chave {chave}")


with open(destino, "w", encoding="utf-8") as arquivo:
    arquivo.write("".join(cifra))


while True:
    encerrar = int(input("Para encerrar aplicação digite [1]"))
    if encerrar == 1:
        break








    





