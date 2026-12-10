# Gabarito comentado – Capítulo 10 – A estrutura faca-enquanto: menus e validação

**Para pensar.** O programa funciona, e ainda fica mais curto que a versão com `enquanto`. Com `5`, `3`, `0`, a saída é `8`. Se o primeiro número for 0, o bloco executa uma vez, soma 0 (o que não muda nada) e sai: a saída é `0`, também correta.

| Passo | Volta | n lido | soma | n != 0? |
| --- | --- | --- | --- | --- |
| 1 | 1 | 5 | 5 | V: repete |
| 2 | 2 | 3 | 8 | V: repete |
| 3 | 3 | 0 | 8 | F: sai |

O truque só funciona porque somar o sentinela 0 é inofensivo. Se o sentinela fosse -1, ou se o programa **contasse** os valores, o `faca-enquanto` processaria o sentinela, e o resultado estaria errado. Por isso, com sentinela, o `enquanto` com leitura antes do laço continua sendo o padrão mais seguro.

**1.** a) 4 vezes (x vale 1, 2, 3, 4 no início de cada volta) b) 1 vez c) 0 vezes

**2.** a) `mes < 1 ou mes > 12` b) `turno != 'M' e turno != 'T' e turno != 'N'` c) `pizzas < 1 ou pizzas > 20` d) `senha < 1000 ou senha > 9999`

**3.** a) `faca-enquanto`: o menu aparece pelo menos uma vez. b) `enquanto`: o cliente pode não ter comprado nada. c) `faca-enquanto`: a idade precisa ser pedida pelo menos uma vez. d) `enquanto`: o sentinela pode ser o primeiro valor, e não pode ser processado.

**4.** O `;` depois de `enquanto (...)`. No Portugol Studio, ele é erro de sintaxe.

**5.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade

		faca
		{
			escreva("Idade (5 a 100): ")
			leia(idade)
		}
		enquanto (idade < 5 ou idade > 100)

		escreva("Idade aceita: ", idade, "\n")
	}
}
```

**6.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro opcao
		real a, b

		faca
		{
			escreva("1 - Somar\n")
			escreva("2 - Multiplicar\n")
			escreva("0 - Sair\n")
			escreva("Opção: ")
			leia(opcao)

			escolha (opcao)
			{
				caso 1:
					leia(a)
					leia(b)
					escreva("Soma: ", a + b, "\n")
					pare
				caso 2:
					leia(a)
					leia(b)
					escreva("Produto: ", a * b, "\n")
					pare
				caso 0:
					escreva("Fim.\n")
					pare
				caso contrario:
					escreva("Opção inválida.\n")
			}
		}
		enquanto (opcao != 0)
	}
}
```

**7.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro SECRETO = 42
		inteiro palpite, tentativas

		tentativas = 0
		faca
		{
			escreva("Seu palpite: ")
			leia(palpite)
			tentativas++

			se (palpite < SECRETO)
			{
				escreva("Mais alto\n")
			}
			senao se (palpite > SECRETO)
			{
				escreva("Mais baixo\n")
			}
		}
		enquanto (palpite != SECRETO)

		escreva("Acertou em ", tentativas, " tentativa(s)!\n")
	}
}
```

Com os palpites `50`, `25`, `42`: `Mais baixo`, `Mais alto` e `Acertou em 3 tentativa(s)!`.

**8.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro alunos, lidos
		real nota, soma

		faca
		{
			escreva("Número de alunos (1 a 50): ")
			leia(alunos)
		}
		enquanto (alunos < 1 ou alunos > 50)

		soma = 0.0
		lidos = 0
		enquanto (lidos < alunos)
		{
			faca
			{
				escreva("Nota do aluno ", lidos + 1, ": ")
				leia(nota)
			}
			enquanto (nota < 0 ou nota > 10)
			soma = soma + nota
			lidos++
		}

		escreva("Média da turma: ", soma / alunos, "\n")
	}
}
```

Comentário: os dois tipos de laço trabalham juntos: um `enquanto` por contagem (os alunos) e um `faca-enquanto` de validação (cada nota). Como `alunos` é pelo menos 1, a divisão é segura.

**9.**

```portugol
programa
{
	funcao inicio()
	{
		real n1, n2
		caracter resposta

		faca
		{
			escreva("Nota 1: ")
			leia(n1)
			escreva("Nota 2: ")
			leia(n2)
			escreva("Média: ", (n1 + n2) / 2, "\n")

			faca
			{
				escreva("Deseja calcular outra média? (S/N) ")
				leia(resposta)
			}
			enquanto (resposta != 'S' e resposta != 's' e resposta != 'N' e resposta != 'n')
		}
		enquanto (resposta == 'S' ou resposta == 's')
	}
}
```

**10.**

```portugol
programa
{
	funcao inicio()
	{
		real nota
		logico notaValida

		nota = 0.0
		notaValida = falso
		enquanto (nao notaValida)
		{
			escreva("Nota (0 a 10): ")
			leia(nota)
			se (nota >= 0 e nota <= 10)
			{
				notaValida = verdadeiro
			}
			senao
			{
				escreva("Nota inválida! Digite de novo.\n")
			}
		}

		escreva("Nota registrada: ", nota, "\n")
	}
}
```

Comentário: a flag começando em `falso` garante a primeira volta, que é exatamente o que o `faca-enquanto` faz sozinho. Compare os dois e decida qual você acha mais claro. Repare também no `nota = 0.0` antes do laço: sem ele, o Portugol Studio recusa o programa com "a variável nota pode não ter sido inicializada". Ele não consegue saber que a flag garante pelo menos uma volta do `enquanto`, então exige um valor inicial. Com o `faca-enquanto`, essa linha não é necessária.

**11.** Há dois problemas. O primeiro: não há `leia(r)` dentro do laço, então `r` nunca muda. O segundo, mais sutil, é a condição:

| Passo | r | r != 'S' | r != 'N' | `ou` | `e` |
| --- | --- | --- | --- | --- | --- |
| 1 | S | F | V | **V** | F |
| 2 | N | V | F | **V** | F |
| 3 | X | V | V | **V** | V |

Com `ou`, a coluna é toda V: o laço repetiria para sempre, mesmo com `leia`. Com `e`, só repete para letras inválidas. Correção:

```portugol
programa
{
	funcao inicio()
	{
		caracter r
		faca
		{
			escreva("Continuar? (S/N) ")
			leia(r)
		}
		enquanto (r != 'S' e r != 'N')
		escreva("Resposta: ", r, "\n")
	}
}
```

**12.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro opcao, vendas
		real valor, total, ultima

		vendas = 0
		total = 0.0
		ultima = 0.0

		faca
		{
			escreva("1 - Registrar venda\n")
			escreva("2 - Ver total\n")
			escreva("3 - Desfazer última venda\n")
			escreva("0 - Fechar o caixa\n")
			escreva("Opção: ")
			leia(opcao)

			escolha (opcao)
			{
				caso 1:
					faca
					{
						escreva("Valor: R$ ")
						leia(valor)
					}
					enquanto (valor <= 0)
					total = total + valor
					vendas++
					ultima = valor
					pare
				caso 2:
					escreva("Total: R$ ", total, " em ", vendas, " venda(s)\n")
					pare
				caso 3:
					se (ultima > 0)
					{
						total = total - ultima
						vendas--
						escreva("Venda de R$ ", ultima, " desfeita.\n")
						ultima = 0.0
					}
					senao
					{
						escreva("Nada para desfazer.\n")
					}
					pare
				caso 0:
					escreva("Caixa fechado: R$ ", total, " em ", vendas, " venda(s)\n")
					pare
				caso contrario:
					escreva("Opção inválida.\n")
			}
		}
		enquanto (opcao != 0)
	}
}
```

Comentário: para desfazer a última venda, é preciso guardar o valor dela (`ultima`). Depois de desfazer, `ultima` volta a 0, para que a mesma venda não seja desfeita duas vezes. Desfazer **várias** vendas seguidas exigiria guardar todas, o que só fica fácil com vetores (capítulo 12).

**13.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero, copia, invertido

		faca
		{
			escreva("Número inteiro positivo: ")
			leia(numero)
		}
		enquanto (numero <= 0)

		copia = numero
		invertido = 0
		enquanto (copia > 0)
		{
			invertido = invertido * 10 + copia % 10
			copia = copia / 10
		}

		se (invertido == numero)
		{
			escreva(numero, " é palíndromo\n")
		}
		senao
		{
			escreva(numero, " não é palíndromo\n")
		}
	}
}
```

| Volta | copia | copia % 10 | invertido | copia / 10 |
| --- | --- | --- | --- | --- |
| 1 | 4554 | 4 | 4 | 455 |
| 2 | 455 | 5 | 45 | 45 |
| 3 | 45 | 5 | 455 | 4 |
| 4 | 4 | 4 | 4554 | 0 |

Comentário: o laço trabalha numa **cópia**, porque ele destrói o número dígito a dígito, e o original é necessário na comparação final.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro S, T, tentativas

		leia(S)

		tentativas = 0
		faca
		{
			leia(T)
			tentativas++
		}
		enquanto (T != S)

		escreva(tentativas, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Volta | T lido | tentativas | T != S (1234)? |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1111 | 1 | V: repete |
| 2 | 2 | 4321 | 2 | V: repete |
| 3 | 3 | 1234 | 3 | F: sai |

Saída: `3`. O `faca-enquanto` é natural aqui: sempre há pelo menos uma tentativa, e a condição só pode ser testada depois de ler.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro V, cedulas

		leia(V)

		cedulas = 0
		faca
		{
			se (V >= 100)
			{
				V = V - 100
			}
			senao se (V >= 50)
			{
				V = V - 50
			}
			senao se (V >= 20)
			{
				V = V - 20
			}
			senao se (V >= 10)
			{
				V = V - 10
			}
			senao
			{
				V = V - 5
			}
			cedulas++
		}
		enquanto (V > 0)

		escreva(cedulas, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Volta | V (início) | Cédula entregue | V (fim) | cedulas | V > 0? |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 185 | 100 | 85 | 1 | V |
| 2 | 2 | 85 | 50 | 35 | 2 | V |
| 3 | 3 | 35 | 20 | 15 | 3 | V |
| 4 | 4 | 15 | 10 | 5 | 4 | V |
| 5 | 5 | 5 | 5 | 0 | 5 | F: sai |

Saída: `5`. Para 40, o laço entrega 20 e 20: `2`. Comentário: como V é pelo menos 5, sempre há pelo menos uma cédula, e o `faca-enquanto` cabe certinho. A estratégia de "sempre a maior cédula possível" se chama **algoritmo guloso**. Ela funciona para as cédulas do real, mas não para qualquer conjunto: com cédulas de 1, 3 e 4, o guloso entregaria 4 + 1 + 1 para o valor 6, quando 3 + 3 seria melhor.
