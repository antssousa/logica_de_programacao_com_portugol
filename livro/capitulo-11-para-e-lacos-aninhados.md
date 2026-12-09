# Capítulo 11 – A estrutura para e laços aninhados

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Escrever** laços com `para`, identificando a inicialização, a condição e a atualização.
2. **Contar** de forma crescente, decrescente e com passos diferentes de 1.
3. **Encontrar** o maior e o menor valor de uma série de dados.
4. **Construir** laços aninhados e prever, com um teste de mesa, quantas vezes o laço de dentro executa.
5. **Escolher** entre `enquanto`, `faca-enquanto` e `para` de acordo com o problema.

---

## Situação-problema: a maior e a menor média da turma

A coordenação pediu à professora Helena um relatório da Turma 1A: além da média geral, quer saber qual foi a **maior** e qual foi a **menor** média da turma. Desta vez, há uma diferença em relação ao capítulo 9:

> — Agora eu sei exatamente quantos alunos são: **35**. Não preciso de sentinela.

O Caio fez com `enquanto`, como aprendeu:

```text
i = 1
enquanto (i <= 35)
{
	leia(media)
	...
	i++
}
```

> — Funciona — disse a Bia. — Mas as três partes do laço estão espalhadas: o `i = 1` lá em cima, a condição no meio e o `i++` lá embaixo, depois de tudo. Se alguém esquecer o `i++`...

> — ...laço infinito — completou o Caio, que já tinha passado por isso.

Quando se sabe **de antemão** quantas voltas o laço vai dar, existe uma estrutura que junta as três partes numa linha só.

---

## 11.1 para: inicialização, condição, atualização

```text
para (inicialização; condição; atualização)
{
	comandos que se repetem
}
```

**Exemplo 11.1 – Contando de 1 a 5**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro i = 1; i <= 5; i++)
		{
			escreva(i, " ")
		}
		escreva("\n")
	}
}
```

```text
1 2 3 4 5
```

As três partes, separadas por **ponto e vírgula**:

| Parte | No exemplo | Quando executa |
| --- | --- | --- |
| **Inicialização** | `inteiro i = 1` | **Uma vez**, antes de tudo. |
| **Condição** | `i <= 5` | **Antes de cada volta**. Se for falsa, o laço termina. |
| **Atualização** | `i++` | **Depois de cada volta**, antes de testar a condição de novo. |

```mermaid
flowchart TD
    A[inicialização: i = 1] --> B{condição: i <= 5?}
    B -- verdadeiro --> C[bloco do para]
    C --> D[atualização: i++]
    D --> B
    B -- falso --> E[Comandos depois]
```

O `para` é um `enquanto` com as três partes organizadas num só lugar. Este `para` e este `enquanto` fazem exatamente a mesma coisa:

| Com `para` | Com `enquanto` |
| --- | --- |
| `para (inteiro i = 1; i <= 5; i++)` | `inteiro i = 1` |
| `{` | `enquanto (i <= 5)` |
| `escreva(i, " ")` | `{ escreva(i, " ")` |
| `}` | `i++ }` |

A variável do `para` (aqui, `i`) se chama **variável de controle**. Por tradição, usa-se `i` (de "índice"), e `j`, `k` para laços dentro de laços.

> **Atenção:** uma variável declarada **dentro** do `para` (`inteiro i = 1`) só existe dentro dele. Depois do `}`, usar `i` dá o erro "A variável i não foi declarada neste escopo". Se você precisar do valor de `i` depois do laço, declare-a antes: `inteiro i` e depois `para (i = 1; i <= 5; i++)`.

---

## 11.2 Contagem crescente e decrescente

Mudando as três partes, o `para` conta de qualquer jeito:

| Objetivo | `para` | Valores de `i` |
| --- | --- | --- |
| De 1 a 10 | `para (inteiro i = 1; i <= 10; i++)` | 1, 2, ..., 10 |
| De 0 a 9 (10 voltas) | `para (inteiro i = 0; i < 10; i++)` | 0, 1, ..., 9 |
| De 10 a 1 | `para (inteiro i = 10; i >= 1; i--)` | 10, 9, ..., 1 |
| Pares de 0 a 20 | `para (inteiro i = 0; i <= 20; i += 2)` | 0, 2, 4, ..., 20 |
| De 5 em 5 até 50 | `para (inteiro i = 5; i <= 50; i += 5)` | 5, 10, ..., 50 |

> **Dica:** para contar o número de voltas de um `para` com passo 1, use: **último valor − primeiro valor + 1**. De 1 a 10: 10 − 1 + 1 = 10 voltas. De 0 a 9: 9 − 0 + 1 = 10 voltas. As duas formas, `i = 1; i <= 10` e `i = 0; i < 10`, dão 10 voltas; a segunda vai ser a mais usada com vetores, no capítulo 12.

**Exemplo 11.2 – Tabuada**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero

		escreva("Tabuada do: ")
		leia(numero)

		para (inteiro i = 1; i <= 10; i++)
		{
			escreva(numero, " x ", i, " = ", numero * i, "\n")
		}
	}
}
```

Com `7`, a saída vai de `7 x 1 = 7` até `7 x 10 = 70`.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `leia(numero)` | Lê de qual número é a tabuada. |
| `para (inteiro i = 1; i <= 10; i++)` | `i` vai de 1 a 10: é o multiplicador. |
| `escreva(numero, " x ", i, " = ", numero * i, "\n")` | Usa a variável de controle **dentro** do bloco, tanto para mostrar quanto para calcular. |

Compare com o exercício 5 do capítulo 9: a mesma tabuada com `enquanto` precisava de três linhas a mais e de uma variável declarada fora.

**Exemplo 11.3 – Contagem regressiva com passo**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro segundos = 30; segundos >= 0; segundos -= 10)
		{
			escreva("Faltam ", segundos, " segundos\n")
		}
		escreva("Fim da prova!\n")
	}
}
```

```text
Faltam 30 segundos
Faltam 20 segundos
Faltam 10 segundos
Faltam 0 segundos
Fim da prova!
```

---

## 11.3 Maior e menor valor de uma série

Para encontrar o maior valor, a ideia é a mesma do exercício 10 do capítulo 6 e do exercício 10 do capítulo 9: guardar o "maior até agora" e compará-lo com cada valor novo.

O cuidado é com o **valor inicial**. A técnica mais segura é usar o **primeiro valor lido** como maior e menor ao mesmo tempo.

**Exemplo 11.4 – Maior e menor média da turma**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro ALUNOS = 4
		real media, maior, menor, soma

		soma = 0.0
		maior = 0.0
		menor = 0.0

		para (inteiro i = 1; i <= ALUNOS; i++)
		{
			escreva("Média do aluno ", i, ": ")
			leia(media)

			soma = soma + media

			se (i == 1)
			{
				maior = media
				menor = media
			}
			senao
			{
				se (media > maior)
				{
					maior = media
				}
				se (media < menor)
				{
					menor = media
				}
			}
		}

		escreva("Média geral: ", soma / ALUNOS, "\n")
		escreva("Maior média: ", maior, "\n")
		escreva("Menor média: ", menor, "\n")
	}
}
```

Com `6.5`, `9.0`, `4.5` e `8.0`:

```text
Média do aluno 1: 6.5
Média do aluno 2: 9.0
Média do aluno 3: 4.5
Média do aluno 4: 8.0
Média geral: 7.0
Maior média: 9.0
Menor média: 4.5
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const inteiro ALUNOS = 4` | Para testar, 4 alunos. Na turma real, basta trocar para 35: o resto do programa não muda. |
| `maior = 0.0` e `menor = 0.0` | Valores provisórios, só para o Portugol Studio não reclamar de variável sem valor. Serão substituídos na primeira volta. |
| `se (i == 1)` | Na **primeira** volta, a primeira média é, ao mesmo tempo, a maior e a menor vista até agora. |
| `se (media > maior)` | Nas demais voltas, se a média nova for maior que a maior até agora, ela assume o posto. |
| `se (media < menor)` | O mesmo para a menor. São dois `se` independentes, sem `senao`: uma média pode ser comparada com os dois. |

> **Atenção:** por que não começar com `menor = 0.0` e simplesmente comparar? Porque nenhuma média seria menor que 0, e o programa diria que a menor média é 0, mesmo que ninguém tenha tirado 0. Começar com o primeiro valor real evita esse erro. (Começar com `menor = 10.0`, a nota máxima possível, também funciona para notas, mas não para dados sem limite conhecido.)

---

## 11.4 Laços aninhados

Um laço pode ficar **dentro** de outro. Para cada volta do laço de fora, o laço de dentro faz **todas** as suas voltas. É como o relógio: para cada hora, o ponteiro dos minutos dá uma volta completa.

**Exemplo 11.5 – Tabuada completa (de 1 a 3, para caber na página)**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro i = 1; i <= 3; i++)
		{
			escreva("Tabuada do ", i, ": ")
			para (inteiro j = 1; j <= 5; j++)
			{
				escreva(i * j, " ")
			}
			escreva("\n")
		}
	}
}
```

```text
Tabuada do 1: 1 2 3 4 5
Tabuada do 2: 2 4 6 8 10
Tabuada do 3: 3 6 9 12 15
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `para (inteiro i = 1; i <= 3; i++)` | Laço **de fora**: uma volta para cada tabuada (cada **linha** da saída). |
| `escreva("Tabuada do ", i, ": ")` | Executa 3 vezes, uma por linha. |
| `para (inteiro j = 1; j <= 5; j++)` | Laço **de dentro**: recomeça do 1 a cada volta do de fora. |
| `escreva(i * j, " ")` | Executa 3 × 5 = **15 vezes** no total. |
| `escreva("\n")` | Depois do laço de dentro, ainda dentro do de fora: termina cada linha. |

> **Dica:** em laços aninhados que desenham ou mostram tabelas, o laço de fora costuma cuidar das **linhas** e o de dentro, das **colunas**. O `"\n"` fica no laço de fora, logo depois do de dentro.

**Exemplo 11.6 – Tabuleiro de asteriscos e quadro de horários**

Um quadro retangular de `*` com 3 linhas e 6 colunas:

```portugol
programa
{
	funcao inicio()
	{
		const inteiro LINHAS = 3
		const inteiro COLUNAS = 6

		para (inteiro linha = 1; linha <= LINHAS; linha++)
		{
			para (inteiro coluna = 1; coluna <= COLUNAS; coluna++)
			{
				escreva("*")
			}
			escreva("\n")
		}
	}
}
```

```text
******
******
******
```

O mesmo esquema monta o quadro de horários da turma: para cada dia (laço de fora), todas as aulas do dia (laço de dentro).

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro dia = 2; dia <= 6; dia++)
		{
			escreva("Dia ", dia, ": ")
			para (inteiro aula = 1; aula <= 4; aula++)
			{
				escreva("[aula ", aula, "] ")
			}
			escreva("\n")
		}
	}
}
```

A primeira linha da saída é `Dia 2: [aula 1] [aula 2] [aula 3] [aula 4]`, e o quadro tem 5 linhas iguais, de segunda (2) a sexta (6).

### O laço de dentro pode depender do de fora

Se a condição do laço de dentro usar a variável do de fora, cada linha pode ter um tamanho diferente:

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro i = 1; i <= 4; i++)
		{
			para (inteiro j = 1; j <= i; j++)
			{
				escreva("*")
			}
			escreva("\n")
		}
	}
}
```

```text
*
**
***
****
```

Na linha 1, o laço de dentro dá 1 volta; na linha 2, dá 2 voltas, e assim por diante.

---

## 11.5 Qual laço usar? Quadro comparativo dos três

| | `enquanto` | `faca-enquanto` | `para` |
| --- | --- | --- | --- |
| Teste da condição | Antes de cada volta | Depois de cada volta | Antes de cada volta |
| Execuções mínimas | 0 | 1 | 0 |
| Número de voltas | Desconhecido de antemão | Desconhecido de antemão | **Conhecido** de antemão (ou calculável) |
| Uso típico | Sentinela, "até acontecer algo", contas que param numa condição | Menu, validação, jogadas | Contagens, tabuadas, percorrer N alunos, vetores |
| Exemplo do livro | Média com sentinela (cap. 9) | Menu do Sistema de Notas (cap. 10) | Maior e menor média de 35 alunos (cap. 11) |

Uma pergunta resolve a maioria das dúvidas:

1. **Eu sei quantas voltas serão** (um número fixo, ou um valor lido antes do laço)? Use **`para`**.
2. Não sei, e o bloco **precisa** executar pelo menos uma vez? Use **`faca-enquanto`**.
3. Não sei, e pode ser que o bloco **não** deva executar? Use **`enquanto`**.

> **Curiosidade:** os três laços são equivalentes em poder: qualquer programa escrito com um pode ser reescrito com qualquer outro. A escolha é sobre **clareza**. Um `para` diz logo na primeira linha "isto vai repetir N vezes", e quem lê o código entende sem procurar o `i++` lá embaixo.

---

## Testes de mesa

### Teste 1 – A variável i a cada volta (Exemplo 11.4)

Entradas: `6.5`, `9.0`, `4.5`, `8.0`.

| Passo | i | i <= 4? | media lida | i == 1? | maior | menor | soma |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | V | 6.5 | V | 6.5 | 6.5 | 6.5 |
| 2 | 2 | V | 9.0 | F (9.0 > 6.5) | 9.0 | 6.5 | 15.5 |
| 3 | 3 | V | 4.5 | F (4.5 < 6.5) | 9.0 | 4.5 | 20.0 |
| 4 | 4 | V | 8.0 | F (nenhuma troca) | 9.0 | 4.5 | 28.0 |
| 5 | 5 | F: sai | | | 9.0 | 4.5 | 28.0 |

Saída: média geral 28.0 / 4 = 7.0, maior 9.0, menor 4.5. Repare no passo 5: o `i` chega a 5, a condição é testada, dá falso, e o bloco não executa. O `i++` sempre acontece **uma vez a mais** que o número de voltas.

### Teste 2 – Laço aninhado com i e j (triângulo de asteriscos)

| Passo | i | j | j <= i? | Ação | Linha da saída até agora |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | V | `escreva("*")` | `*` |
| 2 | 1 | 2 | F | sai do de dentro; `escreva("\n")` | `*` (linha completa) |
| 3 | 2 | 1 | V | `escreva("*")` | `*` |
| 4 | 2 | 2 | V | `escreva("*")` | `**` |
| 5 | 2 | 3 | F | sai do de dentro; `escreva("\n")` | `**` (linha completa) |
| 6 | 3 | 1 | V | `escreva("*")` | `*` |
| 7 | 3 | 2 | V | `escreva("*")` | `**` |
| 8 | 3 | 3 | V | `escreva("*")` | `***` |
| 9 | 3 | 4 | F | sai do de dentro; `escreva("\n")` | `***` (linha completa) |
| ... | 4 | 1 a 4 | | quatro `*` | `****` |
| último | 5 | | | `i <= 4` é falso: fim | |

Total de asteriscos: 1 + 2 + 3 + 4 = 10. A cada nova volta do laço de fora, o `j` **recomeça do 1**, porque a inicialização `inteiro j = 1` faz parte do laço de dentro e é executada de novo.

---

## Erros comuns

**1. Usar vírgula em vez de ponto e vírgula.**
`para (inteiro i = 1, i <= 5, i++)`.
**Como corrigir:** as três partes são separadas por `;`.

**2. Usar a variável do para depois do laço.**
Com `para (inteiro i = 1; ...)`, a variável `i` não existe depois do `}`.
**Como corrigir:** se precisar dela fora, declare antes do laço e use `para (i = 1; ...)`.

**3. Errar o número de voltas.**
`para (inteiro i = 1; i < 10; i++)` dá 9 voltas, não 10.
**Como corrigir:** começando em 1, use `<=`; começando em 0, use `<`. Confira com "último − primeiro + 1".

**4. Atualização no sentido errado.**
`para (inteiro i = 10; i >= 1; i++)`: `i` sobe, e a condição `i >= 1` nunca fica falsa.
**Como corrigir:** contagem decrescente usa `i--` (ou `i -= passo`).

**5. Mudar a variável de controle dentro do bloco.**
Um `i = i + 1` dentro do bloco, além do `i++` da atualização, faz o laço pular valores.
**Como corrigir:** deixe a atualização só no cabeçalho do `para`. Se precisar de outro passo, mude o cabeçalho.

**6. Inicializar o maior com 0 e o menor com 0.**
O menor nunca é atualizado (nenhuma média é menor que 0).
**Como corrigir:** use o primeiro valor lido como maior e menor (Exemplo 11.4).

**7. Usar a mesma variável nos dois laços aninhados.**
`para (inteiro i ...)` dentro de outro `para (inteiro i ...)`: o Portugol Studio recusa, porque `i` já existe naquele trecho.
**Como corrigir:** use `i` no de fora e `j` no de dentro.

**8. Colocar o "\n" no lugar errado em laços aninhados.**
Dentro do laço de dentro, ele quebra a linha a cada caractere; fora dos dois laços, tudo sai numa linha só.
**Como corrigir:** o `"\n"` fica no laço de fora, logo depois do laço de dentro.

**9. Ponto e vírgula depois do parêntese.**
`para (inteiro i = 1; i <= 5; i++);` não é aceito pelo Portugol Studio.
**Como corrigir:** apague o `;` do final.

---

## Para pensar

Quantas vezes a palavra `oi` aparece na tela? Responda **sem** executar e sem desenhar o teste de mesa inteiro: descubra uma conta que dê a resposta.

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro i = 1; i <= 4; i++)
		{
			para (inteiro j = i; j <= 4; j++)
			{
				escreva("oi ")
			}
		}
		escreva("\n")
	}
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Escreva o cabeçalho do `para` que faz `i` assumir os valores:

a) 1, 2, 3, ..., 100 b) 100, 99, ..., 1 c) 0, 3, 6, ..., 30 d) 1, 2, 4, 8, ..., 256 (dica: a atualização pode ser `i = i * 2`)

**2.** Quantas voltas dá cada laço?

a) `para (inteiro i = 0; i < 20; i++)` b) `para (inteiro i = 5; i <= 15; i++)` c) `para (inteiro i = 10; i > 0; i -= 2)` d) `para (inteiro i = 1; i < 1; i++)`

**3.** Reescreva com `para`:

```portugol
programa
{
	funcao inicio()
	{
		inteiro k = 20
		enquanto (k >= 0)
		{
			escreva(k, " ")
			k = k - 5
		}
	}
}
```

**4.** Em dois laços aninhados, o de fora dá 6 voltas e o de dentro dá 8 voltas a cada volta do de fora. Quantas vezes executa um comando que está: a) só no laço de fora? b) dentro do laço de dentro?

### Aplicação

**5.** Faça um programa que mostre a soma dos números ímpares de 1 a 99.

**6.** Faça um programa que leia um número N e mostre todos os seus divisores. Para 12: `1 2 3 4 6 12`.

**7.** Faça um programa que leia N e calcule o fatorial de N com `para` (compare com o "Para pensar" do capítulo 9).

**8.** Faça um programa que leia as notas de 5 alunos e mostre quantos tiraram nota acima da média da turma. Atenção: para isso, é preciso saber a média **antes** de comparar. Por enquanto, leia as notas duas vezes (no capítulo 12, os vetores vão resolver isso de um jeito bem melhor).

**9.** Faça um programa que leia a temperatura de cada dia da semana (7 dias) e mostre a maior, a menor e a diferença entre elas (amplitude térmica).

### Desafio

**10.** Faça um programa que leia N e desenhe um triângulo de números:

```text
1
1 2
1 2 3
1 2 3 4
```

(para N = 4).

**11.** Faça um programa que mostre a tabuada completa de 1 a 10 em formato de tabela, com 10 linhas e 10 colunas, separando os números por tabulação (`\t`, capítulo 2).

**12.** Faça um programa que leia a quantidade de alunos e, para cada aluno, a quantidade de notas e as notas. Para cada aluno, mostre a média. No fim, mostre qual **número** de aluno teve a maior média.

**13.** O Caio quer mostrar todas as combinações de lanche da cantina: 3 salgados (numerados de 1 a 3) com 4 sucos (1 a 4). Escreva o programa com laços aninhados, mostrando `salgado X + suco Y` em cada linha. Quantas linhas aparecem? E se a cantina tivesse 3 salgados, 4 sucos e 2 sobremesas?

---

## Problemas estilo olimpíada

### Problema 1 – Número primo

Na olimpíada de Matemática, um dos desafios era descobrir se um número é **primo**: um inteiro maior que 1 que só é divisível por 1 e por ele mesmo.

- **Tarefa:** dizer se N é primo.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha com `S` se N for primo, ou `N` caso contrário.
- **Restrições:** 2 ≤ N ≤ 100000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `7` | `S` |
| 2 | `12` | `N` |
| 3 | `2` | `S` |
| 4 | `91` | `N` |

### Problema 2 – Tabuleiro de xadrez

O clube de xadrez quer imprimir tabuleiros de vários tamanhos para treinar aberturas. No tabuleiro, as casas se alternam entre escuras (`#`) e claras (`.`), e a casa do canto superior esquerdo é escura.

- **Tarefa:** desenhar um tabuleiro N × N.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** N linhas, cada uma com N caracteres, `#` ou `.`, sem espaços.
- **Restrições:** 1 ≤ N ≤ 50.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3` | `#.#`<br>`.#.`<br>`#.#` |
| 2 | `4` | `#.#.`<br>`.#.#`<br>`#.#.`<br>`.#.#` |
| 3 | `1` | `#` |

> **Dica:** numere as linhas e as colunas a partir de 0. Olhe a soma `linha + coluna` nas casas escuras.

### Problema 3 – Maior sequência crescente

A professora Helena anotou as notas do Caio em todas as provas do ano, na ordem em que foram feitas. Ela quer elogiar o esforço dele: qual foi a maior sequência de provas **seguidas** em que a nota **sempre subiu**?

- **Tarefa:** encontrar o tamanho da maior sequência de notas consecutivas estritamente crescente.
- **Entrada:** a primeira linha contém o inteiro N, o número de provas. Cada uma das N linhas seguintes contém um inteiro, a nota de uma prova, na ordem.
- **Saída:** uma linha com o tamanho da maior sequência crescente.
- **Restrições:** 1 ≤ N ≤ 1000; 0 ≤ nota ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `6`<br>`50`<br>`70`<br>`80`<br>`60`<br>`90`<br>`95` | `3` |
| 2 | `5`<br>`90`<br>`80`<br>`70`<br>`60`<br>`50` | `1` |
| 3 | `7`<br>`30`<br>`40`<br>`40`<br>`50`<br>`60`<br>`70`<br>`20` | `4` |

> **Dica:** no exemplo 3, a nota repetida (40, 40) **quebra** a sequência: "sempre subiu" exige que cada nota seja **maior** que a anterior.

---

## Resumo do capítulo

- `para (inicialização; condição; atualização) { ... }` junta as três partes de um laço numa linha. As partes são separadas por `;`.
- A inicialização executa uma vez; a condição, antes de cada volta; a atualização, depois de cada volta.
- Uma variável declarada no `para` só existe dentro dele.
- O `para` conta para cima (`i++`), para baixo (`i--`) e com qualquer passo (`i += 2`, `i -= 10`).
- Para achar o maior e o menor de uma série, use o **primeiro valor** como ponto de partida e compare os seguintes.
- Em **laços aninhados**, o de dentro faz todas as suas voltas para cada volta do de fora. O número total de execuções do bloco de dentro é o produto das voltas (quando os limites são fixos).
- Use `para` quando o número de voltas é conhecido; `enquanto` quando pode ser zero e não se sabe quantas; `faca-enquanto` quando é pelo menos uma.

---

## Gabarito comentado

**Para pensar.** `oi` aparece **10** vezes. Para i = 1, o `j` vai de 1 a 4 (4 vezes); para i = 2, de 2 a 4 (3 vezes); para i = 3, 2 vezes; para i = 4, 1 vez. Total: 4 + 3 + 2 + 1 = 10.

| Passo | i | j vai de... até 4 | Voltas do de dentro | Total acumulado |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 4 | 4 |
| 2 | 2 | 2 | 3 | 7 |
| 3 | 3 | 3 | 2 | 9 |
| 4 | 4 | 4 | 1 | 10 |

É o triângulo de asteriscos "de cabeça para baixo". Para um N qualquer, o total é N + (N − 1) + ... + 1 = N × (N + 1) / 2, a fórmula de Gauss do capítulo 9.

**1.** a) `para (inteiro i = 1; i <= 100; i++)` b) `para (inteiro i = 100; i >= 1; i--)` c) `para (inteiro i = 0; i <= 30; i += 3)` d) `para (inteiro i = 1; i <= 256; i = i * 2)`

**2.** a) 20 b) 11 c) 5 (10, 8, 6, 4, 2) d) 0

**3.**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro k = 20; k >= 0; k -= 5)
		{
			escreva(k, " ")
		}
	}
}
```

Saída: `20 15 10 5 0`.

**4.** a) 6 vezes b) 6 × 8 = 48 vezes

**5.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro soma = 0

		para (inteiro i = 1; i <= 99; i += 2)
		{
			soma = soma + i
		}

		escreva("Soma dos ímpares: ", soma, "\n")
	}
}
```

Saída: `Soma dos ímpares: 2500`. Comentário: com passo 2 a partir de 1, o laço só visita ímpares, e nem é preciso testar `% 2`.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro N

		leia(N)

		para (inteiro d = 1; d <= N; d++)
		{
			se (N % d == 0)
			{
				escreva(d, " ")
			}
		}
		escreva("\n")
	}
}
```

**7.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro N, fatorial

		leia(N)

		fatorial = 1
		para (inteiro i = 2; i <= N; i++)
		{
			fatorial = fatorial * i
		}

		escreva(N, "! = ", fatorial, "\n")
	}
}
```

Comentário: o laço começa em 2 porque multiplicar por 1 não muda nada. Para N = 0 e N = 1, o laço não executa, e o resultado é 1, que é o correto (0! = 1 por definição). Cuidado: o tipo `inteiro` só guarda até 2147483647, e 13! já passa disso. O resultado sai errado, sem nenhum aviso.

**8.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro ALUNOS = 5
		real nota, soma, mediaTurma
		inteiro acima

		soma = 0.0
		escreva("Digite as notas (1ª vez):\n")
		para (inteiro i = 1; i <= ALUNOS; i++)
		{
			leia(nota)
			soma = soma + nota
		}
		mediaTurma = soma / ALUNOS

		acima = 0
		escreva("Digite as notas de novo (2ª vez):\n")
		para (inteiro i = 1; i <= ALUNOS; i++)
		{
			leia(nota)
			se (nota > mediaTurma)
			{
				acima++
			}
		}

		escreva("Média da turma: ", mediaTurma, "\n")
		escreva("Acima da média: ", acima, "\n")
	}
}
```

Comentário: digitar tudo duas vezes é tedioso e arriscado (e se o usuário errar na segunda vez?). O problema é que, com uma variável `nota` só, cada valor novo **apaga** o anterior. Guardar todos os valores para usá-los depois é exatamente o que os vetores fazem.

**9.**

```portugol
programa
{
	funcao inicio()
	{
		real temperatura, maior, menor

		maior = 0.0
		menor = 0.0

		para (inteiro dia = 1; dia <= 7; dia++)
		{
			escreva("Temperatura do dia ", dia, ": ")
			leia(temperatura)
			se (dia == 1 ou temperatura > maior)
			{
				maior = temperatura
			}
			se (dia == 1 ou temperatura < menor)
			{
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

**10.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro N

		leia(N)

		para (inteiro i = 1; i <= N; i++)
		{
			para (inteiro j = 1; j <= i; j++)
			{
				escreva(j, " ")
			}
			escreva("\n")
		}
	}
}
```

**11.**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro i = 1; i <= 10; i++)
		{
			para (inteiro j = 1; j <= 10; j++)
			{
				escreva(i * j, "\t")
			}
			escreva("\n")
		}
	}
}
```

**12.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro alunos, notas, melhorAluno
		real nota, soma, media, maiorMedia

		escreva("Quantos alunos? ")
		leia(alunos)

		melhorAluno = 0
		maiorMedia = 0.0

		para (inteiro a = 1; a <= alunos; a++)
		{
			escreva("Quantas notas tem o aluno ", a, "? ")
			leia(notas)

			soma = 0.0
			para (inteiro n = 1; n <= notas; n++)
			{
				escreva("Nota ", n, ": ")
				leia(nota)
				soma = soma + nota
			}
			media = soma / notas
			escreva("Média do aluno ", a, ": ", media, "\n")

			se (a == 1 ou media > maiorMedia)
			{
				maiorMedia = media
				melhorAluno = a
			}
		}

		escreva("Maior média: aluno ", melhorAluno, " (", maiorMedia, ")\n")
	}
}
```

Comentário: o `soma = 0.0` fica **dentro** do laço de fora, mas **antes** do de dentro: cada aluno começa sua soma do zero. É o erro comum 2 do capítulo 9 ao contrário: aqui, zerar dentro do laço de fora é exatamente o que se quer.

**13.**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro salgado = 1; salgado <= 3; salgado++)
		{
			para (inteiro suco = 1; suco <= 4; suco++)
			{
				escreva("salgado ", salgado, " + suco ", suco, "\n")
			}
		}
	}
}
```

São 3 × 4 = 12 linhas. Com 2 sobremesas, seriam três laços aninhados e 3 × 4 × 2 = 24 combinações. Esse é o **princípio multiplicativo** da análise combinatória.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro N
		logico primo

		leia(N)

		primo = verdadeiro
		para (inteiro d = 2; d * d <= N; d++)
		{
			se (N % d == 0)
			{
				primo = falso
			}
		}

		se (primo)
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

Teste de mesa com o exemplo 4 (N = 91):

| Passo | d | d * d <= 91? | 91 % d | primo |
| --- | --- | --- | --- | --- |
| 1 | 2 | V (4) | 1 | V |
| 2 | 3 | V (9) | 1 | V |
| 3 | 4 | V (16) | 3 | V |
| 4 | 5 | V (25) | 1 | V |
| 5 | 6 | V (36) | 1 | V |
| 6 | 7 | V (49) | 0 | **F** |
| 7 | 8 | V (64) | 3 | F |
| 8 | 9 | V (81) | 1 | F |
| 9 | 10 | F (100): sai | | F |

Saída: `N` (91 = 7 × 13). Comentário: por que parar em `d * d <= N`? Se N tem um divisor maior que a raiz quadrada de N, ele tem que ter também um divisor **menor** que ela (13 × 7: o 7 é encontrado antes). Para N = 100000, isso reduz o laço de 99998 voltas para 315. Com N = 2 ou 3, o laço não executa nenhuma volta e a flag continua verdadeira: os dois são primos.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro N

		leia(N)

		para (inteiro linha = 0; linha < N; linha++)
		{
			para (inteiro coluna = 0; coluna < N; coluna++)
			{
				se ((linha + coluna) % 2 == 0)
				{
					escreva("#")
				}
				senao
				{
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
programa
{
	funcao inicio()
	{
		inteiro N, nota, anterior, atual, maior

		leia(N)
		leia(anterior)

		atual = 1
		maior = 1

		para (inteiro i = 2; i <= N; i++)
		{
			leia(nota)
			se (nota > anterior)
			{
				atual++
			}
			senao
			{
				atual = 1
			}
			se (atual > maior)
			{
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

Saída: `4`. Comentário: o programa só precisa lembrar **duas** notas (a anterior e a atual) e dois contadores (o tamanho da sequência atual e o da maior). A primeira nota é lida antes do laço, que começa em `i = 2`. Com N = 1, o laço não executa e a resposta é 1.
