###################################################
# MC102 - Algoritmos e Programação de Computadores
# Laboratório 14 - Batalha na Ponte de Piltover II
# Nome: Victor kenzo bae
# RA: 257474
###################################################

"""
Função para determinar o resultado da batalha. Os argumentos
correspondem aos parâmetros que descrevem cada personagem, e
aos inteiros vj, ve, fj, b e ge, representando respectivamente
a vida atual da Jinx, a vida atual do Ekko, o número de vezes
em que a Jinx usou a habilidade de fuga, o tempo desde que uma
bomba foi plantada e o número de golpes do Ekko desde o inicio
ou desde o último golpe critico. A função deve retornar True
se a Jinx pode vencer a batalha ou False, caso contrário.
Os argumentos e o retorno dessa função podem ser alterados,
mas a função deve ser implementada de forma recursiva.

IMPORTANTE: A submissão de um programa sem uma FUNÇÃO RECURSIVA válida
            implementada será considerada TENTATIVA DE FRAUDE.
"""

def main():
    Vj, Ve, Dj, De, Rj, Re, Fj, Db, Tb, Ce = list(map(int, input().split()))
    if batalha(Vj, Ve, Dj, De, Rj, Re, Fj, Db, Tb, Ce, Vj, Ve, 0, 0, 0):
        print("Jinx pode vencer")
    else:
        print("Ekko sempre vence")

memo = {}

def batalha(Vj, Ve, Dj, De, Rj, Re, Fj, Db, Tb, Ce, vj, ve, fj, b, ge):
    if vj <= 0: return False
    if ve <= 0: return True

    estado = (vj, ve, fj, b, ge)
    if estado in memo: return memo[estado]

    ve_atual = ve
    b_atualizado = b

    if b > 0:
        if b == Tb:
            ve_atual -= Db
            b_atualizado = 0
        else: b_atualizado += 1

    if ve_atual <= 0:
        memo[estado] = True
        return True

    ve_depois_ataque_jinx = ve_atual - Dj
    if ve_depois_ataque_jinx <= 0:
        memo[estado] = True
        return True
    
    ve_depois_cura_ekko = min(ve_depois_ataque_jinx + Re, Ve)
    ge_novo = ge + 1
    dano_ekko = De * (2 if Ce > 0 and ge_novo % Ce == 0 else 1)
    vj_depois_ataque_ekko = vj - dano_ekko
    
    if batalha(Vj, Ve, Dj, De, Rj, Re, Fj, Db, Tb, Ce, vj_depois_ataque_ekko, ve_depois_cura_ekko, fj, b_atualizado, ge_novo):
        memo[estado] = True
        return True

    if fj < Fj:
        vj_curado = min(vj + Rj, Vj)
        ve_depois_cura_ekko_fuga = min(ve_atual + Re, Ve)
        vj_depois_ataque_ekko_fuga = vj_curado - dano_ekko 
        
        if batalha(Vj, Ve, Dj, De, Rj, Re, Fj, Db, Tb, Ce, vj_depois_ataque_ekko_fuga, ve_depois_cura_ekko_fuga, fj + 1, b_atualizado, ge_novo):
            memo[estado] = True
            return True

    if b_atualizado == 0:
        ve_depois_cura_ekko_bomba = min(ve_atual + Re, Ve)
        vj_depois_ataque_ekko_bomba = vj - dano_ekko
        if batalha(Vj, Ve, Dj, De, Rj, Re, Fj, Db, Tb, Ce, vj_depois_ataque_ekko_bomba, ve_depois_cura_ekko_bomba, fj, 1, ge_novo):
            memo[estado] = True
            return True
    memo[estado] = False
    return False


main()