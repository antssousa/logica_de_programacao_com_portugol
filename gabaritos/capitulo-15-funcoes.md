# Gabarito comentado – Capítulo 15 – Funções e passagem de parâmetros

**Para pensar.** A saída é `28 3`.

| Passo | Pilha | Comando | x da função do topo | Retorno |
| --- | --- | --- | --- | --- |
| 1 | inicio | `inteiro x = 3` | 3 | |
| 2 | inicio → f | `x = x + 1` | 4 (cópia) | |
| 3 | inicio → f → g | `retorne x + 10` | 4 (cópia da cópia) | 14 |
| 4 | inicio → f | `retorne g(x) * 2` = 14 × 2 | 4 | 28 |
| 5 | inicio | `escreva(f(x), " ", x)` | 3 | |

Três variáveis diferentes se chamam `x`, uma em cada função. O `x = x + 1` dentro de `f` muda a cópia de `f`, não o `x` da `inicio`, que continua 3.

**Exercício 15.1**

a) retorna `real`; parâmetros `base` e `altura` por valor; não altera nada.
b) sem retorno; sem parâmetros; não altera variáveis de quem chama (só mostra).
c) sem retorno; `n` por referência; altera a variável passada.
d) retorna `logico`; `n` por valor; não altera nada.

**Exercício 15.2**

a) A função diz que retorna `inteiro`, mas não tem `retorne`: o Portugol Studio recusa. Correção: `retorne n * n`.
b) Falta um argumento: `area` espera dois.
c) O `escreva` vem depois do `retorne` e nunca executaria: trecho inalcançável, erro.

**Exercício 15.3** `8`. A variável `total` é global; cada chamada de `somar` a altera.

**Exercício 15.4** `Dentro de comerPorReferencia: 7`, depois `Dentro de comerPorReferencia: 4` e, no fim, o pote com `4 biscoitos`. Cada chamada come 3 biscoitos do mesmo pote.

**Exercício 15.5**

```portugol
programa {
	funcao inicio() {
		para (inteiro c = 0; c <= 40; c += 5) {
			escreva(c, " °C = ", celsiusParaFahrenheit(c), " °F\n")
		}
	}

	funcao real celsiusParaFahrenheit(real c) {
		retorne c * 9 / 5 + 32
	}
}
```

Comentário: o `c` do `para` é `inteiro`, e o parâmetro é `real`: o Portugol Studio converte na chamada (com aviso). A primeira linha é `0 °C = 32.0 °F`; a última, `40 °C = 104.0 °F`.

**Exercício 15.6**

```portugol
programa {
	funcao inicio() {
		para (inteiro n = 1; n <= 50; n++) {
			se (ehPrimo(n)) {
				escreva(n, " ")
			}
		}
		escreva("\n")
	}

	funcao logico ehPrimo(inteiro n) {
		se (n < 2) {
			retorne falso
		}
		para (inteiro d = 2; d * d <= n; d++) {
			se (n % d == 0) {
				retorne falso
			}
		}
		retorne verdadeiro
	}
}
```

Comentário: o `retorne` dentro do laço encerra a função assim que um divisor é encontrado: não há por que continuar procurando. Se o laço terminar sem encontrar nenhum, chega-se ao `retorne verdadeiro`.

**Exercício 15.7**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia frase, melhor
		inteiro maiorQtd, qtd

		maiorQtd = -1
		melhor = ""
		para (inteiro i = 1; i <= 3; i++) {
			escreva("Frase ", i, ": ")
			leia(frase)
			qtd = contarVogais(frase)
			se (qtd > maiorQtd) {
				maiorQtd = qtd
				melhor = frase
			}
		}

		escreva("Mais vogais (", maiorQtd, "): ", melhor, "\n")
	}

	funcao inteiro contarVogais(cadeia frase) {
		inteiro vogais = 0
		caracter c
		cadeia f = tx.caixa_baixa(frase)
		para (inteiro i = 0; i < tx.numero_caracteres(f); i++) {
			c = tx.obter_caracter(f, i)
			se (c == 'a' ou c == 'e' ou c == 'i' ou c == 'o' ou c == 'u') {
				vogais++
			}
		}
		retorne vogais
	}
}
```

**Exercício 15.8**

```portugol
programa {
	funcao inicio() {
		inteiro dia, mes, ano

		dia = lerInteiroEntre(1, 31)
		mes = lerInteiroEntre(1, 12)
		ano = lerInteiroEntre(1900, 2100)

		escreva("Data: ", dia, "/", mes, "/", ano, "\n")
	}

	funcao inteiro lerInteiroEntre(inteiro minimo, inteiro maximo) {
		inteiro valor
		faca {
			escreva("Valor (", minimo, " a ", maximo, "): ")
			leia(valor)
		} enquanto (valor < minimo ou valor > maximo)
		retorne valor
	}
}
```

**Exercício 15.9**

```portugol
programa {
	funcao inicio() {
		real a = 0.0
		real b = 0.0

		lerDuasNotas(a, b)
		escreva("Média: ", media(a, b), "\n")
	}

	funcao lerDuasNotas(real &n1, real &n2) {
		escreva("Nota 1: ")
		leia(n1)
		escreva("Nota 2: ")
		leia(n2)
	}

	funcao real media(real a, real b) {
		retorne (a + b) / 2
	}
}
```

Comentário: uma função só pode `retorne` um valor. Para "devolver" dois, usam-se parâmetros por referência. As variáveis `a` e `b` são inicializadas com 0.0 porque o Portugol Studio não sabe que `lerDuasNotas` vai preenchê-las.

**Exercício 15.10**

```portugol
programa {
	inclua biblioteca Matematica --> mat

	funcao inicio() {
		real notas[4] = {6.0, 8.0, 10.0, 4.0}
		escreva("Desvio médio: ", desvioDaMedia(notas, 4), "\n")
	}

	funcao real mediaDoVetor(real v[], inteiro tamanho) {
		real soma = 0.0
		para (inteiro i = 0; i < tamanho; i++) {
			soma = soma + v[i]
		}
		retorne soma / tamanho
	}

	funcao real desvioDaMedia(real v[], inteiro tamanho) {
		real media = mediaDoVetor(v, tamanho)
		real soma = 0.0
		para (inteiro i = 0; i < tamanho; i++) {
			soma = soma + mat.valor_absoluto(v[i] - media)
		}
		retorne soma / tamanho
	}
}
```

Com as notas 6, 8, 10 e 4 (média 7), as distâncias são 1, 1, 3 e 3, e o desvio médio é `2.0`. Comentário: uma função chamando outra função que você escreveu. É assim que programas grandes são construídos: funções pequenas, combinadas.

**Exercício 15.11**

```portugol
programa {
	funcao inicio() {
		inteiro v[8] = {7, 3, 9, 1, 8, 2, 6, 5}

		ordenarVetor(v, 8)

		para (inteiro i = 0; i < 8; i++) {
			escreva(v[i], " ")
		}
		escreva("\n")
	}

	funcao ordenarVetor(inteiro v[], inteiro tamanho) {
		inteiro posMenor
		para (inteiro i = 0; i < tamanho - 1; i++) {
			posMenor = i
			para (inteiro j = i + 1; j < tamanho; j++) {
				se (v[j] < v[posMenor]) {
					posMenor = j
				}
			}
			trocarPosicoes(v, i, posMenor)
		}
	}

	funcao trocarPosicoes(inteiro v[], inteiro i, inteiro j) {
		inteiro aux = v[i]
		v[i] = v[j]
		v[j] = aux
	}
}
```

Saída: `1 2 3 5 6 7 8 9`. Comentário: por que não usar a função `trocar(inteiro &a, inteiro &b)` do Problema 3, chamando `trocar(v[i], v[posMenor])`? Porque o Portugol Studio não aceita uma posição de vetor num parâmetro por referência: ele responde "Não é possível passar uma expressão constante para o parâmetro". A saída é passar o vetor inteiro (que já vai por referência) e os dois índices.

**Exercício 15.12**

```portugol
programa {
	funcao inicio() {
		inteiro opcao
		inteiro quantidade = 0
		real soma = 0.0

		faca {
			opcao = mostrarMenuELerOpcao()
			escolha (opcao) {
				caso 1:
					soma = soma + lerNotaValida()
					quantidade++
					pare
				caso 2:
					mostrarMedia(soma, quantidade)
					pare
				caso 0:
					escreva("Até logo!\n")
					pare
				caso contrario:
					escreva("Opção inválida.\n")
			}
		} enquanto (opcao != 0)
	}

	funcao inteiro mostrarMenuELerOpcao() {
		inteiro opcao
		escreva("1 - Lançar nota\n")
		escreva("2 - Ver média da turma\n")
		escreva("0 - Sair\n")
		escreva("Opção: ")
		leia(opcao)
		retorne opcao
	}

	funcao real lerNotaValida() {
		real nota
		faca {
			escreva("Nota (0 a 10): ")
			leia(nota)
		} enquanto (nota < 0 ou nota > 10)
		retorne nota
	}

	funcao mostrarMedia(real soma, inteiro quantidade) {
		se (quantidade > 0) {
			escreva("Média da turma: ", soma / quantidade, "\n")
		} senao {
			escreva("Nenhuma nota lançada ainda.\n")
		}
	}
}
```

Comentário: compare com o Exemplo 10.3. O comportamento é o mesmo, mas a `inicio` agora cabe na tela e se lê como um índice do programa.

**Exercício 15.13**

```portugol
programa {
	funcao inicio() {
		escreva("mmc(12, 18) = ", mmc(12, 18), "\n")
	}

	funcao inteiro mdc(inteiro a, inteiro b) {
		inteiro resto
		enquanto (b != 0) {
			resto = a % b
			a = b
			b = resto
		}
		retorne a
	}

	funcao inteiro mmc(inteiro a, inteiro b) {
		retorne a / mdc(a, b) * b
	}
}
```

Saída: `mmc(12, 18) = 36`. Comentário: a conta foi escrita como `a / mdc(a, b) * b` (dividindo antes de multiplicar) para não estourar o limite do `inteiro` com números grandes. Como `a` é divisível pelo MDC, a divisão é exata.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		inteiro A, B

		leia(A)
		leia(B)

		escreva(mdc(A, B), "\n")
	}

	funcao inteiro mdc(inteiro a, inteiro b) {
		inteiro resto
		enquanto (b != 0) {
			resto = a % b
			a = b
			b = resto
		}
		retorne a
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | a | b | b != 0? | resto = a % b |
| --- | --- | --- | --- | --- |
| 1 | 48 | 18 | V | 12 |
| 2 | 18 | 12 | V | 6 |
| 3 | 12 | 6 | V | 0 |
| 4 | 6 | 0 | F: retorna 6 | |

Saída: `6`. Comentário: `a` e `b` são parâmetros por valor: a função pode alterá-los à vontade, sem afetar o `A` e o `B` da `inicio`. Mesmo com números perto de um bilhão, o algoritmo de Euclides termina em poucas dezenas de voltas, porque o resto diminui muito rapidamente.

**Problema 2.**

```portugol
programa {
	funcao inicio() {
		inteiro N
		logico achou

		leia(N)

		achou = falso
		para (inteiro p = 2; p + 2 <= N; p++) {
			se (ehPrimo(p) e ehPrimo(p + 2)) {
				escreva(p, " ", p + 2, "\n")
				achou = verdadeiro
			}
		}

		se (nao achou) {
			escreva("nenhum\n")
		}
	}

	funcao logico ehPrimo(inteiro n) {
		se (n < 2) {
			retorne falso
		}
		para (inteiro d = 2; d * d <= n; d++) {
			se (n % d == 0) {
				retorne falso
			}
		}
		retorne verdadeiro
	}
}
```

Teste de mesa com o exemplo 3 (N = 7):

| Passo | p | p + 2 <= 7? | ehPrimo(p) | ehPrimo(p + 2) | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | V | V | F (4) | |
| 2 | 3 | V | V | V (5) | `3 5` |
| 3 | 4 | V | F | (não testa) | |
| 4 | 5 | V | V | V (7) | `5 7` |
| 5 | 6 | F: sai | | | |

Comentário: com a função `ehPrimo`, a condição do laço principal se lê como a definição do problema: "p é primo e p + 2 é primo". No passo 3, o curto-circuito do `e` evita até a segunda chamada.

**Problema 3.**

```portugol
programa {
	funcao inicio() {
		inteiro A, B, C

		leia(A)
		leia(B)
		leia(C)

		se (A > B) {
			trocar(A, B)
		}
		se (B > C) {
			trocar(B, C)
		}
		se (A > B) {
			trocar(A, B)
		}

		escreva(A, " ", B, " ", C, "\n")
	}

	funcao trocar(inteiro &x, inteiro &y) {
		inteiro aux = x
		x = y
		y = aux
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Comparação | Troca? | A | B | C |
| --- | --- | --- | --- | --- | --- |
| 1 | leitura | | 9 | 2 | 5 |
| 2 | A > B (9 > 2) | sim | 2 | 9 | 5 |
| 3 | B > C (9 > 5) | sim | 2 | 5 | 9 |
| 4 | A > B (2 > 5) | não | 2 | 5 | 9 |

Saída: `2 5 9`. Comentário: depois dos passos 2 e 3, o maior número com certeza está em C (ele "afundou" como uma bolha). O passo 4 só precisa acertar A e B. Essa ideia, repetida para vetores maiores, é o algoritmo de ordenação conhecido como método da bolha (*bubble sort*).
