# Gerador de senhas fortes
#
# Por que usar "secrets" e não "random"?
# O random é ótimo para jogos, mas os números dele podem ser previstos.
# O secrets foi feito para segurança, então é o certo para criar senhas!

import math
import secrets
import string

TAMANHO_MINIMO = 8
TAMANHO_MAXIMO = 64
SIMBOLOS = '!@#$%&*()-_=+?'


def gerar_senha(tamanho, usar_numeros=True, usar_simbolos=True):
    """Cria uma senha com pelo menos um caractere de cada tipo escolhido."""
    grupos = [string.ascii_lowercase, string.ascii_uppercase]
    if usar_numeros:
        grupos.append(string.digits)
    if usar_simbolos:
        grupos.append(SIMBOLOS)

    # Primeiro, um caractere de cada grupo (para garantir que todos aparecem)
    senha = []
    for grupo in grupos:
        senha.append(secrets.choice(grupo))

    # Depois, completa o resto misturando todos os grupos
    todos = ''.join(grupos)
    while len(senha) < tamanho:
        senha.append(secrets.choice(todos))

    # Embaralha, senão a senha sempre começaria com letra minúscula
    secrets.SystemRandom().shuffle(senha)
    return ''.join(senha)


def calcular_forca(senha):
    """Classifica uma senha ALEATÓRIA pela entropia, medida em bits.

    Cada bit a mais dobra a quantidade de tentativas para adivinhar a senha.
    Conta (aproximada): tamanho * log2(quantidade de caracteres possíveis)
    """
    possiveis = 0
    for grupo in [string.ascii_lowercase, string.ascii_uppercase, string.digits, SIMBOLOS]:
        if any(caractere in grupo for caractere in senha):
            possiveis += len(grupo)

    bits = len(senha) * math.log2(possiveis)

    if bits < 60:
        return 'FRACA', bits
    elif bits < 80:
        return 'BOA', bits
    else:
        return 'FORTE', bits


def pedir_numero(pergunta, minimo, maximo):
    while True:
        try:
            numero = int(input(pergunta))
        except ValueError:
            print('Ops! Digite um número inteiro.')
            continue

        if minimo <= numero <= maximo:
            return numero
        print(f'O número precisa ficar entre {minimo} e {maximo}.')


def pedir_sim_ou_nao(pergunta):
    while True:
        resposta = input(pergunta).strip().lower()
        if resposta in ['s', 'sim']:
            return True
        elif resposta in ['n', 'nao', 'não']:
            return False
        print('Responda com s ou n.')


def main():
    print('=== GERADOR DE SENHAS ===\n')

    tamanho = pedir_numero(f'Tamanho da senha ({TAMANHO_MINIMO} a {TAMANHO_MAXIMO}) --> ',
                           TAMANHO_MINIMO, TAMANHO_MAXIMO)
    quantidade = pedir_numero('Quantas senhas você quer? (1 a 20) --> ', 1, 20)
    usar_numeros = pedir_sim_ou_nao('Usar números? (s/n) --> ')
    usar_simbolos = pedir_sim_ou_nao('Usar símbolos? (s/n) --> ')

    print('\nSuas senhas:\n')
    for i in range(1, quantidade + 1):
        senha = gerar_senha(tamanho, usar_numeros, usar_simbolos)
        forca, bits = calcular_forca(senha)
        print(f'{i:>2}. {senha}   [{forca}, {bits:.0f} bits]')

    print('\nDica: use uma senha diferente em cada site e guarde num gerenciador de senhas!')


if __name__ == '__main__':
    main()
