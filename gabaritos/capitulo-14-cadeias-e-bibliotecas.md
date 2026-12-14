# Gabarito comentado – Capítulo 14 – Cadeias e bibliotecas do Portugol Studio

**Para pensar.** O programa conta quantas letras `a` a palavra tem, sem diferenciar maiúsculas de minúsculas. Com `banana`, a saída é `3`. Com `Arara`, também é `3`: o `caixa_baixa` transforma o `A` inicial em `a` antes da contagem.

| Passo | i | caractere de "arara" | == 'a'? | conta |
| --- | --- | --- | --- | --- |
| 1 | 0 | a | V | 1 |
| 2 | 1 | r | F | 1 |
| 3 | 2 | a | V | 2 |
| 4 | 3 | r | F | 2 |
| 5 | 4 | a | V | 3 |

Sem a linha do `caixa_baixa`, `Arara` daria 2, porque `'A'` é diferente de `'a'`.

**Exercício 14.1**

a) 9.0
b) 3.0
c) 7.9
d) 15 (o espaço conta)
e) `'l'` (H=0, e=1, l=2)
f) `"Notas"`
g) 24

**Exercício 14.2** `inclua biblioteca Texto --> t`, e a chamada fica `t.caixa_alta(turma)`.

**Exercício 14.3** A função devolve a cadeia em maiúsculas, mas o resultado não é guardado em lugar nenhum: o programa roda, sem erro e sem efeito. Correção: `turma = tx.caixa_alta(turma)`.

**Exercício 14.4** 2 voltas: `i = 0` visita `'1'` e `i = 1` visita `'A'`.

**Exercício 14.5**

```portugol
programa {
	inclua biblioteca Matematica --> mat

	funcao inicio() {
		real raio, area

		escreva("Raio: ")
		leia(raio)

		area = mat.PI * mat.potencia(raio, 2.0)

		escreva("Área: ", mat.arredondar(area, 2), "\n")
	}
}
```

Com raio 3, a saída é `Área: 28.27`.

**Exercício 14.6**

```portugol
programa {
	inclua biblioteca Matematica --> mat

	funcao inicio() {
		real n1, n2, n3, media

		leia(n1)
		leia(n2)
		leia(n3)

		media = (n1 + n2 + n3) / 3
		escreva("Média: ", mat.arredondar(media, 1), "\n")
	}
}
```

Com 7.0, 8.0 e 8.0 (média 7.666...), a saída é `Média: 7.7`.

**Exercício 14.7**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia palavra

		leia(palavra)

		para (inteiro i = 0; i < tx.numero_caracteres(palavra); i++) {
			escreva(tx.obter_caracter(palavra, i), "\n")
		}
		escreva("Total: ", tx.numero_caracteres(palavra), " letras\n")
	}
}
```

**Exercício 14.8**

```portugol
programa {
	inclua biblioteca Util --> u

	funcao inicio() {
		inteiro d1, d2

		para (inteiro lancamento = 1; lancamento <= 10; lancamento++) {
			d1 = u.sorteia(1, 6)
			d2 = u.sorteia(1, 6)
			escreva("Lançamento ", lancamento, ": ", d1, " + ", d2, " = ", d1 + d2, "\n")
		}
	}
}
```

**Exercício 14.9**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia nome
		inteiro espaco

		escreva("Nome completo: ")
		leia(nome)

		espaco = tx.posicao_texto(" ", nome, 0)
		se (espaco == -1) {
			escreva("Primeiro nome: ", nome, "\n")
		} senao {
			escreva("Primeiro nome: ", tx.extrair_subtexto(nome, 0, espaco), "\n")
		}
	}
}
```

Comentário: o `extrair_subtexto` vai da posição inicial até antes da final, então `(nome, 0, espaco)` pega exatamente o primeiro nome, sem o espaço. O `se` trata o caso de um nome sem sobrenome, em que `posicao_texto` devolve −1.

**Exercício 14.10**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia frase, invertida

		leia(frase)

		invertida = ""
		para (inteiro i = tx.numero_caracteres(frase) - 1; i >= 0; i--) {
			invertida = invertida + tx.obter_caracter(frase, i)
		}

		escreva(invertida, "\n")
	}
}
```

**Exercício 14.11**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia frase
		caracter c, anterior
		inteiro palavras

		leia(frase)

		palavras = 0
		anterior = ' '
		para (inteiro i = 0; i < tx.numero_caracteres(frase); i++) {
			c = tx.obter_caracter(frase, i)
			se (anterior == ' ' e c != ' ') {
				palavras++
			}
			anterior = c
		}

		escreva(palavras, " palavra(s)\n")
	}
}
```

Comentário: é o Exemplo 14.4 com um contador no lugar da cadeia de iniciais. Cada palavra começa com um não-espaço depois de um espaço, então vários espaços seguidos não atrapalham.

**Exercício 14.12**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia senha
		caracter c
		logico temDigito, temMaiuscula

		leia(senha)

		temDigito = falso
		temMaiuscula = falso
		para (inteiro i = 0; i < tx.numero_caracteres(senha); i++) {
			c = tx.obter_caracter(senha, i)
			se (c >= '0' e c <= '9') {
				temDigito = verdadeiro
			}
			se (c >= 'A' e c <= 'Z') {
				temMaiuscula = verdadeiro
			}
		}

		se (tx.numero_caracteres(senha) >= 8 e temDigito e temMaiuscula) {
			escreva("Senha forte\n")
		} senao {
			se (tx.numero_caracteres(senha) < 8) {
				escreva("Falta: pelo menos 8 caracteres\n")
			}
			se (nao temDigito) {
				escreva("Falta: pelo menos um dígito\n")
			}
			se (nao temMaiuscula) {
				escreva("Falta: pelo menos uma letra maiúscula\n")
			}
		}
	}
}
```

**Exercício 14.13**

```portugol
programa {
	inclua biblioteca Util --> u

	funcao inicio() {
		const inteiro N = 6
		cadeia nomes[N]
		cadeia aux
		inteiro j

		para (inteiro i = 0; i < N; i++) {
			leia(nomes[i])
		}

		para (inteiro i = 0; i < N; i++) {
			j = u.sorteia(0, N - 1)
			aux = nomes[i]
			nomes[i] = nomes[j]
			nomes[j] = aux
		}

		para (inteiro i = 0; i < N; i += 2) {
			escreva("Dupla: ", nomes[i], " e ", nomes[i + 1], "\n")
		}
	}
}
```

Comentário: quando o sorteio dá `j == i`, a troca não muda nada, e está tudo bem. O último laço anda de 2 em 2 para formar as duplas (0 e 1, 2 e 3, 4 e 5).

### Treino olímpico

**Problema 1.**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia P
		inteiro n
		logico palindromo

		leia(P)
		n = tx.numero_caracteres(P)

		palindromo = verdadeiro
		para (inteiro i = 0; i < n / 2; i++) {
			se (tx.obter_caracter(P, i) != tx.obter_caracter(P, n - 1 - i)) {
				palindromo = falso
			}
		}

		se (palindromo) {
			escreva("S\n")
		} senao {
			escreva("N\n")
		}
	}
}
```

Teste de mesa com o exemplo 3 (`portugol`, n = 8):

| Passo | i | n − 1 − i | Caractere i | Caractere n − 1 − i | Iguais? | palindromo |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 7 | p | l | F | F |
| 2 | 1 | 6 | o | o | V | F |
| 3 | 2 | 5 | r | g | F | F |
| 4 | 3 | 4 | t | u | F | F |

Saída: `N`. Comentário: é a mesma ideia do "Para pensar" do capítulo 12 (inverter o vetor), só que comparando em vez de trocar: a primeira letra com a última, a segunda com a penúltima, até o meio. Com uma letra só (exemplo 4), `1 / 2` é 0, o laço não executa e a resposta é `S`.

**Problema 2.**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia alfabeto = "abcdefghijklmnopqrstuvwxyz"
		cadeia M, cifrada, letra
		inteiro K, posicao

		leia(K)
		leia(M)

		cifrada = ""
		para (inteiro i = 0; i < tx.numero_caracteres(M); i++) {
			letra = tx.extrair_subtexto(M, i, i + 1)
			posicao = tx.posicao_texto(letra, alfabeto, 0)
			se (posicao == -1) {
				cifrada = cifrada + letra
			} senao {
				cifrada = cifrada + tx.obter_caracter(alfabeto, (posicao + K) % 26)
			}
		}

		escreva(cifrada, "\n")
	}
}
```

Teste de mesa com o exemplo 2 (K = 1, `xyz`):

| Passo | i | letra | posicao no alfabeto | (posicao + 1) % 26 | Letra cifrada | cifrada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | x | 23 | 24 | y | `"y"` |
| 2 | 1 | y | 24 | 25 | z | `"yz"` |
| 3 | 2 | z | 25 | 0 | a | `"yza"` |

Saída: `yza`. Comentário: o `% 26` faz a "volta" do fim do alfabeto para o começo, como os ponteiros de um relógio. A letra é extraída como cadeia de um caractere (`extrair_subtexto(M, i, i + 1)`), porque `posicao_texto` procura uma cadeia dentro de outra. O espaço não está no alfabeto (posição −1) e é copiado sem mudança.

**Problema 3.**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia F
		caracter c
		inteiro vogais

		leia(F)
		F = tx.caixa_baixa(F)

		vogais = 0
		para (inteiro i = 0; i < tx.numero_caracteres(F); i++) {
			c = tx.obter_caracter(F, i)
			se (c == 'a' ou c == 'e' ou c == 'i' ou c == 'o' ou c == 'u') {
				vogais++
			}
		}

		escreva(vogais, "\n")
	}
}
```

Teste de mesa com o exemplo 1 (`bom dia, turma!` depois do `caixa_baixa`), mostrando só os caracteres que são vogais:

| Passo | i | c | vogais |
| --- | --- | --- | --- |
| 1 | 1 | o | 1 |
| 2 | 5 | i | 2 |
| 3 | 6 | a | 3 |
| 4 | 10 | u | 4 |
| 5 | 13 | a | 5 |

Saída: `5`. Comentário: em vez de testar as maiúsculas e as minúsculas (dez comparações), o programa converte a frase inteira para minúsculas antes de contar. Pontuação e espaços não são vogais e simplesmente não entram na contagem.
