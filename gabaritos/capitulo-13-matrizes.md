# Gabarito comentado – Capítulo 13 – Matrizes

**Para pensar.** O programa calcula a **transposta** de `m`: as linhas de `m` viram colunas de `t`. A saída é:

```text
1 4
2 5
3 6
```

| Passo | i | j | m[i][j] | Atribuição |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 1 | t[0][0] = 1 |
| 2 | 0 | 1 | 2 | t[1][0] = 2 |
| 3 | 0 | 2 | 3 | t[2][0] = 3 |
| 4 | 1 | 0 | 4 | t[0][1] = 4 |
| 5 | 1 | 1 | 5 | t[1][1] = 5 |
| 6 | 1 | 2 | 6 | t[2][1] = 6 |

Repare que `t` tem as dimensões trocadas (3 × 2 em vez de 2 × 3).

**1.** a) 1 b) 8 c) 6 d) 14 e) não existe: erro de execução

**2.** a) 4, 5, 6 b) 3, 6, 9 c) 1, 5, 9 d) 3, 5, 7

**3.** 7 × 24 = 168 elementos. Por exemplo: cada linha é um dia da semana e cada coluna, uma hora do dia; `temperaturas[2][14]` seria a temperatura da quarta-feira (se a linha 0 for segunda) às 14h.

**4.** `caracter letras[2][3] = {{'a', 'b', 'c'}, {'d', 'e', 'f'}}`

**5.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 3
		inteiro m[N][N]
		inteiro soma, maior

		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = 0; j < N; j++)
			{
				leia(m[i][j])
			}
		}

		soma = 0
		maior = m[0][0]
		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = 0; j < N; j++)
			{
				soma = soma + m[i][j]
				se (m[i][j] > maior)
				{
					maior = m[i][j]
				}
			}
		}

		escreva("Soma: ", soma, "\n")
		escreva("Maior: ", maior, "\n")
	}
}
```

Comentário: o `maior` começa com o primeiro elemento, `m[0][0]`, a mesma técnica do capítulo 11.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 4
		inteiro m[N][N]
		inteiro principal, secundaria

		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = 0; j < N; j++)
			{
				leia(m[i][j])
			}
		}

		principal = 0
		secundaria = 0
		para (inteiro i = 0; i < N; i++)
		{
			principal = principal + m[i][i]
			secundaria = secundaria + m[i][N - 1 - i]
		}

		escreva("Diagonal principal: ", principal, "\n")
		escreva("Diagonal secundária: ", secundaria, "\n")
	}
}
```

**7.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro VENDEDORES = 3
		const inteiro DIAS = 5
		real vendas[VENDEDORES][DIAS]
		real total

		para (inteiro v = 0; v < VENDEDORES; v++)
		{
			para (inteiro d = 0; d < DIAS; d++)
			{
				leia(vendas[v][d])
			}
		}

		para (inteiro v = 0; v < VENDEDORES; v++)
		{
			total = 0.0
			para (inteiro d = 0; d < DIAS; d++)
			{
				total = total + vendas[v][d]
			}
			escreva("Vendedor ", v + 1, ": R$ ", total, "\n")
		}

		para (inteiro d = 0; d < DIAS; d++)
		{
			total = 0.0
			para (inteiro v = 0; v < VENDEDORES; v++)
			{
				total = total + vendas[v][d]
			}
			escreva("Dia ", d + 1, ": R$ ", total, "\n")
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
		inteiro m[N][N]

		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = 0; j < N; j++)
			{
				se (i == j)
				{
					m[i][j] = 1
				}
				senao
				{
					m[i][j] = 0
				}
				escreva(m[i][j], " ")
			}
			escreva("\n")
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
		const inteiro L = 3
		const inteiro C = 4
		inteiro m[L][C]
		inteiro negativos

		para (inteiro i = 0; i < L; i++)
		{
			para (inteiro j = 0; j < C; j++)
			{
				leia(m[i][j])
			}
		}

		negativos = 0
		para (inteiro i = 0; i < L; i++)
		{
			para (inteiro j = 0; j < C; j++)
			{
				se (m[i][j] < 0)
				{
					negativos++
					escreva("Negativo na linha ", i + 1, ", coluna ", j + 1, ": ", m[i][j], "\n")
				}
			}
		}
		escreva("Total de negativos: ", negativos, "\n")
	}
}
```

**10.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 4
		inteiro m[N][N]
		logico simetrica

		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = 0; j < N; j++)
			{
				leia(m[i][j])
			}
		}

		simetrica = verdadeiro
		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = i + 1; j < N; j++)
			{
				se (m[i][j] != m[j][i])
				{
					simetrica = falso
				}
			}
		}

		se (simetrica)
		{
			escreva("Simétrica\n")
		}
		senao
		{
			escreva("Não é simétrica\n")
		}
	}
}
```

Comentário: o laço de dentro começa em `i + 1`: basta comparar os elementos **acima** da diagonal com os de baixo. A diagonal não precisa ser comparada consigo mesma, e cada par só precisa ser comparado uma vez.

**11.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro FILEIRAS = 4
		const inteiro POLTRONAS = 6
		caracter mapa[FILEIRAS][POLTRONAS] = {
			{'X', 'X', 'L', 'L', 'X', 'X'},
			{'L', 'X', 'X', 'X', 'X', 'L'},
			{'L', 'L', 'L', 'X', 'L', 'L'},
			{'L', 'L', 'L', 'L', 'L', 'L'}
		}
		inteiro fileira, poltrona

		faca
		{
			escreva("Fileira (1 a 4): ")
			leia(fileira)
		}
		enquanto (fileira < 1 ou fileira > FILEIRAS)

		faca
		{
			escreva("Poltrona (1 a 6): ")
			leia(poltrona)
		}
		enquanto (poltrona < 1 ou poltrona > POLTRONAS)

		se (mapa[fileira - 1][poltrona - 1] == 'X')
		{
			escreva("Poltrona ocupada!\n")
		}
		senao
		{
			mapa[fileira - 1][poltrona - 1] = 'X'
			escreva("Reserva feita.\n")
			para (inteiro f = 0; f < FILEIRAS; f++)
			{
				para (inteiro p = 0; p < POLTRONAS; p++)
				{
					escreva(mapa[f][p], " ")
				}
				escreva("\n")
			}
		}
	}
}
```

Comentário: o usuário numera de 1 a 4 e de 1 a 6; a matriz, de 0 a 3 e de 0 a 5. O `- 1` faz a tradução, e a validação garante que o índice existe.

**12.**

```portugol
programa
{
	funcao inicio()
	{
		caracter t[3][3]
		logico venceu
		inteiro naLinha, naColuna

		para (inteiro i = 0; i < 3; i++)
		{
			para (inteiro j = 0; j < 3; j++)
			{
				leia(t[i][j])
			}
		}

		venceu = falso
		para (inteiro i = 0; i < 3; i++)
		{
			naLinha = 0
			naColuna = 0
			para (inteiro j = 0; j < 3; j++)
			{
				se (t[i][j] == 'X')
				{
					naLinha++
				}
				se (t[j][i] == 'X')
				{
					naColuna++
				}
			}
			se (naLinha == 3 ou naColuna == 3)
			{
				venceu = verdadeiro
			}
		}

		se (t[0][0] == 'X' e t[1][1] == 'X' e t[2][2] == 'X')
		{
			venceu = verdadeiro
		}
		se (t[0][2] == 'X' e t[1][1] == 'X' e t[2][0] == 'X')
		{
			venceu = verdadeiro
		}

		se (venceu)
		{
			escreva("X venceu\n")
		}
		senao
		{
			escreva("X não venceu\n")
		}
	}
}
```

Comentário: no mesmo laço, `t[i][j]` percorre a **linha** `i` e `t[j][i]` percorre a **coluna** `i`. As diagonais, só três casas cada, são testadas diretamente.

**13.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro ALUNOS = 3
		const inteiro BIMESTRES = 4
		cadeia nomes[ALUNOS] = {"Bia", "Caio", "Davi"}
		real notas[ALUNOS][BIMESTRES]
		inteiro melhor

		para (inteiro a = 0; a < ALUNOS; a++)
		{
			para (inteiro b = 0; b < BIMESTRES; b++)
			{
				leia(notas[a][b])
			}
		}

		para (inteiro b = 0; b < BIMESTRES; b++)
		{
			melhor = 0
			para (inteiro a = 1; a < ALUNOS; a++)
			{
				se (notas[a][b] > notas[melhor][b])
				{
					melhor = a
				}
			}
			escreva(b + 1, "º bimestre: ", nomes[melhor], " (", notas[melhor][b], ")\n")
		}
	}
}
```

Comentário: é o artilheiro do capítulo 12 (guardar a **posição** do maior), aplicado a cada coluna da matriz.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro MAX = 20
		inteiro campo[MAX][MAX]
		inteiro L, C, minas

		leia(L)
		leia(C)
		para (inteiro i = 0; i < L; i++)
		{
			para (inteiro j = 0; j < C; j++)
			{
				leia(campo[i][j])
			}
		}

		para (inteiro i = 0; i < L; i++)
		{
			para (inteiro j = 0; j < C; j++)
			{
				se (campo[i][j] == 1)
				{
					escreva("*")
				}
				senao
				{
					minas = 0
					para (inteiro vi = i - 1; vi <= i + 1; vi++)
					{
						para (inteiro vj = j - 1; vj <= j + 1; vj++)
						{
							se (vi >= 0 e vi < L e vj >= 0 e vj < C)
							{
								minas = minas + campo[vi][vj]
							}
						}
					}
					escreva(minas)
				}
			}
			escreva("\n")
		}
	}
}
```

Teste de mesa para a casa (1, 0) do exemplo 1 (vizinhança das linhas 0 a 2, colunas −1 a 1):

| Passo | vi | vj | Dentro do tabuleiro? | campo[vi][vj] | minas |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | -1 | F | – | 0 |
| 2 | 0 | 0 | V | 1 | 1 |
| 3 | 0 | 1 | V | 0 | 1 |
| 4 | 1 | -1 | F | – | 1 |
| 5 | 1 | 0 | V | 0 (a própria casa) | 1 |
| 6 | 1 | 1 | V | 0 | 1 |
| 7 | 2 | -1 | F | – | 1 |
| 8 | 2 | 0 | V | 0 | 1 |
| 9 | 2 | 1 | V | 1 | 2 |

Resultado: `2`, o primeiro caractere da linha `221`. Comentário: quatro laços aninhados! Os dois de fora visitam cada casa; os dois de dentro, a vizinhança 3 × 3. A condição `vi >= 0 e vi < L e vj >= 0 e vj < C` impede o acesso fora da matriz nas bordas, e o curto-circuito do `e` garante que `campo[vi][vj]` só é lido com índices válidos. A própria casa entra na soma, mas, como ela é livre (0), não altera o resultado.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro MAX = 10
		inteiro m[MAX][MAX]
		inteiro N, alvo, soma, somaColuna, diag1, diag2
		logico magico

		leia(N)
		para (inteiro i = 0; i < N; i++)
		{
			para (inteiro j = 0; j < N; j++)
			{
				leia(m[i][j])
			}
		}

		// a soma da primeira linha é o alvo
		alvo = 0
		para (inteiro j = 0; j < N; j++)
		{
			alvo = alvo + m[0][j]
		}

		magico = verdadeiro
		para (inteiro i = 0; i < N; i++)
		{
			soma = 0
			somaColuna = 0
			para (inteiro j = 0; j < N; j++)
			{
				soma = soma + m[i][j]
				somaColuna = somaColuna + m[j][i]
			}
			se (soma != alvo ou somaColuna != alvo)
			{
				magico = falso
			}
		}

		diag1 = 0
		diag2 = 0
		para (inteiro i = 0; i < N; i++)
		{
			diag1 = diag1 + m[i][i]
			diag2 = diag2 + m[i][N - 1 - i]
		}
		se (diag1 != alvo ou diag2 != alvo)
		{
			magico = falso
		}

		se (magico)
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

Teste de mesa com o exemplo 1 (alvo = 2 + 7 + 6 = 15):

| Passo | i | Soma da linha i | Soma da coluna i | Alguma diferente de 15? | magico |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 15 | 2 + 9 + 4 = 15 | F | V |
| 2 | 1 | 15 | 7 + 5 + 3 = 15 | F | V |
| 3 | 2 | 15 | 6 + 1 + 8 = 15 | F | V |
| 4 | diagonais | 2 + 5 + 8 = 15 | 6 + 5 + 4 = 15 | F | V |

Saída: `S`. Comentário: a técnica do exercício 12 aparece de novo: no mesmo laço, `m[i][j]` soma a linha `i` e `m[j][i]` soma a coluna `i`. Usar a primeira linha como "alvo" evita ter que adivinhar qual deveria ser a soma.
