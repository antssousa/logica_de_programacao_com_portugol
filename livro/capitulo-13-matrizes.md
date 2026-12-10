# Capítulo 13 – Matrizes

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Representar dados organizados em linhas e colunas com uma matriz.
2. Declarar matrizes e acessar seus elementos com `m[linha][coluna]`.
3. Percorrer uma matriz com dois `para` aninhados, por linhas e por colunas.
4. Calcular totais por linha, por coluna e nas diagonais.

---

## Situação-problema: quatro bimestres

O ano letivo tem quatro bimestres, e cada aluno tem uma nota por bimestre. A professora Helena desenhou no quadro o boletim que quer imprimir:

| Aluno | 1º bim. | 2º bim. | 3º bim. | 4º bim. | Média final |
| --- | --- | --- | --- | --- | --- |
| Bia | 8.0 | 9.0 | 7.5 | 9.5 | ? |
| Caio | 5.0 | 6.5 | 7.0 | 8.0 | ? |
| Davi | 7.0 | 7.0 | 8.0 | 6.0 | ? |

> — Com vetor, eu guardaria as notas de **um** bimestre para todos os alunos — pensou a Bia. — Ou as de **um** aluno em todos os bimestres. Mas eu preciso das duas coisas ao mesmo tempo.

O Caio sugeriu quatro vetores paralelos: `bim1`, `bim2`, `bim3` e `bim4`. Funciona, mas a média de um aluno vira `(bim1[i] + bim2[i] + bim3[i] + bim4[i]) / 4`, e não dá para percorrer os bimestres com um `para`, pela mesma razão que não dava para percorrer `nota1`, `nota2`... no capítulo 12.

A tabela da professora tem **duas** dimensões: linhas (alunos) e colunas (bimestres). Precisamos de uma estrutura com dois índices.

---

## 13.1 Linhas e colunas

Uma **matriz** é um vetor de duas dimensões: uma tabela em que cada elemento é identificado por **dois** índices, o da **linha** e o da **coluna**. Assim como no vetor, todos os elementos são do mesmo tipo, e os índices começam em 0.

O boletim, como matriz `notas`, fica assim:

| | coluna 0 | coluna 1 | coluna 2 | coluna 3 |
| --- | --- | --- | --- | --- |
| **linha 0** (Bia) | 8.0 | 9.0 | 7.5 | 9.5 |
| **linha 1** (Caio) | 5.0 | 6.5 | 7.0 | 8.0 |
| **linha 2** (Davi) | 7.0 | 7.0 | 8.0 | 6.0 |

`notas[1][2]` é a nota do Caio (linha 1) no 3º bimestre (coluna 2): 7.0.

Você já usa matrizes sem perceber: a tabela de horários da escola (dias × aulas), o mapa de poltronas do cinema (fileiras × assentos), uma planilha eletrônica, o tabuleiro de xadrez, a tela do celular (cada pixel numa linha e numa coluna).

---

## 13.2 Declaração e acesso m[linha][coluna]

```text
tipo nome[LINHAS][COLUNAS]
```

**Exemplo 13.1 – Declarando o boletim**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro ALUNOS = 3
		const inteiro BIMESTRES = 4
		real notas[ALUNOS][BIMESTRES] = {
			{8.0, 9.0, 7.5, 9.5},
			{5.0, 6.5, 7.0, 8.0},
			{7.0, 7.0, 8.0, 6.0}
		}

		escreva("Caio, 3º bimestre: ", notas[1][2], "\n")
		escreva("Davi, 1º bimestre: ", notas[2][0], "\n")

		notas[1][0] = 6.0
		escreva("Caio, 1º bimestre (corrigida): ", notas[1][0], "\n")
	}
}
```

```text
Caio, 3º bimestre: 7.0
Davi, 1º bimestre: 7.0
Caio, 1º bimestre (corrigida): 6.0
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `real notas[ALUNOS][BIMESTRES]` | Matriz de 3 linhas e 4 colunas: 12 reais. Os tamanhos são constantes, como no vetor. |
| `= { {...}, {...}, {...} }` | Inicialização: uma lista de **linhas**, cada linha com sua lista de valores entre chaves. |
| `notas[1][2]` | Primeiro o índice da **linha**, depois o da **coluna**. Cada par de colchetes separado. |
| `notas[1][0] = 6.0` | Cada elemento se comporta como uma variável comum. |

> **Atenção:** a ordem é sempre **[linha][coluna]**. Trocar a ordem (`notas[2][1]` quando queria `notas[1][2]`) não dá erro se os dois índices forem válidos: o programa simplesmente pega o valor errado. E, numa matriz 3 × 4, `notas[3][1]` é erro de execução (a linha 3 não existe).

> **Dica:** um jeito de lembrar: "**L**inha vem antes de **C**oluna, como no alfabeto". Ou pense na batalha naval: primeiro a letra da linha, depois o número da coluna.

---

## 13.3 Percorrendo com dois para

Para visitar todos os elementos, usamos dois `para` aninhados (capítulo 11): o de fora percorre as **linhas**, o de dentro percorre as **colunas** de cada linha.

**Exemplo 13.2 – Boletim completo com média final**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro ALUNOS = 3
		const inteiro BIMESTRES = 4
		cadeia nomes[ALUNOS] = {"Bia", "Caio", "Davi"}
		real notas[ALUNOS][BIMESTRES]
		real soma

		// leitura: linha por linha
		para (inteiro a = 0; a < ALUNOS; a++)
		{
			escreva("Notas de ", nomes[a], " (4 bimestres):\n")
			para (inteiro b = 0; b < BIMESTRES; b++)
			{
				leia(notas[a][b])
			}
		}

		// boletim
		escreva("\nAluno\t1º\t2º\t3º\t4º\tMédia\n")
		para (inteiro a = 0; a < ALUNOS; a++)
		{
			escreva(nomes[a], "\t")
			soma = 0.0
			para (inteiro b = 0; b < BIMESTRES; b++)
			{
				escreva(notas[a][b], "\t")
				soma = soma + notas[a][b]
			}
			escreva(soma / BIMESTRES, "\n")
		}
	}
}
```

Com as notas da tabela da situação-problema, o boletim fica:

```text
Aluno	1º	2º	3º	4º	Média
Bia	8.0	9.0	7.5	9.5	8.5
Caio	5.0	6.5	7.0	8.0	6.625
Davi	7.0	7.0	8.0	6.0	7.0
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `cadeia nomes[ALUNOS]` | Um vetor paralelo às **linhas** da matriz: `nomes[a]` é o dono da linha `a`. |
| `para (inteiro a = 0; a < ALUNOS; a++)` | Laço de fora: uma volta por aluno (linha). |
| `para (inteiro b = 0; b < BIMESTRES; b++)` | Laço de dentro: uma volta por bimestre (coluna). |
| `leia(notas[a][b])` | Preenche a matriz na ordem de leitura de um texto: linha 0 inteira, depois linha 1... |
| `soma = 0.0` | Dentro do laço de fora, antes do de dentro: cada aluno começa sua soma do zero (o mesmo cuidado do exercício 12 do capítulo 11). |
| `escreva(soma / BIMESTRES, "\n")` | Depois do laço de dentro: a média da linha, e a quebra de linha do boletim. |
| Os `"\t"` | Tabulações (capítulo 2) alinham as colunas do boletim. |

---

## 13.4 Totais por linha e por coluna; diagonais

### Por linha e por coluna

O Exemplo 13.2 somou cada **linha** (a média de cada aluno). Para somar cada **coluna** (a média da turma em cada bimestre), basta **inverter os laços**: o de fora percorre as colunas, e o de dentro, as linhas.

**Exemplo 13.3 – Média da turma por bimestre**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro ALUNOS = 3
		const inteiro BIMESTRES = 4
		real notas[ALUNOS][BIMESTRES] = {
			{8.0, 9.0, 7.5, 9.5},
			{5.0, 6.5, 7.0, 8.0},
			{7.0, 7.0, 8.0, 6.0}
		}
		real soma

		para (inteiro b = 0; b < BIMESTRES; b++)
		{
			soma = 0.0
			para (inteiro a = 0; a < ALUNOS; a++)
			{
				soma = soma + notas[a][b]
			}
			escreva("Média da turma no ", b + 1, "º bimestre: ", soma / ALUNOS, "\n")
		}
	}
}
```

```text
Média da turma no 1º bimestre: 6.666666666666667
Média da turma no 2º bimestre: 7.5
Média da turma no 3º bimestre: 7.5
Média da turma no 4º bimestre: 7.833333333333333
```

Repare que o acesso continua sendo `notas[a][b]`, com a linha primeiro. O que mudou foi só **a ordem dos laços**, ou seja, a ordem em que os elementos são visitados.

| Para somar... | Laço de fora | Laço de dentro | Zerar a soma |
| --- | --- | --- | --- |
| Cada **linha** | linhas | colunas | no início de cada linha |
| Cada **coluna** | colunas | linhas | no início de cada coluna |
| A matriz **inteira** | linhas | colunas | uma vez, antes de tudo |

### Diagonais

Numa matriz **quadrada** (mesmo número de linhas e colunas), há duas diagonais:

| Diagonal | Elementos (matriz 3 × 3) | Regra |
| --- | --- | --- |
| **Principal** | `[0][0]`, `[1][1]`, `[2][2]` | linha **==** coluna |
| **Secundária** | `[0][2]`, `[1][1]`, `[2][0]` | linha **+** coluna **==** N − 1 |

Para percorrer uma diagonal, **um** laço basta: na principal, o elemento da volta `i` é `m[i][i]`; na secundária, `m[i][N - 1 - i]`.

**Exemplo 13.4 – O mapa de poltronas do teatro**

O teatro da escola tem 4 fileiras de 6 poltronas. O mapa usa `'L'` para livre e `'X'` para ocupada. O programa mostra o mapa e conta as poltronas livres em cada fileira.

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
		inteiro livres, totalLivres

		totalLivres = 0
		para (inteiro f = 0; f < FILEIRAS; f++)
		{
			escreva("Fileira ", f + 1, ": ")
			livres = 0
			para (inteiro p = 0; p < POLTRONAS; p++)
			{
				escreva(mapa[f][p], " ")
				se (mapa[f][p] == 'L')
				{
					livres++
				}
			}
			escreva(" (", livres, " livres)\n")
			totalLivres = totalLivres + livres
		}
		escreva("Total de poltronas livres: ", totalLivres, "\n")
	}
}
```

```text
Fileira 1: X X L L X X  (2 livres)
Fileira 2: L X X X X L  (2 livres)
Fileira 3: L L L X L L  (5 livres)
Fileira 4: L L L L L L  (6 livres)
Total de poltronas livres: 15
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `caracter mapa[FILEIRAS][POLTRONAS]` | Matriz de caracteres: qualquer tipo serve. |
| `livres = 0` dentro do laço de fora | Contador **por linha**. |
| `totalLivres = totalLivres + livres` | Acumulador **geral**, alimentado ao fim de cada linha. |
| `se (mapa[f][p] == 'L')` | Contador condicional (capítulo 9) dentro de laços aninhados. |

---

## Testes de mesa

### Teste 1 – Soma por linha (Exemplo 13.2)

Matriz `notas` com os valores da situação-problema. Acompanhamos `soma` em cada volta do laço de dentro.

| Passo | a | b | notas[a][b] | soma | Saída ao fim da linha |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 8.0 | 8.0 | |
| 2 | 0 | 1 | 9.0 | 17.0 | |
| 3 | 0 | 2 | 7.5 | 24.5 | |
| 4 | 0 | 3 | 9.5 | 34.0 | média 34.0 / 4 = `8.5` |
| 5 | 1 | 0 | 5.0 | 5.0 | (soma zerada antes) |
| 6 | 1 | 1 | 6.5 | 11.5 | |
| 7 | 1 | 2 | 7.0 | 18.5 | |
| 8 | 1 | 3 | 8.0 | 26.5 | média 26.5 / 4 = `6.625` |
| 9 | 2 | 0 | 7.0 | 7.0 | (soma zerada antes) |
| 10 | 2 | 1 | 7.0 | 14.0 | |
| 11 | 2 | 2 | 8.0 | 22.0 | |
| 12 | 2 | 3 | 6.0 | 28.0 | média 28.0 / 4 = `7.0` |

Doze passos para doze elementos: a matriz foi visitada inteira, linha por linha, cada elemento uma única vez. Nos passos 5 e 9, a soma recomeça do zero; se o `soma = 0.0` estivesse antes do laço de fora, o Caio ficaria com média 60.5 / 4.

### Teste 2 – A diagonal principal

Matriz 3 × 3 `{{2, 7, 6}, {9, 5, 1}, {4, 3, 8}}`, com o laço `para (inteiro i = 0; i < 3; i++) { soma = soma + m[i][i] }`:

| Passo | i | m[i][i] | soma |
| --- | --- | --- | --- |
| 1 | 0 | m[0][0] = 2 | 2 |
| 2 | 1 | m[1][1] = 5 | 7 |
| 3 | 2 | m[2][2] = 8 | 15 |

E a secundária, com `m[i][2 - i]`: m[0][2] = 6, m[1][1] = 5, m[2][0] = 4, soma 15. As duas dão 15: guarde essa matriz para o Problema 2.

---

## Erros comuns

**1. Trocar a ordem dos índices.**
`notas[b][a]` em vez de `notas[a][b]`. Numa matriz quadrada, o programa roda e mostra valores errados; numa retangular, pode dar índice inválido.
**Como corrigir:** sempre `[linha][coluna]`. Dê nomes aos índices que lembrem o significado (`a` de aluno, `b` de bimestre).

**2. Trocar os limites dos laços.**
`para (inteiro a = 0; a < BIMESTRES; a++)` no laço das linhas.
**Como corrigir:** o laço que percorre o primeiro índice vai até o número de **linhas**; o do segundo, até o número de **colunas**.

**3. Zerar a soma no lugar errado.**
Antes de tudo, quando se quer a soma de cada linha; ou dentro do laço de dentro, o que zera a cada elemento.
**Como corrigir:** use a tabela da seção 13.4: soma de linha é zerada no início de cada linha.

**4. Usar um índice só.**
`notas[2]` numa matriz. O Portugol Studio recusa: falta o segundo índice.
**Como corrigir:** `notas[2][coluna]`.

**5. Escrever os índices como na matemática.**
`notas[1, 2]` ou `notas[1 2]`.
**Como corrigir:** cada índice no seu par de colchetes: `notas[1][2]`.

**6. Errar a inicialização.**
Esquecer as chaves internas ou colocar uma linha com quantidade de valores diferente.
**Como corrigir:** `{ {linha 0}, {linha 1}, ... }`, todas as linhas com o número de colunas declarado.

**7. Percorrer a diagonal com dois laços.**
Dois `para` aninhados com `se (i == j)` funcionam, mas visitam N × N elementos para usar só N.
**Como corrigir:** um laço só, com `m[i][i]`.

**8. Esquecer o `"\n"` ao mostrar a matriz.**
Tudo sai numa linha só.
**Como corrigir:** o `"\n"` vai no laço de fora, depois do de dentro (capítulo 11).

---

## Para pensar

O programa abaixo cria uma matriz nova a partir de `m`. O que ele faz? Desenhe a matriz `t` final.

```portugol
programa
{
	funcao inicio()
	{
		inteiro m[2][3] = {{1, 2, 3}, {4, 5, 6}}
		inteiro t[3][2]

		para (inteiro i = 0; i < 2; i++)
		{
			para (inteiro j = 0; j < 3; j++)
			{
				t[j][i] = m[i][j]
			}
		}

		para (inteiro i = 0; i < 3; i++)
		{
			para (inteiro j = 0; j < 2; j++)
			{
				escreva(t[i][j], " ")
			}
			escreva("\n")
		}
	}
}
```

---

## Exercícios sugeridos

### Fixação

**1.** Considere `inteiro m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}`. Diga o valor de:

a) `m[0][0]` b) `m[2][1]` c) `m[1][2]` d) `m[1][1] + m[2][2]` e) `m[3][0]`

**2.** Para a matriz do exercício 1, liste os elementos: a) da linha 1; b) da coluna 2; c) da diagonal principal; d) da diagonal secundária.

**3.** Quantos elementos tem uma matriz declarada como `real temperaturas[7][24]`? O que cada linha e cada coluna poderiam representar?

**4.** Escreva a declaração com inicialização de uma matriz 2 × 3 de caracteres com a primeira linha `'a'`, `'b'`, `'c'` e a segunda `'d'`, `'e'`, `'f'`.

### Aplicação

**5.** Faça um programa que leia uma matriz 3 × 3 de inteiros e mostre a soma de todos os elementos e o maior elemento.

**6.** Faça um programa que leia uma matriz 4 × 4 e mostre a soma da diagonal principal e a da diagonal secundária.

**7.** Uma loja registra as vendas de 3 vendedores (linhas) nos 5 dias úteis (colunas). Faça um programa que leia a matriz e mostre o total de cada vendedor e o total de cada dia.

**8.** Faça um programa que crie a **matriz identidade** 5 × 5 (1 na diagonal principal, 0 no resto) e a mostre.

**9.** Faça um programa que leia uma matriz 3 × 4 e mostre quantos elementos são negativos e em que posições (linha e coluna, começando em 1) eles estão.

### Desafio

**10.** Faça um programa que leia uma matriz 4 × 4 e diga se ela é **simétrica**, isto é, se `m[i][j] == m[j][i]` para todos os `i` e `j`.

**11.** No teatro do Exemplo 13.4, faça um programa que leia uma fileira e uma poltrona (numeradas a partir de 1) e reserve a poltrona: se estiver livre, marque com `'X'` e mostre o mapa atualizado; se estiver ocupada, avise. Valide a fileira e a poltrona.

**12.** O jogo da velha pode ser representado por uma matriz 3 × 3 de caracteres (`'X'`, `'O'` ou `'.'` para vazio). Faça um programa que leia um tabuleiro (9 caracteres, linha por linha) e diga se o `X` venceu (três `X` numa linha, coluna ou diagonal).

**13.** Faça um programa que leia uma matriz 3 × 4 com as notas do boletim e mostre, para cada bimestre, o **nome** do aluno com a maior nota (use o vetor `nomes` paralelo às linhas, como no Exemplo 13.2).

---

## Problemas estilo olimpíada

### Problema 1 – Campo minado

No campo minado, cada casa livre mostra quantas minas existem nas casas vizinhas (as até 8 casas que encostam nela, inclusive na diagonal). A Bia quer gerar esses números automaticamente.

- **Tarefa:** dado o mapa das minas, mostrar o tabuleiro com os números.
- **Entrada:** a primeira linha contém o inteiro L e a segunda, o inteiro C: o número de linhas e de colunas. Depois vêm L × C linhas, cada uma com um inteiro, 1 (mina) ou 0 (livre), na ordem das linhas do tabuleiro (a linha 1 inteira, depois a linha 2...).
- **Saída:** L linhas com C caracteres cada, sem espaços: `*` para mina ou o número de minas vizinhas para casa livre.
- **Restrições:** 1 ≤ L, C ≤ 20.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`3`<br>`1`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0`<br>`1`<br>`0` | `*10`<br>`221`<br>`1*1` |
| 2 | `1`<br>`4`<br>`0`<br>`1`<br>`1`<br>`0` | `1**1` |

> **Dica:** para cada casa (i, j), olhe as linhas de i − 1 a i + 1 e as colunas de j − 1 a j + 1, pulando as que caem fora do tabuleiro.

### Problema 2 – Quadrado mágico

Um **quadrado mágico** é uma matriz N × N em que todas as linhas, todas as colunas e as duas diagonais têm a **mesma soma**. O quadrado do Teste 2 é um exemplo famoso: tudo soma 15.

- **Tarefa:** dizer se uma matriz é um quadrado mágico.
- **Entrada:** a primeira linha contém o inteiro N. Depois vêm N × N linhas, cada uma com um inteiro, na ordem das linhas da matriz.
- **Saída:** uma linha com `S` se a matriz for um quadrado mágico, ou `N` caso contrário.
- **Restrições:** 1 ≤ N ≤ 10; cada número está entre −1000 e 1000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`2`<br>`7`<br>`6`<br>`9`<br>`5`<br>`1`<br>`4`<br>`3`<br>`8` | `S` |
| 2 | `2`<br>`1`<br>`2`<br>`2`<br>`1` | `N` |

> **Dica:** no exemplo 2, as linhas somam 3 e 3, as colunas 3 e 3, mas as diagonais somam 2 e 4.

---

## Resumo do capítulo

- Uma **matriz** organiza dados do mesmo tipo em **linhas e colunas**: `tipo nome[LINHAS][COLUNAS]`.
- O acesso é `m[linha][coluna]`, sempre nessa ordem, com índices começando em 0.
- A inicialização é uma lista de linhas: `{ {...}, {...} }`.
- Dois `para` aninhados percorrem a matriz: o de fora, as linhas; o de dentro, as colunas.
- Para totais por coluna, inverta os laços (colunas por fora), mantendo o acesso `m[linha][coluna]`.
- Diagonal principal: `m[i][i]`. Diagonal secundária: `m[i][N - 1 - i]`. Um laço só basta.
- Um vetor paralelo às linhas (ou às colunas) dá nome aos dados da matriz.
