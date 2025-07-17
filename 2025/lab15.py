###################################################
# MC102 - Algoritmos e Programação de Computadores
# Laboratório 15 - Guardiões da Galáxia
# Nome: Victor kenzo bae
# RA: 257474
###################################################

'''
Função para simular o caminho percorrido pelos Guardiões da Galáxia, 
essa função deve ser implementada de forma recursiva. A função recebe 
a matriz representando o mapa, a posição (i,j) da nave, os locais
visitados e os saltos. A função deve retornar a quantidade de itens
capturados pelos Guardiões.

Os argumentos e o retorno dessa função podem ser alterados, mas a 
função deve ser implementada de forma recursiva.

IMPORTANTE: A submissão de um programa sem uma FUNÇÃO RECURSIVA válida
            implementada será considerada TENTATIVA DE FRAUDE.
'''


def main():
    # Leitura da entrada
    n = int(input())
    mapa = [list(input()) for _ in range(n)]

    # Simulação do jogo
    start_i, start_j = -1, -1
    saltos = {}
    for r in range(n):
        for c in range(len(mapa[r])):
            char = mapa[r][c]
            if char == 'N':
                start_i, start_j = r, c
            elif char.isdigit():
                if char not in saltos:
                    saltos[char] = []
                saltos[char].append((r, c))

    visitados = set()
    total_itens = captura(mapa, start_i, start_j, visitados, saltos)

    print(total_itens)
    
def captura(mapa, i, j, visitados, saltos):
    if not (0 <= i < len(mapa) and 0 <= j < len(mapa[0])) or \
       (i, j) in visitados or \
       mapa[i][j] == '#':
        return 0

    visitados.add((i, j))

    itens_encontrados = 0
    char_atual = mapa[i][j]

    if char_atual == '*': itens_encontrados = 1

    itens_encontrados += captura(mapa, i + 1, j, visitados, saltos)  # Baixo
    itens_encontrados += captura(mapa, i - 1, j, visitados, saltos)  # Cima
    itens_encontrados += captura(mapa, i, j + 1, visitados, saltos)  # Direita
    itens_encontrados += captura(mapa, i, j - 1, visitados, saltos)  # Esquerda

    if char_atual.isdigit():
        ponto_A, ponto_B = saltos[char_atual]
        
        if (i, j) == ponto_A: destino_i, destino_j = ponto_B
        else: destino_i, destino_j = ponto_A
        
        itens_encontrados += captura(mapa, destino_i, destino_j, visitados, saltos)

    return itens_encontrados


main()