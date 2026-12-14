# Gabarito comentado – Capítulo 9 – A estrutura enquanto: contadores, acumuladores e flags

**Antes de seguir (Exemplo 9.1).**

1. O `escreva` de dentro do laço executa 5 vezes, uma por volta. O de fora executa uma vez só, depois que a condição fica falsa.
2. Trocar a condição por `contador >= 0`. A saída passa a ser `5... 4... 3... 2... 1... 0... Fogo!`.

**Antes de seguir (Exemplo 9.2).**

1. O laço passa a dar 6 voltas (contador 0 a 5) e pede 6 notas. A soma inclui as 6, mas a média continua dividida por 5, então sai errada.
2. Quando o laço termina, `alunosLidos` vale exatamente 5, porque a condição só fica falsa nesse valor. Por isso as duas divisões dão o mesmo número. A versão com `alunosLidos` é melhor: se o 5 mudar na condição, a média continua certa.

**Antes de seguir (Exemplo 9.3).**

1. O laço nunca termina. A condição testa sempre o mesmo `8.0`, que nunca é o sentinela: o programa mostra a mensagem sem parar e a soma cresce de 8 em 8. É o "esqueceu de ler o próximo valor" da seção 9.5.
2. Uma média 0 é possível. O aluno que tirou 0 encerraria a digitação, e os alunos seguintes ficariam de fora (Erro comum 9).

**Antes de seguir (Exemplo 9.4).**

1. Nos dois contadores, porque 110 é maior que 60. A flag também levanta, porque 110 é maior que 100.
2. Não. A flag levanta no 110, mas o carro seguinte, a 61 km/h, cai no `senao` e a abaixa de novo. Ao fim do laço, ela vale `falso`. A flag passaria a dizer só se o último carro foi gravíssimo, e não se algum foi.

**Para pensar.** A saída é `24`.

| Passo | Volta | n | n > 1? | resultado |
| --- | --- | --- | --- | --- |
| 1 | – | 4 | | 1 |
| 2 | 1 | 4 → 3 | V | 4 |
| 3 | 2 | 3 → 2 | V | 12 |
| 4 | 3 | 2 → 1 | V | 24 |
| 5 | – | 1 | F: sai | 24 |

O programa calcula o fatorial de 4: 4 × 3 × 2 × 1 = 24. Repare que o `resultado` começa em 1, e não em 0: num acumulador de produtos, o valor neutro é 1 (multiplicar por 0 estragaria tudo).

**Exercício 9.1**

a) 10
b) 10
c) 0 (a condição já começa falsa)
d) 10

**Exercício 9.2**

a) acumulador
b) contador
c) flag
d) acumulador (soma de 3 em 3, mas o valor somado poderia variar)
e) contador

**Exercício 9.3**

| Volta | x (início) | x < 50? | Saída | x (fim) |
| --- | --- | --- | --- | --- |
| 1 | 1 | V | `1 ` | 3 |
| 2 | 3 | V | `3 ` | 9 |
| 3 | 9 | V | `9 ` | 27 |
| 4 | 27 | V | `27 ` | 81 |
| 5 | 81 | F | | |

Saída: `1 3 9 27`.

**Exercício 9.4** A atualização está no sentido errado: `i = i - 1` faz `i` valer 0, -1, -2, ... e ele nunca passa de 5. A saída é 1, 0, -1, -2, ... sem fim. O correto é `i = i + 1` (ou `i++`).

**Exercício 9.5**

```portugol
programa {
	funcao inicio() {
		inteiro numero, i

		escreva("Tabuada do: ")
		leia(numero)

		i = 1
		enquanto (i <= 10) {
			escreva(numero, " x ", i, " = ", numero * i, "\n")
			i++
		}
	}
}
```

**Exercício 9.6**

```portugol
programa {
	funcao inicio() {
		inteiro numero, pares, impares

		pares = 0
		impares = 0

		leia(numero)
		enquanto (numero != 0) {
			se (numero % 2 == 0) {
				pares++
			} senao {
				impares++
			}
			leia(numero)
		}

		escreva("Pares: ", pares, "\n")
		escreva("Ímpares: ", impares, "\n")
	}
}
```

**Exercício 9.7**

```portugol
programa {
	funcao inicio() {
		real venda, total
		inteiro vendas

		total = 0.0
		vendas = 0

		escreva("Venda (0 para fechar): ")
		leia(venda)
		enquanto (venda != 0) {
			total = total + venda
			vendas++
			escreva("Venda (0 para fechar): ")
			leia(venda)
		}

		escreva("Total: R$ ", total, "\n")
		escreva("Vendas: ", vendas, "\n")
		se (vendas > 0) {
			escreva("Média por venda: R$ ", total / vendas, "\n")
		}
	}
}
```

**Exercício 9.8**

```portugol
programa {
	funcao inicio() {
		real media
		inteiro aprovados, recuperacao, reprovados

		aprovados = 0
		recuperacao = 0
		reprovados = 0

		leia(media)
		enquanto (media != -1) {
			se (media >= 7) {
				aprovados++
			} senao se (media >= 5) {
				recuperacao++
			} senao {
				reprovados++
			}
			leia(media)
		}

		escreva("Aprovados: ", aprovados, "\n")
		escreva("Recuperação: ", recuperacao, "\n")
		escreva("Reprovados: ", reprovados, "\n")
	}
}
```

Comentário: aqui o capítulo 7 (`senao se`) aparece dentro do laço. Três contadores condicionais, um para cada faixa.

**Exercício 9.9**

```portugol
programa {
	funcao inicio() {
		inteiro N, i, soma

		leia(N)

		soma = 0
		i = 1
		enquanto (i <= N) {
			soma = soma + i
			i++
		}

		escreva(soma, "\n")
	}
}
```

> **Curiosidade:** conta a história que o matemático Carl Friedrich Gauss, aos 9 anos, resolveu essa soma de cabeça: 1 + 100 = 101, 2 + 99 = 101... são 50 pares de 101, e 50 × 101 = 5050. A fórmula `N * (N + 1) / 2` dá o resultado sem laço nenhum.

**Exercício 9.10**

```portugol
programa {
	funcao inicio() {
		real nota, maior

		leia(nota)
		maior = nota

		enquanto (nota != -1) {
			se (nota > maior) {
				maior = nota
			}
			leia(nota)
		}

		se (maior != -1) {
			escreva("Maior nota: ", maior, "\n")
		} senao {
			escreva("Nenhuma nota digitada.\n")
		}
	}
}
```

| Volta | nota | nota > maior? | maior |
| --- | --- | --- | --- |
| – | 6.0 (1ª leitura) | | 6.0 |
| 1 | 6.0 | F | 6.0 |
| 2 | 9.5 | V | 9.5 |
| 3 | 8.0 | F | 9.5 |
| – | -1 | sai | 9.5 |

Comentário: `maior` começa com a primeira nota, e não com 0. Se começasse com 0, funcionaria para notas, mas não para valores que podem ser negativos (temperaturas, por exemplo).

**Exercício 9.11**

```portugol
programa {
	funcao inicio() {
		real valor, desejado
		inteiro meses

		escreva("Valor inicial: ")
		leia(valor)
		escreva("Valor desejado: ")
		leia(desejado)

		meses = 0
		enquanto (valor < desejado) {
			valor = valor * 1.01
			meses++
		}

		escreva("Meses: ", meses, "\n")
	}
}
```

Comentário: aqui não se sabe de antemão quantas voltas serão: é exatamente o tipo de problema em que o `enquanto` brilha.

**Exercício 9.12**

```portugol
programa {
	funcao inicio() {
		real media
		logico todosAprovados

		todosAprovados = verdadeiro

		leia(media)
		enquanto (media != -1) {
			se (media < 7) {
				todosAprovados = falso
			}
			leia(media)
		}

		se (todosAprovados) {
			escreva("Todos aprovados\n")
		} senao {
			escreva("Há alunos abaixo da média\n")
		}
	}
}
```

Comentário: a flag começa verdadeira ("até prova em contrário, todos passaram") e vira falsa na primeira média baixa. A condição do laço só olha o sentinela; para parar mais cedo, seria preciso mudá-la para `media != -1 e todosAprovados`. Mas aí a professora ficaria com médias não digitadas "sobrando", o que, neste programa, não é o que ela quer.

**Exercício 9.13**

```portugol
programa {
	funcao inicio() {
		inteiro n

		leia(n)

		enquanto (n > 0) {
			escreva(n % 10, "\n")
			n = n / 10
		}
	}
}
```

| Volta | n (início) | n % 10 (saída) | n / 10 |
| --- | --- | --- | --- |
| 1 | 3071 | 1 | 307 |
| 2 | 307 | 7 | 30 |
| 3 | 30 | 0 | 3 |
| 4 | 3 | 3 | 0 |

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		inteiro V, soma

		soma = 0
		leia(V)
		enquanto (V != 0) {
			soma = soma + V
			leia(V)
		}

		escreva(soma, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Volta | V | V != 0? | soma |
| --- | --- | --- | --- | --- |
| 1 | – | 50 | | 0 |
| 2 | 1 | 50 → 30 | V | 50 |
| 3 | 2 | 30 → -20 | V | 80 |
| 4 | 3 | -20 → 0 | V | 60 |
| 5 | – | 0 | F: sai | 60 |

Saída: `60`. No exemplo 3, o primeiro valor já é 0: o laço não executa nenhuma vez, e a saída é `0`, como pedido.

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		inteiro N, passos

		leia(N)

		passos = 0
		enquanto (N != 1) {
			se (N % 2 == 0) {
				N = N / 2
			} senao {
				N = 3 * N + 1
			}
			passos++
		}

		escreva(passos, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | N (início da volta) | par? | N (fim da volta) | passos |
| --- | --- | --- | --- | --- |
| 1 | 6 | V | 3 | 1 |
| 2 | 3 | F | 10 | 2 |
| 3 | 10 | V | 5 | 3 |
| 4 | 5 | F | 16 | 4 |
| 5 | 16 | V | 8 | 5 |
| 6 | 8 | V | 4 | 6 |
| 7 | 4 | V | 2 | 7 |
| 8 | 2 | V | 1 | 8 |

Saída: `8`. Com N = 1, a condição já começa falsa, e a saída é `0`.

> **Curiosidade:** a "conjectura de Collatz" foi proposta em 1937 por Lothar Collatz e continua sem prova. Computadores já testaram todos os números até mais de 10<sup>20</sup>, e todos chegam a 1.

**Problema 3.**

```portugol
programa {
	funcao inicio() {
		inteiro N, quantidade, soma

		leia(N)

		quantidade = 0
		soma = 0

		se (N == 0) {
			quantidade = 1
		}

		enquanto (N > 0) {
			soma = soma + N % 10
			quantidade++
			N = N / 10
		}

		escreva(quantidade, " ", soma, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | N (início) | N % 10 | soma | quantidade | N / 10 |
| --- | --- | --- | --- | --- | --- |
| 1 | 1234 | 4 | 4 | 1 | 123 |
| 2 | 123 | 3 | 7 | 2 | 12 |
| 3 | 12 | 2 | 9 | 3 | 1 |
| 4 | 1 | 1 | 10 | 4 | 0 |

Saída: `4 10`. O exemplo 3 é a armadilha: com N = 0, o laço não executa nenhuma vez e daria `0 0`, mas o número 0 tem um dígito. O `se (N == 0)` antes do laço trata esse caso especial.
