# 🔐 Gerador de Senhas em Python

Cria senhas aleatórias e fortes direto no terminal, sem instalar nada.

```
=== GERADOR DE SENHAS ===

Tamanho da senha (8 a 64) --> 16
Quantas senhas você quer? (1 a 20) --> 3
Usar números? (s/n) --> s
Usar símbolos? (s/n) --> s

Suas senhas:

 1. CuaQ?vR4#b+M$C$Q   [FORTE, 100 bits]
 2. k#Wzn--eA!!I5prb   [FORTE, 100 bits]
 3. G3e3kd)$b7_KkdUb   [FORTE, 100 bits]
```

*(Essas são só de exemplo, não use nenhuma delas!)*

## Como rodar

```
python gerador_de_senhas.py
```

As senhas aparecem só na tela: o programa não salva nem envia nada.

## Por que `secrets` e não `random`?

O `random` é ótimo para jogos, mas os números dele podem ser previstos. O `secrets` foi feito para segurança, então é o certo para criar senhas.

## O que são esses "bits"?

É a **entropia**, uma medida de quão difícil é adivinhar uma senha aleatória. Cada bit a mais **dobra** a quantidade de tentativas necessárias:

```
bits = tamanho × log2(quantidade de caracteres possíveis)
```

| Bits | Classificação |
|---|---|
| menos de 60 | FRACA |
| 60 a 79 | BOA |
| 80 ou mais | FORTE |

Os limites são uma escolha deste projeto, e a conta é aproximada. Ela só vale para senhas sorteadas: `Senha12345!` é fácil de adivinhar, mesmo sendo comprida.

**Conceitos usados:** funções, listas, strings, validação com `try/except` e um pouquinho de matemática.

## Desafios para continuar

- [ ] Copiar a senha para a área de transferência
- [ ] Gerar senhas com palavras, tipo `cavalo-nuvem-café-trem`
- [ ] Opção para evitar caracteres parecidos, como `l`, `1`, `O` e `0`
