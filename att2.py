#Atividade 2 Alg.Est.Dados 
#Primeiro passo criar funcao que cria o tabuleiro.

import random

def Ctab():

    while True:

        try:

            tamanhoC = int(input("Digite o tamanho da Caverna: "))

            if tamanhoC >= 5 and tamanhoC <= 10:

                tab = [["□"] * tamanhoC for i in range(tamanhoC)]

                return tab

            else:
                print("Digite um número entre 5 e 10!")

        except:
            print("Digite apenas números!")
#Teste
'''
tabuleiro = Ctab()
for linha in tabuleiro:
    print(" ".join(linha))
'''

def Psaida(tab):
    tamanho = len(tab)

    while(True):

        linha = random.randint(0, tamanho - 1)
        coluna = random.randint(0, tamanho - 1)

        if (linha != 0 or coluna != 0) and tab[linha][coluna] == "□":

            tab[linha][coluna] = "S"

            return linha, coluna

#Teste
'''
tabuleiro = Ctab()
Psaida(tabuleiro)
for linha in tabuleiro:
    print(" ".join(linha))
'''
def Pabis(tab):
    tamanho = len(tab)
    quant = random.randint(3,6)
    for i in range(quant):
        while(True):
            linha = random.randint(0,tamanho -1)
            coluna = random.randint(0,tamanho -1)

            if (linha != 0 or coluna != 0) and tab[linha][coluna] == "□":
                tab[linha][coluna] = "A"
                break

#Teste
'''
tabuleiro =Ctab()
Psaida(tabuleiro)
Pabis(tabuleiro)
for linha in tabuleiro:
    print(" ".join(linha))
'''    

def Pmarca(tab):
    tamanho = len(tab)
    quant = random.randint(5,8)
    for i in range(quant):
        while(True):
            linha = random.randint(0,tamanho -1)
            coluna = random.randint(0,tamanho -1)
           
            if (linha != 0 or coluna != 0) and tab[linha][coluna] == "□":
                tab[linha][coluna] = "M"
                break

#teste
'''
tabuleiro =Ctab()
Psaida(tabuleiro)
Pabis(tabuleiro)
Pmarca(tabuleiro)
for linha in tabuleiro:
    print(" ".join(linha))            
'''

def Tabvisivel(tab):
   tamanho = len(tab)
   visivel = [["?"]* tamanho for i in range(tamanho)] 
   return visivel

def jogadas(tab, visivel, saidaLinha, saidaColuna):
    linha = int(input("Digite uma posição: "))
    coluna = int(input("Digite outra posição: "))

    tamanho = len(tab)
    while linha < 0 or linha >= tamanho:
        linha = int(input("Posição invalida digite novamente: "))
    while coluna  < 0 or coluna >= tamanho:
        coluna = int(input("Posição invalida digte novamente: "))
    
        
   
    while visivel[linha][coluna] != "?":
        linha = int(input("Digite uma posição: "))
        coluna = int(input("Digite outra posição: "))
        while linha < 0 or linha >= tamanho:
            linha = int(input("Posição inválida! Digite novamente: "))
        while coluna < 0 or coluna >= tamanho:
            coluna = int(input("Posição inválida! Digite novamente: "))    
    
    visivel[linha][coluna] = tab[linha][coluna] 
    
    if tab[linha][coluna] == "S":
        print("Voce Venceu !!!!")
        return "Vitoria"
    elif tab[linha][coluna] == "A":
        print("Voce caiu no Abismo!!!!")
        return "Derrota"
    elif tab[linha][coluna] == "M":
        print("Voce achou uma marcação!!!!")

        dicaL = ""
        dicaC = ""

        if saidaLinha  > linha :
            dicaL = "Baixo"
        elif saidaLinha < linha :
            dicaL = "Cima"

        if saidaColuna > coluna:
            dicaC = "Direita"
        elif saidaColuna < coluna:
            dicaC = "Esquerda"  

        if dicaL != "" and dicaC != "":    
            print(f"A saída está mais para {dicaL} e {dicaC}")

        elif dicaL != "":
            print(f"A saída está mais para {dicaL}") 

        elif dicaC != "":
            print(f"A saída está mais para {dicaC}")



        return "Continua"
    else: 
        print("Este corredor esta vazio!!!")
        return "Continua"
    


    


    
tabuleiro = Ctab()

saidaLinha, saidaColuna = Psaida(tabuleiro)
Pabis(tabuleiro)
Pmarca(tabuleiro)

visivel = Tabvisivel(tabuleiro)
visivel[0][0] = "□"

while True:

    print("\n=== CAVERNA PERDIDA ===\n")

    for linha in visivel:
        print(" ".join(linha))

    resultado = jogadas(tabuleiro, visivel, saidaLinha, saidaColuna)

    if resultado == "Vitoria":
        print("\nFim de jogo!")
        print("\n=== TABULEIRO FINAL ===\n")

        for linha in tabuleiro:
            print(" ".join(linha))

        break

    elif resultado == "Derrota":
        print("\nFim de jogo!")
        print("\n=== TABULEIRO FINAL ===\n")

        for linha in tabuleiro:
            print(" ".join(linha))

        break
