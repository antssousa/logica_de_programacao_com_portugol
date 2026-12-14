# Gabarito comentado – Capítulo 11 – A estrutura para e laços aninhados

**Para pensar.** `oi` aparece 10 vezes. Para i = 1, o `j` vai de 1 a 4 (4 vezes); para i = 2, de 2 a 4 (3 vezes); para i = 3, 2 vezes; para i = 4, 1 vez. Total: 4 + 3 + 2 + 1 = 10.

| Passo | i | j vai de... até 4 | Voltas do de dentro | Total acumulado |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 4 | 4 |
| 2 | 2 | 2 | 3 | 7 |
| 3 | 3 | 3 | 2 | 9 |
| 4 | 4 | 4 | 1 | 10 |

É o triângulo de asteriscos "de cabeça para baixo". Para um N qualquer, o total é N + (N − 1) + ... + 1 = N × (N + 1) / 2, a fórmula de Gauss do capítulo 9.

**Exercício 11.1**

a) `para (inteiro i = 1; i <= 100; i++)`
b) `para (inteiro i = 100; i >= 1; i--)`
c) `para (inteiro i = 0; i <= 30; i += 3)`
d) `para (inteiro i = 1; i <= 256; i = i * 2)`

**Exercício 11.2**

a) 20
b) 11
c) 5 (10, 8, 6, 4, 2)
d) 0

**Exercício 11.3**

```portugol
programa {
	funcao inicio() {
		para (inteiro k = 20; k >= 0; k -= 5) {
			escreva(k, " ")
		}
	}
}
```

Saída: `20 15 10 5 0`.

**Exercício 11.4**

a) 6 vezes
b) 6 × 8 = 48 vezes

**Exercício 11.5**

```portugol
programa {
	funcao inicio() {
		inteiro soma = 0

		para (inteiro i = 1; i <= 99; i += 2) {
			soma = soma + i
		}

		escreva("Soma dos ímpares: ", soma, "\n")
	}
}
```

Saída: `Soma dos ímpares: 2500`. Comentário: com passo 2 a partir de 1, o laço só visita ímpares, e nem é preciso testar `% 2`.

**Exercício 11.6**

```portugol
programa {
	funcao inicio() {
		inteiro N

		leia(N)

		para (inteiro d = 1; d <= N; d++) {
			se (N % d == 0) {
				escreva(d, " ")
			}
		}
		escreva("\n")
	}
}
```

**Exercício 11.7**

```portugol
programa {
	funcao inicio() {
		inteiro N, fatorial

		leia(N)

		fatorial = 1
		para (inteiro i = 2; i <= N; i++) {
			fatorial = fatorial * i
		}

		escreva(N, "! = ", fatorial, "\n")
	}
}
```

Comentário: o laço começa em 2 porque multiplicar por 1 não muda nada. Para N = 0 e N = 1, o laço não executa, e o resultado é 1, que é o correto (0! = 1 por definição). Cuidado: o tipo `inteiro` só guarda até 2147483647, e 13! já passa disso. O resultado sai errado, sem nenhum aviso.

**Exercício 11.8**

```portugol
programa {
	funcao inicio() {
		const inteiro ALUNOS = 5
		real nota, soma, mediaTurma
		inteiro acima

		soma = 0.0
		escreva("Digite as notas (1ª vez):\n")
		para (inteiro i = 1; i <= ALUNOS; i++) {
			leia(nota)
			soma = soma + nota
		}
		mediaTurma = soma / ALUNOS

		acima = 0
		escreva("Digite as notas de novo (2ª vez):\n")
		para (inteiro i = 1; i <= ALUNOS; i++) {
			leia(nota)
			se (nota > mediaTurma) {
				acima++
			}
		}

		escreva("Média da turma: ", mediaTurma, "\n")
		escreva("Acima da média: ", acima, "\n")
	}
}
```

Comentário: digitar tudo duas vezes é tedioso e arriscado (e se o usuário errar na segunda vez?). O problema é que, com uma variável `nota` só, cada valor novo apaga o anterior. Guardar todos os valores para usá-los depois é exatamente o que os vetores fazem.

**Exercício 11.9**

```portugol
programa {
	funcao inicio() {
		real temperatura, maior, menor

		maior = 0.0
		menor = 0.0

		para (inteiro dia = 1; dia <= 7; dia++) {
			escreva("Temperatura do dia ", dia, ": ")
			leia(temperatura)
			se (dia == 1 ou temperatura > maior) {
				maior = temperatura
			}
			se (dia == 1 ou temperatura < menor) {
				menor = temperatura
			}
		}

		escreva("Maior: ", maior, "\n")
		escreva("Menor: ", menor, "\n")
		escreva("Amplitude: ", maior - menor, "\n")
	}
}
```

Comentário: uma forma mais curta do Exemplo 11.4: o `dia == 1 ou ...` faz a primeira temperatura entrar nos dois. Graças ao curto-circuito (capítulo 7), na primeira volta a comparação nem é feita.

**Exercício 11.10**

```portugol
programa {
	funcao inicio() {
		inteiro N

		leia(N)

		para (inteiro i = 1; i <= N; i++) {
			para (inteiro j = 1; j <= i; j++) {
				escreva(j, " ")
			}
			escreva("\n")
		}
	}
}
```

**Exercício 11.11**

```portugol
programa {
	funcao inicio() {
		para (inteiro i = 1; i <= 10; i++) {
			para (inteiro j = 1; j <= 10; j++) {
				escreva(i * j, "\t")
			}
			escreva("\n")
		}
	}
}
```

**Exercício 11.12**

```portugol
programa {
	funcao inicio() {
		inteiro alunos, notas, melhorAluno
		real nota, soma, media, maiorMedia

		escreva("Quantos alunos? ")
		leia(alunos)

		melhorAluno = 0
		maiorMedia = 0.0

		para (inteiro a = 1; a <= alunos; a++) {
			escreva("Quantas notas tem o aluno ", a, "? ")
			leia(notas)

			soma = 0.0
			para (inteiro n = 1; n <= notas; n++) {
				escreva("Nota ", n, ": ")
				leia(nota)
				soma = soma + nota
			}
			media = soma / notas
			escreva("Média do aluno ", a, ": ", media, "\n")

			se (a == 1 ou media > maiorMedia) {
				maiorMedia = media
				melhorAluno = a
			}
		}

		escreva("Maior média: aluno ", melhorAluno, " (", maiorMedia, ")\n")
	}
}
```

Comentário: o `soma = 0.0` fica dentro do laço de fora, mas antes do de dentro: cada aluno começa sua soma do zero. É o erro comum 2 do capítulo 9 ao contrário: aqui, zerar dentro do laço de fora é exatamente o que se quer.

**Exercício 11.13**

```portugol
programa {
	funcao inicio() {
		para (inteiro salgado = 1; salgado <= 3; salgado++) {
			para (inteiro suco = 1; suco <= 4; suco++) {
				escreva("salgado ", salgado, " + suco ", suco, "\n")
			}
		}
	}
}
```

São 3 × 4 = 12 linhas. Com 2 sobremesas, seriam três laços aninhados e 3 × 4 × 2 = 24 combinações. Esse é o princípio multiplicativo da análise combinatória.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		inteiro N
		logico primo

		leia(N)

		primo = verdadeiro
		para (inteiro d = 2; d * d <= N; d++) {
			se (N % d == 0) {
				primo = falso
			}
		}

		se (primo) {
			escreva("S\n")
		} senao {
			escreva("N\n")
		}
	}
}
```

Teste de mesa com o exemplo 4 (N = 91):

| Passo | d | d * d <= 91? | 91 % d | primo |
| --- | --- | --- | --- | --- |
| 1 | 2 | V (4) | 1 | V |
| 2 | 3 | V (9) | 1 | V |
| 3 | 4 | V (16) | 3 | V |
| 4 | 5 | V (25) | 1 | V |
| 5 | 6 | V (36) | 1 | V |
| 6 | 7 | V (49) | 0 | F |
| 7 | 8 | V (64) | 3 | F |
| 8 | 9 | V (81) | 1 | F |
| 9 | 10 | F (100): sai | | F |

Saída: `N` (91 = 7 × 13). Comentário: por que parar em `d * d <= N`? Se N tem um divisor maior que a raiz quadrada de N, ele tem que ter também um divisor menor que ela (13 × 7: o 7 é encontrado antes). Para N = 100000, isso reduz o laço de 99998 voltas para 315. Com N = 2 ou 3, o laço não executa nenhuma volta e a flag continua verdadeira: os dois são primos.

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		inteiro N

		leia(N)

		para (inteiro linha = 0; linha < N; linha++) {
			para (inteiro coluna = 0; coluna < N; coluna++) {
				se ((linha + coluna) % 2 == 0) {
					escreva("#")
				} senao {
					escreva(".")
				}
			}
			escreva("\n")
		}
	}
}
```

Teste de mesa com o exemplo 1 (N = 3):

| Passo | linha | coluna | linha + coluna | par? | Caractere |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | V | `#` |
| 2 | 0 | 1 | 1 | F | `.` |
| 3 | 0 | 2 | 2 | V | `#` |
| 4 | 1 | 0 | 1 | F | `.` |
| 5 | 1 | 1 | 2 | V | `#` |
| 6 | 1 | 2 | 3 | F | `.` |
| 7 | 2 | 0 | 2 | V | `#` |
| 8 | 2 | 1 | 3 | F | `.` |
| 9 | 2 | 2 | 4 | V | `#` |

Saída: `#.#`, `.#.`, `#.#`. A observação-chave: andar uma casa em qualquer direção muda a soma `linha + coluna` em 1, trocando a paridade e, portanto, a cor.

**Problema 3.**

```portugol
programa {
	funcao inicio() {
		inteiro N, nota, anterior, atual, maior

		leia(N)
		leia(anterior)

		atual = 1
		maior = 1

		para (inteiro i = 2; i <= N; i++) {
			leia(nota)
			se (nota > anterior) {
				atual++
			} senao {
				atual = 1
			}
			se (atual > maior) {
				maior = atual
			}
			anterior = nota
		}

		escreva(maior, "\n")
	}
}
```

Teste de mesa com o exemplo 3:

| Passo | i | anterior | nota | nota > anterior? | atual | maior |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | – | 30 (1ª nota) | | | 1 | 1 |
| 2 | 2 | 30 | 40 | V | 2 | 2 |
| 3 | 3 | 40 | 40 | F | 1 | 2 |
| 4 | 4 | 40 | 50 | V | 2 | 2 |
| 5 | 5 | 50 | 60 | V | 3 | 3 |
| 6 | 6 | 60 | 70 | V | 4 | 4 |
| 7 | 7 | 70 | 20 | F | 1 | 4 |

Saída: `4`. Comentário: o programa só precisa lembrar duas notas (a anterior e a atual) e dois contadores (o tamanho da sequência atual e o da maior). A primeira nota é lida antes do laço, que começa em `i = 2`. Com N = 1, o laço não executa e a resposta é 1.
