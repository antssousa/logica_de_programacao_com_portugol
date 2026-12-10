# Gabarito comentado – Capítulo 12 – Vetores

**Para pensar.** O programa **inverte** o vetor no lugar. A saída é `5 4 3 2 1`.

| Passo | i | N - 1 - i | Troca | Vetor depois da volta |
| --- | --- | --- | --- | --- |
| 1 | – | – | – | 1 2 3 4 5 |
| 2 | 0 | 4 | v[0] ↔ v[4] | 5 2 3 4 1 |
| 3 | 1 | 3 | v[1] ↔ v[3] | 5 4 3 2 1 |
| 4 | 2 | – | `2 < 5 / 2` é falso (5 / 2 = 2): sai | 5 4 3 2 1 |

O laço vai só até a metade porque cada volta troca **dois** elementos, um do começo e um do fim. Se fosse até o fim, a segunda metade das trocas "desfaria" a primeira, e o vetor voltaria ao original. O elemento do meio (o 3) fica onde está. As três linhas com `aux` são a troca com variável auxiliar do capítulo 3.

**1.** a) 4 b) 42 c) 31 d) `v[4]` = 23 e) não existe: erro de execução (índices de 0 a 5)

**2.** a) `real medias[35]` b) `cadeia meses[12] = {"janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"}` c) `real temperaturas[7]`

**3.** Saída: `1 2 4 8 16`. Cada posição é o dobro da anterior.

| i | v[i - 1] | v[i] = v[i - 1] * 2 |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 2 | 4 |
| 3 | 4 | 8 |
| 4 | 8 | 16 |

**4.** `contagem[11]` tem índices de 0 a 10, então `i <= 10` visita exatamente todos. `notas[10]` tem índices de 0 a 9; com `i <= 10`, a última volta tentaria `notas[10]`, que não existe. Para esse vetor, o certo é `i < 10`.

**5.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 8
		inteiro v[N]
		inteiro soma, pares

		para (inteiro i = 0; i < N; i++)
		{
			leia(v[i])
		}

		soma = 0
		pares = 0
		para (inteiro i = 0; i < N; i++)
		{
			soma = soma + v[i]
			se (v[i] % 2 == 0)
			{
				pares++
			}
		}
		escreva("Soma: ", soma, "\n")
		escreva("Pares: ", pares, "\n")

		escreva("Índices pares: ")
		para (inteiro i = 0; i < N; i += 2)
		{
			escreva(v[i], " ")
		}
		escreva("\n")
	}
}
```

Comentário: repare na diferença entre "números pares" (`v[i] % 2 == 0`, olha o **valor**) e "índices pares" (`i += 2`, olha a **posição**).

**6.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro DIAS = 7
		real temperaturas[DIAS]
		real soma, media

		soma = 0.0
		para (inteiro i = 0; i < DIAS; i++)
		{
			escreva("Temperatura do dia ", i + 1, ": ")
			leia(temperaturas[i])
			soma = soma + temperaturas[i]
		}
		media = soma / DIAS

		escreva("Média: ", media, "\n")
		para (inteiro i = 0; i < DIAS; i++)
		{
			se (temperaturas[i] < media)
			{
				escreva("Dia ", i + 1, ": ", temperaturas[i], "\n")
			}
		}
	}
}
```

Comentário: a soma pode ser feita no mesmo laço da leitura. O que **não** pode é a comparação com a média, que só existe depois de ler tudo.

**7.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 6
		cadeia nomes[N]
		cadeia procurado
		inteiro posicao

		para (inteiro i = 0; i < N; i++)
		{
			escreva("Nome ", i + 1, ": ")
			leia(nomes[i])
		}

		escreva("Procurar: ")
		leia(procurado)

		posicao = -1
		para (inteiro i = 0; i < N; i++)
		{
			se (nomes[i] == procurado e posicao == -1)
			{
				posicao = i
			}
		}

		se (posicao != -1)
		{
			escreva("Encontrado na posição ", posicao + 1, "\n")
		}
		senao
		{
			escreva("Não encontrado\n")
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
		const inteiro N = 5
		cadeia nomes[N]
		real medias[N]

		para (inteiro i = 0; i < N; i++)
		{
			escreva("Nome: ")
			leia(nomes[i])
			escreva("Média: ")
			leia(medias[i])
		}

		para (inteiro i = 0; i < N; i++)
		{
			escreva(nomes[i], ": ")
			se (medias[i] >= 7)
			{
				escreva("Aprovado\n")
			}
			senao
			{
				escreva("Recuperação\n")
			}
		}
	}
}
```

**9.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 10
		inteiro v[N]

		para (inteiro i = 0; i < N; i++)
		{
			leia(v[i])
		}

		para (inteiro i = N - 1; i >= 0; i--)
		{
			escreva(v[i], " ")
		}
		escreva("\n")
	}
}
```

Comentário: o vetor não muda; só a ordem em que é **percorrido**. O laço começa no último índice (`N - 1`) e desce até 0.

**10.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 10
		inteiro v[N]
		inteiro diferentes
		logico repetido

		para (inteiro i = 0; i < N; i++)
		{
			leia(v[i])
		}

		diferentes = 0
		para (inteiro i = 0; i < N; i++)
		{
			// v[i] já apareceu antes da posição i?
			repetido = falso
			para (inteiro j = 0; j < i; j++)
			{
				se (v[j] == v[i])
				{
					repetido = verdadeiro
				}
			}
			se (nao repetido)
			{
				diferentes++
			}
		}

		escreva(diferentes, "\n")
	}
}
```

Comentário: cada número é contado só na sua **primeira** aparição. O laço de dentro olha só as posições **anteriores** a `i` (`j < i`). Laços aninhados (capítulo 11) com vetores são muito comuns.

**11.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro faces[7]
		inteiro resultado

		para (inteiro f = 0; f <= 6; f++)
		{
			faces[f] = 0
		}

		para (inteiro lancamento = 1; lancamento <= 20; lancamento++)
		{
			leia(resultado)
			se (resultado >= 1 e resultado <= 6)
			{
				faces[resultado]++
			}
		}

		para (inteiro f = 1; f <= 6; f++)
		{
			escreva(f, ": ")
			para (inteiro k = 1; k <= faces[f]; k++)
			{
				escreva("*")
			}
			escreva("\n")
		}
	}
}
```

Comentário: o vetor tem 7 posições para que o índice seja a própria face (1 a 6); a posição 0 fica sem uso. É um desperdício pequeno que deixa o código mais simples. A alternativa seria `faces[6]` com `faces[resultado - 1]++`.

**12.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 5
		inteiro a[N], b[N], c[N]

		para (inteiro i = 0; i < N; i++)
		{
			leia(a[i])
		}
		para (inteiro i = 0; i < N; i++)
		{
			leia(b[i])
		}

		para (inteiro i = 0; i < N; i++)
		{
			c[i] = a[i] + b[i]
		}

		para (inteiro i = 0; i < N; i++)
		{
			escreva(a[i], " + ", b[i], " = ", c[i], "\n")
		}
	}
}
```

**13.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 8
		real notas[N]
		real aux
		inteiro posMenor

		para (inteiro i = 0; i < N; i++)
		{
			leia(notas[i])
		}

		para (inteiro i = 0; i < N - 1; i++)
		{
			posMenor = i
			para (inteiro j = i + 1; j < N; j++)
			{
				se (notas[j] < notas[posMenor])
				{
					posMenor = j
				}
			}
			aux = notas[i]
			notas[i] = notas[posMenor]
			notas[posMenor] = aux
		}

		para (inteiro i = 0; i < N; i++)
		{
			escreva(notas[i], " ")
		}
		escreva("\n")
	}
}
```

Os quatro primeiros passos para as notas `7 3 9 1 8 2 6 5`:

| Passo | i | Menor entre i e 7 | posMenor | Troca | Vetor depois |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 3 | notas[0] ↔ notas[3] | 1 3 9 7 8 2 6 5 |
| 2 | 1 | 2 | 5 | notas[1] ↔ notas[5] | 1 2 9 7 8 3 6 5 |
| 3 | 2 | 3 | 5 | notas[2] ↔ notas[5] | 1 2 3 7 8 9 6 5 |
| 4 | 3 | 5 | 7 | notas[3] ↔ notas[7] | 1 2 3 5 8 9 6 7 |

Comentário: o mesmo código ordena 8 ou 8000 notas; basta mudar `N`. Compare com os seis `senao se` para três números do capítulo 7.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro MAX_CANDIDATOS = 10
		inteiro votos[MAX_CANDIDATOS + 1]
		inteiro C, V, voto, vencedor

		leia(C)
		leia(V)

		para (inteiro k = 0; k <= MAX_CANDIDATOS; k++)
		{
			votos[k] = 0
		}

		para (inteiro i = 1; i <= V; i++)
		{
			leia(voto)
			se (voto >= 1 e voto <= C)
			{
				votos[voto]++
			}
		}

		vencedor = 1
		para (inteiro k = 2; k <= C; k++)
		{
			se (votos[k] > votos[vencedor])
			{
				vencedor = k
			}
		}

		escreva(vencedor, " ", votos[vencedor], "\n")
	}
}
```

Teste de mesa com o exemplo 1 (C = 3; votos 2, 1, 2, 3, 2, 9, 1):

| Passo | voto | válido? | votos[1] | votos[2] | votos[3] |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | V | 0 | 1 | 0 |
| 2 | 1 | V | 1 | 1 | 0 |
| 3 | 2 | V | 1 | 2 | 0 |
| 4 | 3 | V | 1 | 2 | 1 |
| 5 | 2 | V | 1 | 3 | 1 |
| 6 | 9 | F (nulo) | 1 | 3 | 1 |
| 7 | 1 | V | 2 | 3 | 1 |

Depois, a busca do maior: começa com o candidato 1 (2 votos); o 2 tem 3 > 2 e assume; o 3 tem 1. Saída: `2 3`. Comentário: o vetor é declarado com o tamanho **máximo** permitido pelas restrições (10 candidatos, mais a posição 0, que não é usada), porque o tamanho precisa ser constante. No exemplo 2, os dois empatam com 2 votos; como a comparação é `>` (e não `>=`), o candidato 2 não toma o lugar do 1, e o desempate pelo menor número sai de graça.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro MAX = 100
		inteiro v[MAX]
		inteiro N

		leia(N)
		para (inteiro i = 0; i < N; i++)
		{
			leia(v[i])
		}

		para (inteiro i = N - 1; i >= 0; i--)
		{
			escreva(v[i])
			se (i > 0)
			{
				escreva(" ")
			}
		}
		escreva("\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | i | v[i] | i > 0? | Saída acumulada |
| --- | --- | --- | --- | --- |
| 1 | 3 | 40 | V | `40 ` |
| 2 | 2 | 30 | V | `40 30 ` |
| 3 | 1 | 20 | V | `40 30 20 ` |
| 4 | 0 | 10 | F | `40 30 20 10` |

Comentário: dois detalhes de olimpíada. O vetor tem o tamanho máximo (100), mas só as N primeiras posições são usadas. E o `se (i > 0)` evita um espaço sobrando no fim da linha, que alguns juízes automáticos consideram erro.

**Problema 3.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro MAX = 100
		cadeia nomes[MAX]
		inteiro tempos[MAX]
		inteiro N, soma
		real media
		logico alguem

		leia(N)
		soma = 0
		para (inteiro i = 0; i < N; i++)
		{
			leia(nomes[i])
			leia(tempos[i])
			soma = soma + tempos[i]
		}
		media = soma * 1.0 / N

		alguem = falso
		para (inteiro i = 0; i < N; i++)
		{
			se (tempos[i] > media)
			{
				escreva(nomes[i], "\n")
				alguem = verdadeiro
			}
		}

		se (nao alguem)
		{
			escreva("ninguem\n")
		}
	}
}
```

Teste de mesa com o exemplo 1 (média = 32 / 4 = 8.0):

| Passo | i | nomes[i] | tempos[i] | tempos[i] > 8.0? | alguem | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | Ana | 10 | V | V | `Ana` |
| 2 | 1 | Bia | 2 | F | V | |
| 3 | 2 | Caio | 15 | V | V | `Caio` |
| 4 | 3 | Davi | 5 | F | V | |

Comentário: o `soma * 1.0 / N` força a divisão real (capítulo 4): com média 7.5, por exemplo, um tempo de 7 não pode passar como "maior que a média" por causa de um arredondamento. No exemplo 2, todos esperaram exatamente a média (5 > 5 é falso), e a flag `alguem` continua falsa: saída `ninguem`.
