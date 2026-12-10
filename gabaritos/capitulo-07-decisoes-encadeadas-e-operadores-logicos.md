# Gabarito comentado – Capítulo 7 – Decisões encadeadas, aninhadas e operadores lógicos

**Para pensar.** Um exemplo: `media = 5.0`, `faltas = 3`, `indicado = 'S'`.

| Passo | Expressão | Cálculo | Resultado |
| --- | --- | --- | --- |
| 1 | Versão 1 | `(F e F) ou V` = `F ou V` | V |
| 2 | Versão 2 | `F e (F ou V)` = `F e V` | F |

A Versão 1 corresponde à regra: quem foi indicado pela professora participa, qualquer que seja a média. Na Versão 2, a indicação só vale para quem já tem média 8, o que não é o que a regra diz. Os parênteses mudaram o significado.

**1.** a) V b) F c) F d) F (8 < 3 é falso) e) V f) V (`nao F` = V; `8 != 3` = V) g) V (`e` primeiro) h) F

**2.** a) `nota >= 0 e nota <= 10` b) `turno == 'M' ou turno == 'T'` c) `idade < 13 ou idade > 17` (ou `nao (idade >= 13 e idade <= 17)`) d) `numero % 2 == 0 e numero > 0` e) `ano % 10 == 0 ou ano % 10 == 5` (ou simplesmente `ano % 5 == 0`)

**3.**

| A | B | nao B | A ou nao B |
| --- | --- | --- | --- |
| V | V | F | V |
| V | F | V | V |
| F | V | F | F |
| F | F | V | V |

**4.** a) `Quente` b) `Agradável` c) `Frio` d) `Agradável` (30 > 30 é falso; 30 >= 20 é verdadeiro)

**5.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade

		escreva("Idade: ")
		leia(idade)

		se (idade <= 10)
		{
			escreva("Infantil\n")
		}
		senao se (idade <= 15)
		{
			escreva("Juvenil\n")
		}
		senao se (idade <= 17)
		{
			escreva("Júnior\n")
		}
		senao
		{
			escreva("Adulto\n")
		}
	}
}
```

Comentário: como a cadeia vai da menor faixa para a maior, cada condição só precisa do limite de cima. Quem chega ao `senao se (idade <= 15)` já tem mais de 10 anos.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero

		leia(numero)

		se (numero > 0)
		{
			escreva("positivo\n")
		}
		senao se (numero < 0)
		{
			escreva("negativo\n")
		}
		senao
		{
			escreva("zero\n")
		}
	}
}
```

**7.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro coxinhas
		caracter suco

		escreva("Quantas coxinhas? ")
		leia(coxinhas)
		escreva("Comprou suco? (S/N) ")
		leia(suco)

		se (coxinhas >= 3 e suco == 'S')
		{
			escreva("Ganhou um bombom!\n")
		}
		senao
		{
			escreva("Sem bombom desta vez.\n")
		}
	}
}
```

**8.**

```portugol
programa
{
	funcao inicio()
	{
		real nota

		escreva("Nota: ")
		leia(nota)

		se (nota < 0 ou nota > 10)
		{
			escreva("Nota inválida\n")
		}
		senao se (nota >= 9)
		{
			escreva("Conceito A\n")
		}
		senao se (nota >= 7)
		{
			escreva("Conceito B\n")
		}
		senao se (nota >= 5)
		{
			escreva("Conceito C\n")
		}
		senao
		{
			escreva("Conceito D\n")
		}
	}
}
```

Comentário: a validação vem **primeiro**. Se ela viesse por último, uma nota 15 pararia em `nota >= 9` e ganharia conceito A.

**9.**

```portugol
programa
{
	funcao inicio()
	{
		caracter letra

		escreva("Letra minúscula: ")
		leia(letra)

		se (letra == 'a' ou letra == 'e' ou letra == 'i' ou letra == 'o' ou letra == 'u')
		{
			escreva("vogal\n")
		}
		senao
		{
			escreva("consoante\n")
		}
	}
}
```

**10.**

```portugol
programa
{
	funcao inicio()
	{
		const real FREQUENCIA_MINIMA = 75.0
		real media, frequencia

		escreva("Média: ")
		leia(media)
		escreva("Frequência (%): ")
		leia(frequencia)

		se (frequencia < FREQUENCIA_MINIMA)
		{
			escreva("Reprovado por falta\n")
		}
		senao se (media >= 7)
		{
			escreva("Aprovado\n")
		}
		senao se (media >= 5)
		{
			escreva("Recuperação\n")
		}
		senao
		{
			escreva("Reprovado por nota\n")
		}
	}
}
```

Comentário: é o Exemplo 7.3 sem o `e media < 7`, que era redundante. Quando a cadeia está em ordem, cada `senao se` "herda" as respostas negativas das perguntas anteriores. A versão com a faixa completa é mais explícita; esta é mais enxuta. As duas estão certas.

**11.**

| Passo | idade | idade < 12 | idade > 60 | `e` | `ou` |
| --- | --- | --- | --- | --- | --- |
| 1 | 8 | V | F | F | V |
| 2 | 30 | F | F | F | F |
| 3 | 70 | F | V | F | V |

Com `e`, a condição é **impossível**: nenhuma idade é menor que 12 e maior que 60 ao mesmo tempo, e todo mundo paga ônibus. O correto é `se (idade < 12 ou idade > 60)`, que dá a resposta certa nas três linhas.

**12.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro a, b, c

		leia(a)
		leia(b)
		leia(c)

		se (a < b e b < c)
		{
			escreva(a, " ", b, " ", c, "\n")
		}
		senao se (a < c e c < b)
		{
			escreva(a, " ", c, " ", b, "\n")
		}
		senao se (b < a e a < c)
		{
			escreva(b, " ", a, " ", c, "\n")
		}
		senao se (b < c e c < a)
		{
			escreva(b, " ", c, " ", a, "\n")
		}
		senao se (c < a e a < b)
		{
			escreva(c, " ", a, " ", b, "\n")
		}
		senao
		{
			escreva(c, " ", b, " ", a, "\n")
		}
	}
}
```

Comentário: com 3 números, são 6 ordens. Com 10 números, seriam mais de 3 milhões. Ordenar com `se` não escala: quando chegarem os vetores e a repetição (capítulos 11 e 12), você vai ver jeitos de ordenar que funcionam para qualquer quantidade.

**13.** a) `idade < 18 ou possuiCarteira != 'S'` b) `turno != 'M' e turno != 'T'` c) `nota >= 0 e nota <= 10`

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A

		leia(A)

		se ((A % 4 == 0 e A % 100 != 0) ou A % 400 == 0)
		{
			escreva("S\n")
		}
		senao
		{
			escreva("N\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | A | A % 4 == 0 | A % 100 != 0 | A % 400 == 0 | `(... e ...) ou ...` | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2024 | V | V | F | `V ou F` = V | `S` |
| 2 | 1900 | V | F | F | `F ou F` = F | `N` |
| 3 | 2000 | V | F | V | `F ou V` = V | `S` |
| 4 | 2027 | F | V | F | `F ou F` = F | `N` |

Comentário: a regra em português tem uma "exceção da exceção". A condição traduz assim: "divisível por 4 **e não** por 100, **ou** divisível por 400". Os exemplos 2 e 3 são os que pegam quem esquece uma das partes.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A, B, C

		leia(A)
		leia(B)
		leia(C)

		se (A >= B + C ou B >= A + C ou C >= A + B)
		{
			escreva("invalido\n")
		}
		senao se (A == B e B == C)
		{
			escreva("equilatero\n")
		}
		senao se (A == B ou B == C ou A == C)
		{
			escreva("isosceles\n")
		}
		senao
		{
			escreva("escaleno\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | A, B, C | Algum lado >= soma dos outros? | A == B e B == C? | Algum par igual? | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | 3, 4, 5 | F | F | F | `escaleno` |
| 2 | 5, 5, 8 | F | F | V (A == B) | `isosceles` |
| 3 | 7, 7, 7 | F | V | (não testa) | `equilatero` |
| 4 | 1, 2, 3 | V (3 >= 1 + 2) | (não testa) | (não testa) | `invalido` |

Comentário: a primeira condição usa De Morgan. "Forma triângulo" é `A < B + C e B < A + C e C < A + B`; "não forma" é a negação, que vira três `>=` ligados por `ou`. A ordem importa: equilátero vem antes de isósceles, porque um triângulo equilátero também tem "pelo menos um par igual".

**Problema 3.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro P1, S1, G1, P2, S2, G2

		leia(P1)
		leia(S1)
		leia(G1)
		leia(P2)
		leia(S2)
		leia(G2)

		se (P1 > P2)
		{
			escreva("A\n")
		}
		senao se (P2 > P1)
		{
			escreva("B\n")
		}
		senao se (S1 > S2)
		{
			escreva("A\n")
		}
		senao se (S2 > S1)
		{
			escreva("B\n")
		}
		senao se (G1 > G2)
		{
			escreva("A\n")
		}
		senao se (G2 > G1)
		{
			escreva("B\n")
		}
		senao
		{
			escreva("jogo extra\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | Exemplo | Pontos | Saldo | Gols | Condição que parou a cadeia | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 20 × 17 | (não testa) | (não testa) | `P1 > P2` | `A` |
| 2 | 2 | 20 × 20 | 5 × 8 | (não testa) | `S2 > S1` | `B` |
| 3 | 3 | 20 × 20 | 5 × 5 | 18 × 21 | `G2 > G1` | `B` |
| 4 | 4 | 20 × 20 | 5 × 5 | 18 × 18 | nenhuma | `jogo extra` |

Comentário: o exemplo 1 mostra a força do `senao se`. O time B tem saldo e gols maiores, mas isso não importa: os pontos já decidiram. A cadeia percorre os critérios na ordem do regulamento, e cada `senao se` só é testado quando todos os critérios anteriores deram empate. Não foi preciso nenhum `e`.
