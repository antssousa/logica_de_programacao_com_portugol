# Gabarito comentado – Capítulo 6 – Operadores relacionais e a estrutura se/senao

**Para pensar.** Com `10`, a saída é `pequeno` e depois `5`. Com `3`, a saída é `pequeno` e depois `3`.

| Execução | Entrada | 1º `se`: x > 5? | x depois do 1º `se` | 2º `se`: x > 5? | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `10` | verdadeiro: `x = 10 - 5` | 5 | falso (5 > 5 é falso) | `pequeno`<br>`5` |
| 2 | `3` | falso: bloco pulado | 3 | falso | `pequeno`<br>`3` |

A pegadinha está na execução 1: quem respondeu "grande" usou o valor antigo de `x`. O segundo `se` testa o valor atual, que já foi alterado pelo primeiro. E `5 > 5` é falso.

**Exercício 6.1**

a) `verdadeiro`
b) `verdadeiro`
c) `falso`
d) `falso`
e) `verdadeiro` (4 >= 4)
f) `verdadeiro` (8 > 7)
g) `verdadeiro` (7 % 2 = 1)
h) `verdadeiro` (8 == 8)

**Exercício 6.2**

a) `idade >= 16`
b) `nota < 5`
c) `turno != 'N'`
d) `turma == "1A"`
e) `total > 100`
f) `numero % 2 == 0`

**Exercício 6.3**

a) `Menor de idade`
b) `Maior de idade` (fronteira: 18 >= 18 é verdadeiro)
c) `Menor de idade`

**Exercício 6.4** `nota = 10` é uma atribuição: guarda 10 na variável `nota`, e é usada como comando. `nota == 10` é uma comparação: pergunta se `nota` vale 10 e resulta em `verdadeiro` ou `falso`; é usada em condições de `se`.

**Exercício 6.5**

```portugol
programa {
	funcao inicio() {
		inteiro numero

		escreva("Número: ")
		leia(numero)

		se (numero % 2 == 0) {
			escreva(numero, " é par\n")
		} senao {
			escreva(numero, " é ímpar\n")
		}
	}
}
```

Comentário: na condição, o `%` é calculado primeiro (prioridade dos aritméticos) e o `==` depois.

**Exercício 6.6**

```portugol
programa {
	funcao inicio() {
		const inteiro IDADE_MINIMA = 18
		inteiro idade

		escreva("Idade: ")
		leia(idade)

		se (idade >= IDADE_MINIMA) {
			escreva("Pode tirar a carteira.\n")
		} senao {
			escreva("Ainda não pode. Faltam ", IDADE_MINIMA - idade, " ano(s).\n")
		}
	}
}
```

**Exercício 6.7**

```portugol
programa {
	funcao inicio() {
		real compra, aPagar

		escreva("Valor da compra: R$ ")
		leia(compra)

		aPagar = compra
		se (compra > 30.0) {
			aPagar = compra * 0.9
		}

		escreva("Valor a pagar: R$ ", aPagar, "\n")
	}
}
```

Comentário: aqui basta um `se` simples. O valor a pagar começa igual à compra e só muda se houver desconto. "Acima de 30" significa `> 30`: uma compra de exatamente R$ 30.00 não tem desconto. Com 40.00, o valor a pagar é 36.0.

**Exercício 6.8**

```portugol
programa {
	funcao inicio() {
		inteiro faltas, totalAulas
		real presenca

		escreva("Faltas: ")
		leia(faltas)
		escreva("Total de aulas: ")
		leia(totalAulas)

		presenca = (totalAulas - faltas) * 100.0 / totalAulas

		escreva("Presença: ", presenca, "%\n")
		se (presenca >= 75) {
			escreva("Frequência suficiente\n")
		} senao {
			escreva("Frequência insuficiente\n")
		}
	}
}
```

Comentário: o `100.0` faz a conta ser real (capítulo 4). Com 10 faltas em 40 aulas, a presença é 75.0%, exatamente a fronteira: frequência suficiente.

**Exercício 6.9**

```portugol
programa {
	funcao inicio() {
		cadeia senha

		escreva("Senha: ")
		leia(senha)

		se (senha == "ifpi2026") {
			escreva("Acesso liberado\n")
		} senao {
			escreva("Senha incorreta\n")
		}
	}
}
```

**Exercício 6.10**

```portugol
programa {
	funcao inicio() {
		inteiro a, b, c, maior

		leia(a)
		leia(b)
		leia(c)

		// começa supondo que o maior é o primeiro
		maior = a

		se (b > maior) {
			maior = b
		}
		se (c > maior) {
			maior = c
		}

		escreva(maior, "\n")
	}
}
```

| Entrada | maior = a | b > maior? | maior | c > maior? | maior | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| `4`, `9`, `7` | 4 | 9 > 4: sim | 9 | 7 > 9: não | 9 | `9` |

Comentário: a ideia de "supor que o primeiro é o maior e corrigir se aparecer um maior" vai ser muito usada com repetição e vetores, quando houver 30 ou 300 números em vez de 3.

**Exercício 6.11** A Bia se enganou, e quem a enganou foi a indentação. Sem chaves, o `senao` controla só o primeiro comando depois dele; o `escreva("Boletim emitido\n")` está fora do `senao` e executa sempre:

| Média | `media < 7`? | Comandos executados | Saída |
| --- | --- | --- | --- |
| 8.0 | falso | `escreva("Aprovado\n")`, `escreva("Boletim emitido\n")` | `Aprovado`<br>`Boletim emitido` |
| 5.0 | verdadeiro | `escreva("Recuperação\n")`, `escreva("Boletim emitido\n")` | `Recuperação`<br>`Boletim emitido` |

O programa funciona, como o teste mostra. O problema é a indentação: ela faz parecer que `Boletim emitido` pertence ao `senao`, e o próximo programador (ou o próprio Caio daqui a uma semana) vai se confundir. Versão corrigida, com chaves e indentação honesta:

```portugol
programa {
	funcao inicio() {
		real media = 8.0
		se (media < 7) {
			escreva("Recuperação\n")
		} senao {
			escreva("Aprovado\n")
		}
		escreva("Boletim emitido\n")
	}
}
```

Moral: o teste de mesa evita duas conclusões apressadas, a de que o programa está errado e a de que ele está bom. Ele funciona, mas está escrito de um jeito que convida ao erro.

**Exercício 6.12**

```portugol
programa {
	funcao inicio() {
		const real PRECO_COXINHA = 5.50
		inteiro quantidade
		real pago, total

		escreva("Quantas coxinhas? ")
		leia(quantidade)
		escreva("Valor entregue: R$ ")
		leia(pago)

		total = quantidade * PRECO_COXINHA

		se (pago < total) {
			escreva("Dinheiro insuficiente. Faltam R$ ", total - pago, "\n")
		} senao {
			escreva("Troco: R$ ", pago - total, "\n")
		}
	}
}
```

**Exercício 6.13**

```portugol
programa {
	funcao inicio() {
		const inteiro FATIAS_POR_PIZZA = 8
		inteiro alunos, pizzas

		leia(alunos)

		pizzas = alunos / FATIAS_POR_PIZZA
		se (alunos % FATIAS_POR_PIZZA != 0) {
			pizzas++
		}

		escreva(pizzas, "\n")
	}
}
```

| Entrada | alunos / 8 | alunos % 8 | resto != 0? | pizzas | Saída |
| --- | --- | --- | --- | --- | --- |
| `30` | 3 | 6 | sim: `pizzas++` | 4 | `4` |
| `32` | 4 | 0 | não | 4 | `4` |

Comentário: esta versão é mais fácil de entender que o truque `(alunos + 7) / 8`. As duas estão certas.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		inteiro L, P1, P2, P3, total

		leia(L)
		leia(P1)
		leia(P2)
		leia(P3)

		total = P1 + P2 + P3

		se (total <= L) {
			escreva("S\n")
		} senao {
			escreva("N\n")
		}
	}
}
```

Teste de mesa com os três exemplos:

| Passo | Exemplo | L | total | total <= L? | Caminho | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 250 | 240 | verdadeiro | `se` | `S` |
| 2 | 2 | 200 | 240 | falso | `senao` | `N` |
| 3 | 3 | 240 | 240 | verdadeiro | `se` | `S` |

Comentário: quem escrevesse `total < L` acertaria os exemplos 1 e 2 e erraria o 3. É por isso que os bons problemas de olimpíada colocam a fronteira nos exemplos (e, principalmente, nos testes secretos do juiz).

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		caracter escolhaBia, resultado
		inteiro B, C

		leia(escolhaBia)
		leia(B)
		leia(C)

		// etapa 1: a soma é par ou ímpar?
		se ((B + C) % 2 == 0) {
			resultado = 'P'
		} senao {
			resultado = 'I'
		}

		// etapa 2: o resultado é o que a Bia escolheu?
		se (resultado == escolhaBia) {
			escreva("Bia\n")
		} senao {
			escreva("Caio\n")
		}
	}
}
```

Teste de mesa com os três exemplos:

| Passo | Exemplo | escolhaBia | B + C | (B + C) % 2 == 0? | resultado | resultado == escolhaBia? | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | P | 4 | verdadeiro | P | verdadeiro | `Bia` |
| 2 | 2 | P | 3 | falso | I | falso | `Caio` |
| 3 | 3 | I | 0 | verdadeiro | P | falso | `Caio` |

Comentário: o exemplo 3 lembra que zero é par. Dividir o problema em duas decisões simples, uma depois da outra, evita colocar um `se` dentro do outro, técnica que você vai estudar no capítulo 7.
