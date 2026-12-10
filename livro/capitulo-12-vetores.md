# Capítulo 12 – Vetores

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Declarar vetores, inicializá-los e acessar suas posições pelo índice, começando em 0.
2. Preencher e percorrer um vetor com `para`.
3. Resolver problemas que exigem guardar todos os dados antes de processá-los, como listar valores acima da média.
4. Usar vetores paralelos para guardar informações relacionadas (nome e nota).
5. Usar um vetor de contagem para calcular frequências.

---

## Situação-problema: quem ficou acima da média?

No capítulo 11, o exercício 8 pedia para mostrar quantos alunos tiraram nota acima da média da turma. A solução obrigava o usuário a digitar as notas **duas vezes**: uma para calcular a média, outra para comparar. A professora Helena reclamou:

> — Digitar 35 notas duas vezes? E se eu errar uma na segunda rodada? Eu quero digitar uma vez só e ver a **lista** dos alunos acima da média, com o nome de cada um.

O problema é de **memória**. Com uma variável `nota`, cada leitura apaga a anterior: quando o laço termina e a média fica pronta, só sobrou a última nota. O Caio teve uma ideia:

```text
real nota1, nota2, nota3, nota4, ..., nota35
```

> — E aí, para comparar cada uma com a média, são 35 `se` — calculou a Bia. — E não dá para usar o `para`, porque o `i` não entra no nome da variável: `notai` não é `nota1`.

O que falta é uma variável que guarde **muitos valores** e cujos valores possam ser acessados por um **número**. É o vetor.

---

## 12.1 O problema das 35 variáveis

Imagine um armário de escaninhos na sala dos professores: uma única peça, com várias portinhas numeradas. Para guardar a prova do aluno 7, você abre o escaninho 7. Para olhar todas, você percorre do primeiro ao último.

Um **vetor** é isso: um conjunto de variáveis do **mesmo tipo**, com **um nome só**, em que cada elemento é identificado por um número chamado **índice**.

| Variáveis soltas | Vetor |
| --- | --- |
| `nota1`, `nota2`, `nota3`, ... | `notas[0]`, `notas[1]`, `notas[2]`, ... |
| O número faz parte do **nome** | O número é um **valor**, e pode ser uma variável: `notas[i]` |
| 35 declarações | 1 declaração |

A última linha da tabela é a mais importante: como o índice pode ser uma variável, **um `para` percorre o vetor inteiro**.

---

## 12.2 Declaração, índice começando em 0, tamanho fixo

```text
tipo nome[tamanho]
```

**Exemplo 12.1 – Declarando e usando um vetor**

```portugol
programa
{
	funcao inicio()
	{
		real notas[4]

		notas[0] = 8.5
		notas[1] = 6.0
		notas[2] = 9.5
		notas[3] = 7.0

		escreva("Primeira nota: ", notas[0], "\n")
		escreva("Última nota: ", notas[3], "\n")
		escreva("Soma das duas primeiras: ", notas[0] + notas[1], "\n")
	}
}
```

```text
Primeira nota: 8.5
Última nota: 7.0
Soma das duas primeiras: 14.5
```

Visualmente, o vetor `notas` fica assim na memória:

| Índice | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| `notas[índice]` | 8.5 | 6.0 | 9.5 | 7.0 |

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `real notas[4]` | Cria um vetor de 4 reais. O número entre colchetes é o **tamanho**. |
| `notas[0] = 8.5` | Guarda 8.5 na posição de índice **0**, a primeira. |
| `notas[3] = 7.0` | Guarda 7.0 na posição de índice 3, a **última**. Num vetor de tamanho 4, os índices vão de 0 a 3. |
| `notas[0] + notas[1]` | Cada posição se comporta como uma variável comum: entra em contas, em `escreva`, em `leia`, em condições. |

Três regras fundamentais:

1. **O índice começa em 0.** Num vetor de tamanho N, os índices vão de 0 a N − 1. A primeira posição é `[0]`; a última é `[N - 1]`.
2. **O tamanho é fixo** e precisa ser um número ou uma **constante** (`const inteiro`). `inteiro v[n]` com `n` variável não é aceito.
3. **Acessar um índice fora do vetor é erro de execução.** Com `real notas[4]`, `notas[4]` não existe, e o programa para com "Você tentou acessar um índice de vetor ou matriz inválido".

> **Atenção:** o índice 4 num vetor de tamanho 4 é o erro mais comum com vetores. Ele vem do hábito de contar de 1 a N. Repita até virar reflexo: **tamanho 4, índices 0, 1, 2, 3**.

### Inicializando na declaração

Também é possível criar o vetor já com valores, entre chaves:

```portugol
programa
{
	funcao inicio()
	{
		cadeia dias[5] = {"segunda", "terça", "quarta", "quinta", "sexta"}
		inteiro pontos[] = {3, 1, 0, 3}

		escreva(dias[2], "\n")
		escreva(pontos[0] + pontos[3], "\n")
	}
}
```

A saída é `quarta` e `6`. Com o tamanho escrito (`dias[5]`), a lista precisa ter exatamente 5 valores. Com os colchetes vazios (`pontos[]`), o tamanho é a quantidade de valores da lista.

> **Curiosidade:** no Portugol Studio, um vetor numérico declarado sem valores começa com zeros em todas as posições. Mesmo assim, não conte com isso: inicialize sempre, como você faz com contadores e acumuladores. Outras linguagens deixam "lixo" nas posições não inicializadas.

---

## 12.3 Preenchendo e percorrendo um vetor com para

Um `para` com `i` indo de 0 a N − 1 visita cada posição do vetor exatamente uma vez, por isso os dois aparecem quase sempre juntos.

**Exemplo 12.2 – Lendo e mostrando as notas**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro TAMANHO = 4
		real notas[TAMANHO]

		// preenchendo
		para (inteiro i = 0; i < TAMANHO; i++)
		{
			escreva("Nota do aluno ", i + 1, ": ")
			leia(notas[i])
		}

		// percorrendo
		escreva("Notas digitadas: ")
		para (inteiro i = 0; i < TAMANHO; i++)
		{
			escreva(notas[i], " ")
		}
		escreva("\n")
	}
}
```

Com `8.5`, `6.0`, `9.5` e `7.0`:

```text
Nota do aluno 1: 8.5
Nota do aluno 2: 6.0
Nota do aluno 3: 9.5
Nota do aluno 4: 7.0
Notas digitadas: 8.5 6.0 9.5 7.0
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const inteiro TAMANHO = 4` | O tamanho como constante: serve para declarar o vetor **e** para os laços. Para a turma real, troque 4 por 35 numa linha só. |
| `para (inteiro i = 0; i < TAMANHO; i++)` | O padrão de percorrer: começa em **0** e vai **enquanto `i < TAMANHO`**. Nunca `<=`. |
| `escreva("Nota do aluno ", i + 1, ": ")` | Para o usuário, os alunos são numerados de 1 a 4; para o vetor, de 0 a 3. O `i + 1` faz a tradução. |
| `leia(notas[i])` | O `leia` guarda o valor direto na posição `i`. |
| `escreva(notas[i], " ")` | Um vetor não pode ser mostrado inteiro com `escreva(notas)`: é preciso mostrar posição por posição. |

---

## 12.4 Busca, soma, média e valores acima da média

Com as notas guardadas, a situação-problema finalmente tem solução.

**Exemplo 12.3 – Notas acima da média**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro TAMANHO = 5
		real notas[TAMANHO]
		real soma, media
		inteiro acima

		// 1. leitura
		para (inteiro i = 0; i < TAMANHO; i++)
		{
			escreva("Nota do aluno ", i + 1, ": ")
			leia(notas[i])
		}

		// 2. soma e média
		soma = 0.0
		para (inteiro i = 0; i < TAMANHO; i++)
		{
			soma = soma + notas[i]
		}
		media = soma / TAMANHO
		escreva("Média da turma: ", media, "\n")

		// 3. comparação com a média
		acima = 0
		para (inteiro i = 0; i < TAMANHO; i++)
		{
			se (notas[i] > media)
			{
				escreva("Aluno ", i + 1, " ficou acima da média (", notas[i], ")\n")
				acima++
			}
		}
		escreva("Total acima da média: ", acima, "\n")
	}
}
```

Com `8.0`, `5.0`, `9.0`, `6.0` e `7.0`:

```text
Nota do aluno 1: 8.0
Nota do aluno 2: 5.0
Nota do aluno 3: 9.0
Nota do aluno 4: 6.0
Nota do aluno 5: 7.0
Média da turma: 7.0
Aluno 1 ficou acima da média (8.0)
Aluno 3 ficou acima da média (9.0)
Total acima da média: 2
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| Laço 1 | Lê as 5 notas **uma vez só** e guarda cada uma em sua posição. |
| Laço 2 | Percorre o vetor somando: o acumulador do capítulo 9, agora lendo do vetor em vez do teclado. |
| `media = soma / TAMANHO` | A média só fica pronta **depois** do laço 2. |
| Laço 3 | Percorre o vetor **de novo**, agora que a média é conhecida. As notas continuam lá: o vetor "lembrou" todas. |
| `i + 1` na saída | Traduz o índice para o número do aluno. |

Os três laços são independentes e seguem o mesmo esqueleto. Esse é o padrão de quase todo programa com vetores: **ler tudo, depois processar**.

### Busca

Para saber se um valor está no vetor (e onde), percorremos até encontrar.

**Exemplo 12.4 – Algum aluno tirou 10?**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro TAMANHO = 6
		real notas[TAMANHO] = {7.5, 10.0, 6.0, 9.0, 10.0, 4.5}
		real procurada
		inteiro posicao

		procurada = 10.0
		posicao = -1

		para (inteiro i = 0; i < TAMANHO; i++)
		{
			se (notas[i] == procurada e posicao == -1)
			{
				posicao = i
			}
		}

		se (posicao != -1)
		{
			escreva("Primeiro ", procurada, " encontrado: aluno ", posicao + 1, "\n")
		}
		senao
		{
			escreva("Nenhum aluno tirou ", procurada, "\n")
		}
	}
}
```

Saída: `Primeiro 10.0 encontrado: aluno 2`.

O truque é o valor **`-1`**, um índice impossível: se `posicao` continuar −1 depois do laço, o valor não foi encontrado. A condição `posicao == -1` dentro do `se` garante que só a **primeira** ocorrência é guardada (o 10.0 do aluno 5 não substitui o do aluno 2).

---

## 12.5 Vetores paralelos

Um vetor só guarda valores de **um tipo**. Para guardar o nome **e** a nota de cada aluno, usamos dois vetores do mesmo tamanho, em que a **mesma posição** se refere ao **mesmo aluno**: `nomes[2]` e `notas[2]` são do terceiro aluno. São os **vetores paralelos**.

| Índice | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| `nomes` | Bia | Caio | Davi | Eva |
| `gols` | 7 | 3 | 9 | 5 |

**Exemplo 12.5 – O artilheiro do time**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro JOGADORES = 4
		cadeia nomes[JOGADORES]
		inteiro gols[JOGADORES]
		inteiro artilheiro

		para (inteiro i = 0; i < JOGADORES; i++)
		{
			escreva("Nome do jogador ", i + 1, ": ")
			leia(nomes[i])
			escreva("Gols de ", nomes[i], ": ")
			leia(gols[i])
		}

		artilheiro = 0
		para (inteiro i = 1; i < JOGADORES; i++)
		{
			se (gols[i] > gols[artilheiro])
			{
				artilheiro = i
			}
		}

		escreva("Artilheiro: ", nomes[artilheiro], " com ", gols[artilheiro], " gols\n")
	}
}
```

Com `Bia`, `7`, `Caio`, `3`, `Davi`, `9`, `Eva`, `5`, a saída final é `Artilheiro: Davi com 9 gols`.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `cadeia nomes[JOGADORES]` e `inteiro gols[JOGADORES]` | Dois vetores, tipos diferentes, mesmo tamanho. |
| `leia(nomes[i])` e `leia(gols[i])` | Na mesma volta, o mesmo `i`: nome e gols ficam "alinhados". |
| `artilheiro = 0` | Em vez de guardar o **maior número de gols**, guardamos a **posição** do maior. Começa supondo que é o primeiro. |
| `para (inteiro i = 1; ...)` | Começa do 1, porque a posição 0 já é a candidata. |
| `gols[i] > gols[artilheiro]` | Compara com os gols de quem é o artilheiro até agora. |
| `nomes[artilheiro]` | Com a posição em mãos, pegamos o nome no vetor paralelo. |

> **Dica:** guardar a **posição** do maior (e não só o valor) é o que permite responder "**quem**". Com a posição, você acessa qualquer vetor paralelo.

---

## 12.6 Vetor de contagem (frequência)

Às vezes o índice do vetor **é o próprio dado**. Para contar quantos alunos tiraram cada nota inteira de 0 a 10, use um vetor de 11 contadores: `contagem[7]` guarda quantos tiraram 7.

**Exemplo 12.6 – Distribuição das notas da prova**

```portugol
programa
{
	funcao inicio()
	{
		inteiro contagem[11]
		inteiro nota

		para (inteiro i = 0; i <= 10; i++)
		{
			contagem[i] = 0
		}

		escreva("Notas inteiras de 0 a 10 (-1 para encerrar):\n")
		leia(nota)
		enquanto (nota != -1)
		{
			se (nota >= 0 e nota <= 10)
			{
				contagem[nota]++
			}
			leia(nota)
		}

		para (inteiro i = 10; i >= 0; i--)
		{
			se (contagem[i] > 0)
			{
				escreva("Nota ", i, ": ", contagem[i], " aluno(s)\n")
			}
		}
	}
}
```

Com `7`, `10`, `7`, `5`, `7`, `10`, `-1`:

```text
Notas inteiras de 0 a 10 (-1 para encerrar):
7
10
7
5
7
10
-1
Nota 10: 2 aluno(s)
Nota 7: 3 aluno(s)
Nota 5: 1 aluno(s)
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `inteiro contagem[11]` | 11 posições: índices de 0 a 10, uma para cada nota possível. |
| Primeiro `para` | Zera todos os contadores. |
| `contagem[nota]++` | A nota lida **é** o índice: se a nota é 7, soma 1 em `contagem[7]`. Não há nenhum `se` para descobrir qual contador usar. |
| `se (nota >= 0 e nota <= 10)` | Protege o vetor: uma nota 15 tentaria acessar `contagem[15]`, que não existe. |
| Último `para`, de 10 a 0 | Mostra só as notas que apareceram, da maior para a menor. |

Compare com o capítulo 8: sem vetor, seriam 11 variáveis contadoras e um `escolha` com 11 casos.

---

## Testes de mesa

Com vetores, o teste de mesa ganha uma coluna para cada posição (ou uma coluna com o vetor inteiro).

### Teste 1 – Vetor sendo preenchido posição por posição (Exemplo 12.2)

Entradas: `8.5`, `6.0`, `9.5`, `7.0`.

| Passo | i | i < 4? | Comando | notas[0] | notas[1] | notas[2] | notas[3] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | – | | `real notas[4]` | 0.0 | 0.0 | 0.0 | 0.0 |
| 2 | 0 | V | `leia(notas[0])` | **8.5** | 0.0 | 0.0 | 0.0 |
| 3 | 1 | V | `leia(notas[1])` | 8.5 | **6.0** | 0.0 | 0.0 |
| 4 | 2 | V | `leia(notas[2])` | 8.5 | 6.0 | **9.5** | 0.0 |
| 5 | 3 | V | `leia(notas[3])` | 8.5 | 6.0 | 9.5 | **7.0** |
| 6 | 4 | F: sai | | 8.5 | 6.0 | 9.5 | 7.0 |

A cada volta, **uma** casa muda: aquela cujo índice é o valor atual de `i`. No passo 6, o `i` chega a 4, mas o laço termina antes de tentar usar `notas[4]`.

### Teste 2 – Busca de um valor (Exemplo 12.4)

Vetor: `{7.5, 10.0, 6.0, 9.0, 10.0, 4.5}`; procurada = 10.0.

| Passo | i | notas[i] | notas[i] == 10.0? | posicao == -1? | Ação | posicao |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | – | | | | início | -1 |
| 2 | 0 | 7.5 | F | (não testa) | – | -1 |
| 3 | 1 | 10.0 | V | V | `posicao = 1` | **1** |
| 4 | 2 | 6.0 | F | (não testa) | – | 1 |
| 5 | 3 | 9.0 | F | (não testa) | – | 1 |
| 6 | 4 | 10.0 | V | **F** | – | 1 |
| 7 | 5 | 4.5 | F | (não testa) | – | 1 |

Saída: `Primeiro 10.0 encontrado: aluno 2` (posição 1 + 1). No passo 6, o segundo 10.0 é encontrado, mas `posicao == -1` já é falso, e o primeiro achado é preservado. O "(não testa)" é o curto-circuito do `e` (capítulo 7).

---

## Erros comuns

**1. Acessar o índice igual ao tamanho.**
`notas[4]` num vetor de tamanho 4, ou `para (inteiro i = 0; i <= TAMANHO; i++)`. Erro de execução: "índice de vetor ou matriz inválido".
**Como corrigir:** os índices vão de 0 a TAMANHO − 1; no `para`, use `i < TAMANHO`.

**2. Começar o laço em 1.**
`para (inteiro i = 1; i <= TAMANHO; i++)` pula a posição 0 e tenta acessar a posição TAMANHO, que não existe.
**Como corrigir:** comece em 0. Para mostrar "aluno 1" ao usuário, use `i + 1` só no `escreva`.

**3. Declarar o tamanho com uma variável.**
`inteiro n = 35` e `real notas[n]`. O Portugol Studio recusa: o tamanho deve ser um valor ou uma constante.
**Como corrigir:** `const inteiro N = 35` e `real notas[N]`.

**4. Tentar mostrar ou copiar o vetor inteiro.**
`escreva(notas)` ou `copia = notas`. Erro: "O vetor está sendo utilizado como uma variável".
**Como corrigir:** mostre ou copie posição por posição, com um `para`.

**5. Lista de inicialização com quantidade errada.**
`inteiro v[3] = {1, 2}`. O Portugol Studio exige exatamente 3 valores.
**Como corrigir:** complete a lista ou use `v[]` e deixe o tamanho ser contado.

**6. Desalinhar vetores paralelos.**
Ler os nomes num laço e as notas em outro, numa ordem diferente, ou ordenar um vetor sem mexer no outro.
**Como corrigir:** a mesma posição sempre se refere à mesma pessoa. Leia e altere os vetores paralelos juntos, com o mesmo índice.

**7. Usar um valor não validado como índice.**
`contagem[nota]++` com uma nota 15.
**Como corrigir:** antes de usar um dado como índice, confira se ele está entre 0 e TAMANHO − 1.

**8. Esquecer de zerar o vetor de contagem.**
Os contadores precisam começar em 0, como qualquer contador.
**Como corrigir:** um `para` zerando todas as posições antes de contar.

**9. Confundir o índice com o valor guardado.**
`notas[i]` é o **valor** (8.5); `i` é a **posição** (0). Em "qual aluno tirou a maior nota?", a resposta é a posição; em "qual foi a maior nota?", é o valor.
**Como corrigir:** dê nomes claros: `posicaoMaior` para índice, `maiorNota` para valor.

---

## Para pensar

O que o programa abaixo faz com o vetor? Mostre o vetor depois de cada volta e explique por que o laço vai só até a metade.

```portugol
programa
{
	funcao inicio()
	{
		const inteiro N = 5
		inteiro v[N] = {1, 2, 3, 4, 5}
		inteiro aux

		para (inteiro i = 0; i < N / 2; i++)
		{
			aux = v[i]
			v[i] = v[N - 1 - i]
			v[N - 1 - i] = aux
		}

		para (inteiro i = 0; i < N; i++)
		{
			escreva(v[i], " ")
		}
		escreva("\n")
	}
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Considere `inteiro v[6] = {4, 8, 15, 16, 23, 42}`. Diga o valor de:

a) `v[0]` b) `v[5]` c) `v[2] + v[3]` d) `v[v[0]]` e) `v[6]`

**2.** Escreva a declaração de:

a) um vetor para as 35 médias da turma b) um vetor com os nomes dos 12 meses, já preenchido até "março" (complete a lista) c) um vetor de 7 posições para a temperatura de cada dia da semana

**3.** Faça o teste de mesa e mostre o vetor no final:

```portugol
programa
{
	funcao inicio()
	{
		inteiro v[5]
		v[0] = 1
		para (inteiro i = 1; i < 5; i++)
		{
			v[i] = v[i - 1] * 2
		}
		para (inteiro i = 0; i < 5; i++)
		{
			escreva(v[i], " ")
		}
	}
}
```

**4.** Explique por que `para (inteiro i = 0; i <= 10; i++)` está certo para o vetor `contagem[11]` do Exemplo 12.6, mas `para (inteiro i = 0; i <= 10; i++)` estaria errado para um vetor `notas[10]`.

### Aplicação

**5.** Faça um programa que leia 8 números inteiros, guarde-os num vetor e mostre: a) a soma; b) quantos são pares; c) os números de índice par (posições 0, 2, 4, 6).

**6.** Faça um programa que leia as 7 temperaturas da semana num vetor e mostre os dias (1 a 7) em que a temperatura ficou **abaixo** da média da semana.

**7.** Faça um programa que leia 6 nomes num vetor e, depois, leia um nome para procurar. Mostre `Encontrado na posição X` ou `Não encontrado`.

**8.** Faça um programa que leia o nome e a média de 5 alunos (vetores paralelos) e mostre o nome e a situação de cada um: `Aprovado` (≥ 7) ou `Recuperação`.

**9.** Faça um programa que leia 10 números e mostre-os na **ordem inversa** à digitada.

### Desafio

**10.** Faça um programa que leia 10 números e conte quantos números **diferentes** foram digitados. Para `3 5 3 3 8 5 1 8 8 3`, a resposta é 4.

**11.** Um dado foi lançado 20 vezes. Faça um programa que leia os 20 resultados (de 1 a 6) e mostre um gráfico de barras com `*`, uma linha por face:

```text
1: ***
2: *****
...
```

**12.** Faça um programa que leia dois vetores de 5 inteiros, `a` e `b`, e crie um terceiro, `c`, em que `c[i] = a[i] + b[i]`. Mostre os três.

**13.** Faça um programa que leia 8 notas e as mostre **em ordem crescente**. Use a seguinte ideia (chamada **ordenação por seleção**): para cada posição `i`, de 0 a 6, procure a menor nota entre as posições `i` e 7 e troque-a com a nota da posição `i`. Compare com o exercício 12 do capítulo 7, que ordenava só três números com seis `senao se`.

---

## Problemas estilo olimpíada

### Problema 1 – Eleição do grêmio

A eleição do grêmio estudantil teve C candidatos, numerados de 1 a C. Cada eleitor digitou o número do seu candidato na urna eletrônica improvisada. Votos com números fora de 1 a C são **nulos**.

- **Tarefa:** dizer quem venceu a eleição e com quantos votos.
- **Entrada:** a primeira linha contém o inteiro C, o número de candidatos. A segunda contém o inteiro V, o número de votos. Cada uma das V linhas seguintes contém um inteiro, um voto.
- **Saída:** uma linha com dois inteiros separados por um espaço: o número do vencedor e a quantidade de votos que ele recebeu. Em caso de empate, vence o candidato de **menor** número.
- **Restrições:** 1 ≤ C ≤ 10; 1 ≤ V ≤ 1000; cada voto é um inteiro entre −100 e 100. Pelo menos um voto é válido.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`7`<br>`2`<br>`1`<br>`2`<br>`3`<br>`2`<br>`9`<br>`1` | `2 3` |
| 2 | `2`<br>`4`<br>`2`<br>`1`<br>`1`<br>`2` | `1 2` |

### Problema 2 – Lista invertida

Na hora da chamada, a professora Helena resolveu chamar os alunos de trás para frente, para variar.

- **Tarefa:** mostrar uma sequência de números na ordem inversa.
- **Entrada:** a primeira linha contém o inteiro N. Cada uma das N linhas seguintes contém um inteiro.
- **Saída:** uma linha com os N inteiros em ordem inversa, separados por um espaço.
- **Restrições:** 1 ≤ N ≤ 100; cada número está entre −1000 e 1000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `4`<br>`10`<br>`20`<br>`30`<br>`40` | `40 30 20 10` |
| 2 | `1`<br>`7` | `7` |

### Problema 3 – Quem esperou mais na fila

A cantina anotou, para cada aluno atendido no recreio, o nome e quantos minutos ele esperou na fila. A direção quer saber quem esperou **mais que a média**, para entender o que deu errado.

- **Tarefa:** listar os alunos que esperaram mais que a média.
- **Entrada:** a primeira linha contém o inteiro N. Depois, para cada aluno, há duas linhas: o nome (uma palavra, sem espaços) e o tempo de espera em minutos (inteiro).
- **Saída:** os nomes dos alunos que esperaram **estritamente mais** que a média, um por linha, na ordem da entrada. Se ninguém esperou mais que a média, a saída é uma linha com `ninguem`.
- **Restrições:** 1 ≤ N ≤ 100; 0 ≤ tempo ≤ 60.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `4`<br>`Ana`<br>`10`<br>`Bia`<br>`2`<br>`Caio`<br>`15`<br>`Davi`<br>`5` | `Ana`<br>`Caio` |
| 2 | `3`<br>`Eva`<br>`5`<br>`Gil`<br>`5`<br>`Ivo`<br>`5` | `ninguem` |

---

## Resumo do capítulo

- Um **vetor** guarda vários valores do mesmo tipo sob um nome, acessados por um **índice**: `notas[i]`.
- Declaração: `tipo nome[TAMANHO]`, com TAMANHO número ou constante. Inicialização opcional: `{v1, v2, ...}`.
- Os índices vão de **0 a TAMANHO − 1**. Acessar fora disso é erro de execução.
- O padrão para percorrer é `para (inteiro i = 0; i < TAMANHO; i++)`.
- Vetores resolvem problemas em que é preciso **guardar tudo antes de processar**: ler, depois calcular, depois comparar.
- Busca: percorra comparando; use −1 como "não encontrado".
- **Vetores paralelos**: a mesma posição em vários vetores se refere ao mesmo item. Guarde a **posição** do maior para saber **quem**.
- **Vetor de contagem**: o dado é o índice (`contagem[nota]++`). Valide o dado antes de usá-lo como índice.

---

## Gabarito comentado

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
