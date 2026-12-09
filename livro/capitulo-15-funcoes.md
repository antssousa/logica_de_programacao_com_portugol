# Capítulo 15 – Funções e passagem de parâmetros

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Dividir** um programa em funções, cada uma com uma responsabilidade.
2. **Escrever** funções com e sem parâmetros, com e sem retorno (`retorne`).
3. **Distinguir** variáveis locais de globais e prever onde cada uma pode ser usada.
4. **Explicar** a diferença entre passagem por valor e por referência (`&`) com um teste de mesa.
5. **Passar** vetores como parâmetro para funções.

---

## Situação-problema: o programa que ficou grande demais

O Sistema de Notas da Turma 1A cresceu. O menu do capítulo 10, as validações, os vetores do capítulo 12, a busca com nomes em maiúsculas do capítulo 14: tudo dentro de uma única `funcao inicio()`, com mais de 150 linhas. A professora Helena pediu uma mudança pequena, "aceitar notas com meio ponto, mas não com 7.3", e o Caio passou uma tarde inteira procurando **todos** os lugares em que uma nota era lida e validada.

> — Eram quatro — contou ele. — Eu achei três. A quarta só apareceu quando a professora testou.

A Bia lembrou do capítulo 1:

> — Na receita do bolo, a gente escreve "faça a cobertura (veja a receita na página 12)". Não copia a receita da cobertura dentro de cada receita de bolo. Se a cobertura mudar, muda num lugar só.

Um programa também pode ter "receitas dentro de receitas". No Portugol Studio, elas se chamam **funções**, e você já escreve uma desde o capítulo 2: a `inicio`.

---

## 15.1 Por que dividir o programa em funções

Uma **função** é um bloco de comandos com um **nome**, que pode ser executado (**chamado**) de qualquer lugar do programa, quantas vezes for preciso. Você já usou muitas: `escreva`, `leia`, `mat.arredondar`, `tx.caixa_alta`. Agora vai criar as suas.

Dividir o programa em funções traz quatro vantagens:

| Vantagem | O que significa | No caso do Caio |
| --- | --- | --- |
| **Reaproveitamento** | Escreve uma vez, usa várias | A validação da nota, escrita uma vez, chamada nos quatro lugares |
| **Manutenção** | Muda num lugar só | A regra do meio ponto mudaria em uma função |
| **Legibilidade** | O nome explica o que o trecho faz | `lerNotaValida()` diz mais que oito linhas de `faca-enquanto` |
| **Divisão do trabalho** | Cada função pode ser escrita e testada separadamente | A Bia faz `calcularMedia`, o Caio faz `mostrarSituacao` |

---

## 15.2 Função sem parâmetro e sem retorno

```text
funcao nomeDaFuncao()
{
	comandos
}
```

**Exemplo 15.1 – Um cabeçalho que se repete**

```portugol
programa
{
	funcao inicio()
	{
		mostrarCabecalho()
		escreva("Relatório de notas\n")
		mostrarCabecalho()
		escreva("Relatório de frequência\n")
	}

	funcao mostrarCabecalho()
	{
		escreva("==============================\n")
		escreva("  SISTEMA DE NOTAS - TURMA 1A\n")
		escreva("==============================\n")
	}
}
```

```text
==============================
  SISTEMA DE NOTAS - TURMA 1A
==============================
Relatório de notas
==============================
  SISTEMA DE NOTAS - TURMA 1A
==============================
Relatório de frequência
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `funcao mostrarCabecalho()` | **Declara** a função: o nome e, entre parênteses, os parâmetros (nenhum, aqui). Fica dentro de `programa`, fora de `inicio`. |
| As três linhas de `escreva` | O **corpo** da função: o que acontece cada vez que ela é chamada. |
| `mostrarCabecalho()` dentro de `inicio` | **Chama** a função: o programa "pula" para o corpo dela, executa tudo e **volta** para a linha seguinte à chamada. |

O programa sempre começa pela `inicio`. As outras funções só executam quando são chamadas, na ordem das chamadas, e não na ordem em que aparecem no arquivo.

> **Dica:** dê às funções nomes que começam com um **verbo** e dizem o que elas fazem: `mostrarCabecalho`, `lerNota`, `calcularMedia`. Use o mesmo padrão camelCase das variáveis (capítulo 3).

> **Curiosidade:** também se pode escrever `funcao vazio mostrarCabecalho()`. A palavra `vazio` diz, explicitamente, que a função não devolve nenhum valor. Sem tipo nenhum, o Portugol Studio entende a mesma coisa.

---

## 15.3 Função com parâmetros

Uma função fica muito mais útil quando recebe **valores** para trabalhar. Esses valores são os **parâmetros**: variáveis declaradas entre os parênteses, que recebem os valores passados na chamada.

**Exemplo 15.2 – Uma linha de qualquer tamanho**

```portugol
programa
{
	funcao inicio()
	{
		desenharLinha(10, '*')
		escreva("Boletim\n")
		desenharLinha(20, '-')
	}

	funcao desenharLinha(inteiro tamanho, caracter simbolo)
	{
		para (inteiro i = 1; i <= tamanho; i++)
		{
			escreva(simbolo)
		}
		escreva("\n")
	}
}
```

```text
**********
Boletim
--------------------
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `funcao desenharLinha(inteiro tamanho, caracter simbolo)` | Dois parâmetros, cada um com tipo e nome, separados por vírgula. |
| `desenharLinha(10, '*')` | Os **argumentos** 10 e `'*'` são copiados para `tamanho` e `simbolo`, **na ordem**: o primeiro argumento vai para o primeiro parâmetro. |
| `desenharLinha(20, '-')` | Na segunda chamada, os mesmos parâmetros recebem outros valores. |
| `i <= tamanho` | Dentro da função, os parâmetros são variáveis comuns. |

> **Atenção:** a chamada precisa ter **a mesma quantidade** de argumentos que a função tem de parâmetros, **na mesma ordem** e com tipos compatíveis. `desenharLinha('*', 10)` troca a ordem e não funciona; `desenharLinha(10)` falta um argumento.

---

## 15.4 Função com retorno (retorne)

Algumas funções **calculam** um resultado e o **devolvem** para quem chamou, como `mat.arredondar`. Para isso, a função declara o **tipo** do valor que devolve e usa o comando **`retorne`**.

```text
funcao tipo nomeDaFuncao(parâmetros)
{
	comandos
	retorne valor
}
```

**Exemplo 15.3 – O Sistema de Notas reorganizado**

```portugol
programa
{
	const real MEDIA_MINIMA = 7.0

	funcao inicio()
	{
		real n1, n2, n3, media

		n1 = lerNotaValida(1)
		n2 = lerNotaValida(2)
		n3 = lerNotaValida(3)

		media = calcularMedia(n1, n2, n3)

		mostrarSituacao(media)
	}

	funcao real lerNotaValida(inteiro numero)
	{
		real nota
		faca
		{
			escreva("Nota ", numero, " (0 a 10): ")
			leia(nota)
		}
		enquanto (nota < 0 ou nota > 10)
		retorne nota
	}

	funcao real calcularMedia(real a, real b, real c)
	{
		retorne (a + b + c) / 3
	}

	funcao mostrarSituacao(real media)
	{
		escreva("Média: ", media, "\n")
		se (media >= MEDIA_MINIMA)
		{
			escreva("Aprovado\n")
		}
		senao
		{
			escreva("Reprovado\n")
		}
	}
}
```

Com `8.0`, `11`, `9.0` e `7.0`:

```text
Nota 1 (0 a 10): 8.0
Nota 2 (0 a 10): 11
Nota 2 (0 a 10): 9.0
Nota 3 (0 a 10): 7.0
Média: 8.0
Aprovado
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const real MEDIA_MINIMA = 7.0` | Fora de todas as funções: pode ser usada por qualquer uma (seção 15.5). |
| `n1 = lerNotaValida(1)` | Chama a função e **guarda o valor devolvido**. A chamada "vira" o valor retornado. |
| `funcao real lerNotaValida(inteiro numero)` | O `real` depois de `funcao` diz o **tipo do retorno**. |
| `retorne nota` | Devolve o valor de `nota` para quem chamou e **encerra** a função na hora. |
| `funcao real calcularMedia(real a, real b, real c)` | Três parâmetros, um retorno. O corpo cabe numa linha. |
| `retorne (a + b + c) / 3` | O `retorne` aceita uma expressão inteira. |
| `funcao mostrarSituacao(real media)` | Sem tipo: não devolve nada, só mostra. |

Agora, a `inicio` lê como um resumo do programa: lê três notas válidas, calcula a média, mostra a situação. Os detalhes ficam nas funções. E a mudança do meio ponto que custou uma tarde ao Caio? Seria em **uma** linha, a condição do `enquanto` dentro de `lerNotaValida`.

### Regras do retorne

- Uma função com tipo **precisa** retornar um valor **em todos os caminhos**. Se um `se` retorna e o `senao` não, o Portugol Studio recusa: "A função possui situações que não retornam nenhum valor".
- O `retorne` **encerra a função**. Comandos depois dele, no mesmo bloco, nunca executam (e o Portugol Studio avisa que há "trechos de código que não são alcançáveis").
- Uma função sem tipo não pode ser usada como valor: `escreva(mostrarSituacao(8.0))` é erro.

**Exemplo 15.4 – Função lógica**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro ano = 2024; ano <= 2028; ano++)
		{
			se (ehBissexto(ano))
			{
				escreva(ano, " é bissexto\n")
			}
		}
	}

	funcao logico ehBissexto(inteiro ano)
	{
		retorne (ano % 4 == 0 e ano % 100 != 0) ou ano % 400 == 0
	}
}
```

Saída: `2024 é bissexto` e `2028 é bissexto`. A condição do Problema 1 do capítulo 7 ganhou um nome. Funções que respondem "sim ou não" costumam começar com `eh`, `tem` ou `pode`: `ehPrimo`, `temDigito`, `podeVotar`.

---

## 15.5 Escopo: variáveis locais e globais

O **escopo** de uma variável é o trecho do programa em que ela existe.

| Tipo | Onde é declarada | Onde pode ser usada |
| --- | --- | --- |
| **Local** | Dentro de uma função (inclusive os parâmetros) | Só dentro daquela função |
| **Global** | Dentro de `programa`, fora de todas as funções | Em todas as funções |

No Exemplo 15.3, `n1` é local da `inicio`, e `nota` é local da `lerNotaValida`. Uma não enxerga a outra. Se `mostrarSituacao` tentasse usar `n1`, o Portugol Studio diria "A variável n1 não foi declarada neste escopo". Já `MEDIA_MINIMA` é global: todas as funções a enxergam.

**Exemplo 15.5 – Um contador global**

```portugol
programa
{
	inteiro notasLancadas = 0

	funcao inicio()
	{
		lancarNota(8.0)
		lancarNota(6.5)
		lancarNota(9.0)
		escreva("Total de notas lançadas: ", notasLancadas, "\n")
	}

	funcao lancarNota(real nota)
	{
		notasLancadas++
		escreva("Nota ", notasLancadas, ": ", nota, "\n")
	}
}
```

```text
Nota 1: 8.0
Nota 2: 6.5
Nota 3: 9.0
Total de notas lançadas: 3
```

A variável `notasLancadas` é global: a `lancarNota` a altera, e a `inicio` vê o valor alterado.

> **Atenção:** variáveis globais são práticas, mas perigosas. Qualquer função pode mudá-las, e, num programa grande, descobrir **quem** mudou um valor errado vira uma caça ao tesouro. Prefira variáveis locais e passe os valores por parâmetro e retorno. Use globais para **constantes** (`const`) e, com moderação, para dados que o programa inteiro realmente compartilha.

> **Dica:** duas funções podem ter variáveis locais com o **mesmo nome** sem conflito: o `i` do `para` de uma função não tem nada a ver com o `i` de outra. É como duas famílias que têm, cada uma, um filho chamado Pedro.

---

## 15.6 Passagem por valor e por referência (&)

### Por valor: a função recebe uma cópia

Até agora, todos os parâmetros foram passados **por valor**: a função recebe uma **cópia** do argumento. Mudar o parâmetro dentro da função **não muda** a variável original.

### Por referência: a função recebe a própria variável

Com um **`&`** antes do nome do parâmetro, a passagem é **por referência**: o parâmetro passa a ser um **outro nome** para a variável original. Mudar o parâmetro **muda** a variável de quem chamou.

**Exemplo 15.6 – O pote de biscoitos, por valor e por referência**

A Bia e o Caio dividem um pote de biscoitos. Cada um tem sua forma de "comer 3 biscoitos":

```portugol
programa
{
	funcao inicio()
	{
		inteiro pote

		pote = 10
		comerPorValor(pote)
		escreva("Depois de comerPorValor: ", pote, " biscoitos\n")

		pote = 10
		comerPorReferencia(pote)
		escreva("Depois de comerPorReferencia: ", pote, " biscoitos\n")
	}

	funcao comerPorValor(inteiro biscoitos)
	{
		biscoitos = biscoitos - 3
		escreva("Dentro de comerPorValor: ", biscoitos, "\n")
	}

	funcao comerPorReferencia(inteiro &biscoitos)
	{
		biscoitos = biscoitos - 3
		escreva("Dentro de comerPorReferencia: ", biscoitos, "\n")
	}
}
```

```text
Dentro de comerPorValor: 7
Depois de comerPorValor: 10 biscoitos
Dentro de comerPorReferencia: 7
Depois de comerPorReferencia: 7 biscoitos
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `funcao comerPorValor(inteiro biscoitos)` | Por valor: `biscoitos` é uma **cópia** de `pote`. É como tirar uma foto do pote e comer os biscoitos da foto. |
| `biscoitos = biscoitos - 3` em `comerPorValor` | Muda a cópia (7), mas o `pote` continua com 10. |
| `funcao comerPorReferencia(inteiro &biscoitos)` | Por referência: o `&` faz `biscoitos` ser **o próprio** `pote`, com outro nome. É o pote de verdade. |
| `biscoitos = biscoitos - 3` em `comerPorReferencia` | Muda o pote de verdade: depois da chamada, `pote` vale 7. |

Quando usar cada uma:

| Use... | Quando... | Exemplo |
| --- | --- | --- |
| **Por valor** (padrão) | a função só precisa **ler** o valor | `calcularMedia(n1, n2, n3)` |
| **Retorno** | a função produz **um** resultado | `media = calcularMedia(...)` |
| **Por referência** (`&`) | a função precisa **alterar** variáveis de quem chamou, ou devolver **mais de um** resultado | `trocar(a, b)`, `lerIntervalo(min, max)` |

> **Atenção:** num parâmetro por referência, o argumento precisa ser uma **variável**. `comerPorReferencia(10)` é erro: não há pote nenhum para alterar. O Portugol Studio avisa: "Não é possível passar uma expressão constante para o parâmetro, pois este parâmetro espera uma referência".

---

## 15.7 Vetores como parâmetro

Um vetor é declarado como parâmetro com colchetes vazios: `real notas[]`. Como a função não sabe o tamanho, é comum passá-lo num segundo parâmetro.

**Exemplo 15.7 – Funções que trabalham com o vetor de notas**

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		const inteiro N = 5
		real notas[N] = {8.0, 5.0, 9.0, 6.0, 7.0}

		escreva("Média: ", mediaDoVetor(notas, N), "\n")
		escreva("Maior: ", maiorDoVetor(notas, N), "\n")

		arredondarTodas(notas, N)
	}

	funcao real mediaDoVetor(real v[], inteiro tamanho)
	{
		real soma = 0.0
		para (inteiro i = 0; i < tamanho; i++)
		{
			soma = soma + v[i]
		}
		retorne soma / tamanho
	}

	funcao real maiorDoVetor(real v[], inteiro tamanho)
	{
		real maior = v[0]
		para (inteiro i = 1; i < tamanho; i++)
		{
			se (v[i] > maior)
			{
				maior = v[i]
			}
		}
		retorne maior
	}

	funcao arredondarTodas(real v[], inteiro tamanho)
	{
		para (inteiro i = 0; i < tamanho; i++)
		{
			v[i] = mat.arredondar(v[i], 0)
			escreva(v[i], " ")
		}
		escreva("\n")
	}
}
```

Saída: `Média: 7.0`, `Maior: 9.0` e `8.0 5.0 9.0 6.0 7.0`.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `real v[]` | O parâmetro é um vetor de reais, de qualquer tamanho. |
| `mediaDoVetor(notas, N)` | Na chamada, passa-se só o **nome** do vetor, sem colchetes. |
| `inteiro tamanho` | O tamanho viaja junto, para os laços. |
| `funcao real maiorDoVetor` | A técnica do capítulo 11 (o primeiro como referência), agora reaproveitável para qualquer vetor de reais. |
| `v[i] = mat.arredondar(v[i], 0)` | Uma função pode **alterar** as posições do vetor recebido. |

> **Atenção:** no Portugol Studio, **vetores são sempre passados por referência**, mesmo sem o `&`. Se a função mudar `v[i]`, o vetor original muda. Isso evita copiar vetores enormes a cada chamada, mas exige cuidado: uma função que só deveria **ler** o vetor não deve alterá-lo.

---

## Testes de mesa

### Teste 1 – A pilha de chamadas (Exemplo 15.3)

Quando uma função chama outra, o computador "empilha" a chamada: guarda onde estava, executa a função chamada e, quando ela termina, "desempilha" e volta. O teste de mesa mostra a **pilha de chamadas** (a função mais recente fica por último) e as variáveis locais de cada uma.

Entradas: `8.0`, `11`, `9.0`, `7.0`.

| Passo | Pilha de chamadas | Comando | Variáveis locais da função do topo | Retorno |
| --- | --- | --- | --- | --- |
| 1 | inicio | `n1 = lerNotaValida(1)` | n1, n2, n3, media: sem valor | |
| 2 | inicio → lerNotaValida | `leia(nota)` | numero = 1, nota = 8.0 | |
| 3 | inicio → lerNotaValida | `retorne nota` | numero = 1, nota = 8.0 | 8.0 |
| 4 | inicio | `n1` recebe 8.0 | n1 = 8.0 | |
| 5 | inicio → lerNotaValida | `leia(nota)` (inválida, repete) | numero = 2, nota = 11.0 | |
| 6 | inicio → lerNotaValida | `leia(nota)` | numero = 2, nota = 9.0 | 9.0 |
| 7 | inicio → lerNotaValida | `leia(nota)` | numero = 3, nota = 7.0 | 7.0 |
| 8 | inicio | `n2 = 9.0`, `n3 = 7.0` | n1 = 8.0, n2 = 9.0, n3 = 7.0 | |
| 9 | inicio → calcularMedia | `retorne (a + b + c) / 3` | a = 8.0, b = 9.0, c = 7.0 | 8.0 |
| 10 | inicio | `media` recebe 8.0 | media = 8.0 | |
| 11 | inicio → mostrarSituacao | `escreva(...)`, `se (media >= 7.0)` | media = 8.0 (cópia) | |
| 12 | inicio | fim | | |

Repare em três coisas: cada chamada de `lerNotaValida` tem o **seu** `nota`, que nasce na chamada e some no retorno; os parâmetros `a`, `b` e `c` são cópias de `n1`, `n2` e `n3`; e o `media` de `mostrarSituacao` é **outra** variável, apesar do mesmo nome da `media` da `inicio`.

### Teste 2 – Antes e depois da passagem por referência

A função `trocar` do Problema 3 deste capítulo, chamada como `trocar(x, y)` com `x = 5` e `y = 2`:

```text
funcao trocar(inteiro &a, inteiro &b)
{
	inteiro aux = a
	a = b
	b = aux
}
```

| Passo | Comando | a (= x) | b (= y) | aux | x na inicio | y na inicio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | antes da chamada | – | – | – | 5 | 2 |
| 2 | `inteiro aux = a` | 5 | 2 | 5 | 5 | 2 |
| 3 | `a = b` | 2 | 2 | 5 | **2** | 2 |
| 4 | `b = aux` | 2 | 5 | 5 | 2 | **5** |
| 5 | depois da chamada | – | – | – | 2 | 5 |

As colunas `a` e `x` andam **juntas**: são a mesma variável. Sem o `&`, as colunas da `inicio` ficariam com 5 e 2 até o fim, e a troca aconteceria só nas cópias.

---

## Erros comuns

**1. Declarar a função dentro de outra.**
`funcao calcularMedia(...)` escrita dentro do bloco da `inicio`.
**Como corrigir:** cada função fica dentro de `programa`, uma depois da outra, nunca uma dentro da outra.

**2. Esquecer os parênteses na chamada.**
`mostrarCabecalho` em vez de `mostrarCabecalho()`.
**Como corrigir:** toda chamada tem parênteses, mesmo sem argumentos.

**3. Quantidade ou ordem de argumentos errada.**
O Portugol Studio avisa: "A função espera 1 parâmetro, mas foram passados 2 parâmetros".
**Como corrigir:** confira a declaração e passe os argumentos na mesma ordem.

**4. Esquecer o retorne em algum caminho.**
`se (n > 0) { retorne 1 }` sem nada para o caso contrário.
**Como corrigir:** garanta um `retorne` em cada caminho, ou um no final da função.

**5. Código depois do retorne.**
O `retorne` encerra a função; o que vem depois nunca executa, e o Portugol Studio recusa o programa.
**Como corrigir:** o `retorne` é o último comando do seu bloco.

**6. Ignorar o valor retornado.**
`calcularMedia(n1, n2, n3)` sozinho numa linha: a média é calculada e jogada fora.
**Como corrigir:** `media = calcularMedia(n1, n2, n3)`, ou use a chamada dentro de uma expressão.

**7. Usar uma variável local de outra função.**
"A variável n1 não foi declarada neste escopo".
**Como corrigir:** passe o valor por parâmetro.

**8. Esperar que um parâmetro por valor mude a variável original.**
A função "troca" dois números, mas, de volta na `inicio`, nada mudou.
**Como corrigir:** use `&` nos parâmetros que precisam alterar as variáveis de quem chamou.

**9. Passar um valor fixo ou uma posição de vetor para um parâmetro por referência.**
`trocar(5, 2)` ou `trocar(v[0], v[1])` com `trocar(inteiro &a, inteiro &b)`. O Portugol Studio só aceita variáveis simples nesses parâmetros.
**Como corrigir:** passe variáveis; para trocar posições de um vetor, passe o vetor e os índices (exercício 11).

**10. Abusar de variáveis globais.**
Todas as variáveis globais, nenhuma passagem de parâmetro: as funções ficam amarradas umas às outras e difíceis de testar.
**Como corrigir:** variáveis locais, parâmetros e retorno; globais só para constantes e dados realmente compartilhados.

---

## Para pensar

O que o programa abaixo mostra? Faça o teste de mesa com a pilha de chamadas.

```portugol
programa
{
	funcao inicio()
	{
		inteiro x = 3
		escreva(f(x), " ", x, "\n")
	}

	funcao inteiro f(inteiro x)
	{
		x = x + 1
		retorne g(x) * 2
	}

	funcao inteiro g(inteiro x)
	{
		retorne x + 10
	}
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Para cada função, diga o tipo de retorno, os parâmetros e se ela altera alguma variável de quem chama:

a) `funcao real area(real base, real altura)` b) `funcao mostrarMenu()` c) `funcao dobrar(inteiro &n)` d) `funcao logico ehPar(inteiro n)`

**2.** O que está errado em cada trecho?

a) `funcao inteiro quadrado(inteiro n) { escreva(n * n) }` b) chamar `area(5.0)` para a função do item 1a c) `funcao real metade(real n) { retorne n / 2 escreva("ok") }`

**3.** Diga o que é mostrado:

```portugol
programa
{
	inteiro total = 0

	funcao inicio()
	{
		somar(5)
		somar(3)
		escreva(total, "\n")
	}

	funcao somar(inteiro valor)
	{
		total = total + valor
	}
}
```

**4.** No Exemplo 15.6, o que seria mostrado se a `inicio` chamasse `comerPorReferencia(pote)` **duas vezes** seguidas, com `pote = 10` antes?

### Aplicação

**5.** Escreva uma função `real celsiusParaFahrenheit(real c)` e um programa que mostre a tabela de conversão de 0 a 40 °C, de 5 em 5.

**6.** Escreva uma função `logico ehPrimo(inteiro n)` (use o Problema 1 do capítulo 11) e um programa que mostre os primos de 1 a 50.

**7.** Escreva uma função `inteiro contarVogais(cadeia frase)` (use o Problema 3 do capítulo 14) e um programa que leia três frases e diga qual tem mais vogais.

**8.** Escreva uma função `inteiro lerInteiroEntre(inteiro minimo, inteiro maximo)` que pede um número e repete até ele estar entre minimo e maximo. Use-a para ler o dia (1 a 31), o mês (1 a 12) e o ano (1900 a 2100) de uma data.

**9.** Escreva uma função `funcao lerDuasNotas(real &n1, real &n2)` que lê duas notas e as devolve por referência, e uma função `real media(real a, real b)`. Use as duas num programa.

### Desafio

**10.** Escreva a função `real desvioDaMedia(real v[], inteiro tamanho)` que devolve a média das distâncias de cada nota até a média da turma (use `mat.valor_absoluto`). Reaproveite `mediaDoVetor` do Exemplo 15.7.

**11.** Escreva a função `ordenarVetor(inteiro v[], inteiro tamanho)` com a ordenação por seleção do exercício 13 do capítulo 12, e uma função `trocarPosicoes(inteiro v[], inteiro i, inteiro j)` chamada por ela, que troca os valores das posições `i` e `j` do vetor. Teste com um vetor de 8 posições.

**12.** Reescreva o menu do Exemplo 10.3 (capítulo 10) com funções: `inteiro mostrarMenuELerOpcao()`, `real lerNotaValida()` e `mostrarMedia(real soma, inteiro quantidade)`. A `inicio` deve ter no máximo 20 linhas.

**13.** Escreva a função `inteiro mdc(inteiro a, inteiro b)` do Problema 1 e, usando-a, a função `inteiro mmc(inteiro a, inteiro b)`, sabendo que mmc(a, b) = a × b / mdc(a, b). Mostre o mmc de 12 e 18.

---

## Problemas estilo olimpíada

### Problema 1 – MDC pelo algoritmo de Euclides

Há mais de 2300 anos, o matemático grego Euclides descreveu um jeito rápido de calcular o **máximo divisor comum** (MDC) de dois números: enquanto o segundo número não for zero, substitua o par (A, B) por (B, resto de A por B). Quando B chegar a zero, A é o MDC.

- **Tarefa:** calcular o MDC de dois números.
- **Entrada:** duas linhas, com os inteiros A e B.
- **Saída:** uma linha com o MDC de A e B.
- **Restrições:** 1 ≤ A, B ≤ 1000000000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `48`<br>`18` | `6` |
| 2 | `17`<br>`5` | `1` |
| 3 | `100`<br>`100` | `100` |

### Problema 2 – Primos gêmeos

**Primos gêmeos** são pares de números primos que diferem de 2, como (3, 5), (5, 7) e (11, 13). Ninguém sabe se existem infinitos pares assim: é um dos problemas em aberto mais famosos da Matemática.

- **Tarefa:** listar todos os pares de primos gêmeos (P, P + 2) com P + 2 ≤ N.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha para cada par, com os dois números separados por um espaço, em ordem crescente de P. Se não houver nenhum par, uma linha com `nenhum`.
- **Restrições:** 1 ≤ N ≤ 10000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `20` | `3 5`<br>`5 7`<br>`11 13`<br>`17 19` |
| 2 | `4` | `nenhum` |
| 3 | `7` | `3 5`<br>`5 7` |

> **Dica:** escreva a função `logico ehPrimo(inteiro n)` e use-a no laço principal. Lembre que 1 não é primo.

### Problema 3 – Ordenar três números

O Caio já ordenou três números no capítulo 7, com seis `senao se`. Agora, com funções, há um jeito mais elegante: comparar os números dois a dois e **trocar** os que estiverem fora de ordem.

- **Tarefa:** mostrar três números em ordem crescente.
- **Entrada:** três linhas, com os inteiros A, B e C.
- **Saída:** uma linha com os três números em ordem crescente, separados por um espaço.
- **Restrições:** −1000 ≤ A, B, C ≤ 1000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `9`<br>`2`<br>`5` | `2 5 9` |
| 2 | `3`<br>`3`<br>`1` | `1 3 3` |
| 3 | `-1`<br>`0`<br>`1` | `-1 0 1` |

> **Dica:** escreva `trocar(inteiro &x, inteiro &y)`. Depois: se A > B, troque A e B; se B > C, troque B e C; se A > B, troque A e B de novo.

---

## Resumo do capítulo

- Uma **função** é um bloco com nome, chamado de qualquer lugar: `nome(argumentos)`. O programa começa pela `inicio`.
- Declaração: `funcao [tipo] nome(tipo param1, tipo param2) { ... }`. Sem tipo (ou com `vazio`), não retorna nada.
- **`retorne valor`** devolve o resultado e encerra a função. Toda função com tipo precisa retornar em todos os caminhos.
- **Variáveis locais** existem só dentro da sua função; **globais** (declaradas em `programa`, fora das funções) são vistas por todas. Prefira locais.
- **Por valor** (padrão): a função recebe uma cópia. **Por referência** (`&`): a função recebe a própria variável e pode alterá-la.
- **Vetores** são declarados como parâmetro com `[]`, acompanhados do tamanho, e são sempre passados por referência.
- No teste de mesa, acompanhe a **pilha de chamadas**: cada chamada tem suas próprias variáveis locais.

---

## Gabarito comentado

**Para pensar.** A saída é `28 3`.

| Passo | Pilha | Comando | x da função do topo | Retorno |
| --- | --- | --- | --- | --- |
| 1 | inicio | `inteiro x = 3` | 3 | |
| 2 | inicio → f | `x = x + 1` | 4 (cópia) | |
| 3 | inicio → f → g | `retorne x + 10` | 4 (cópia da cópia) | 14 |
| 4 | inicio → f | `retorne g(x) * 2` = 14 × 2 | 4 | 28 |
| 5 | inicio | `escreva(f(x), " ", x)` | 3 | |

Três variáveis diferentes se chamam `x`, uma em cada função. O `x = x + 1` dentro de `f` muda a cópia de `f`, não o `x` da `inicio`, que continua 3.

**1.** a) retorna `real`; parâmetros `base` e `altura` por valor; não altera nada. b) sem retorno; sem parâmetros; não altera variáveis de quem chama (só mostra). c) sem retorno; `n` por referência; **altera** a variável passada. d) retorna `logico`; `n` por valor; não altera nada.

**2.** a) A função diz que retorna `inteiro`, mas não tem `retorne`: o Portugol Studio recusa. Correção: `retorne n * n`. b) Falta um argumento: `area` espera dois. c) O `escreva` vem depois do `retorne` e nunca executaria: trecho inalcançável, erro.

**3.** `8`. A variável `total` é global; cada chamada de `somar` a altera.

**4.** `Dentro de comerPorReferencia: 7`, depois `Dentro de comerPorReferencia: 4` e, no fim, o pote com `4 biscoitos`. Cada chamada come 3 biscoitos do mesmo pote.

**5.**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro c = 0; c <= 40; c += 5)
		{
			escreva(c, " °C = ", celsiusParaFahrenheit(c), " °F\n")
		}
	}

	funcao real celsiusParaFahrenheit(real c)
	{
		retorne c * 9 / 5 + 32
	}
}
```

Comentário: o `c` do `para` é `inteiro`, e o parâmetro é `real`: o Portugol Studio converte na chamada (com aviso). A primeira linha é `0 °C = 32.0 °F`; a última, `40 °C = 104.0 °F`.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		para (inteiro n = 1; n <= 50; n++)
		{
			se (ehPrimo(n))
			{
				escreva(n, " ")
			}
		}
		escreva("\n")
	}

	funcao logico ehPrimo(inteiro n)
	{
		se (n < 2)
		{
			retorne falso
		}
		para (inteiro d = 2; d * d <= n; d++)
		{
			se (n % d == 0)
			{
				retorne falso
			}
		}
		retorne verdadeiro
	}
}
```

Comentário: o `retorne` dentro do laço encerra a função assim que um divisor é encontrado: não há por que continuar procurando. Se o laço terminar sem encontrar nenhum, chega-se ao `retorne verdadeiro`.

**7.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia frase, melhor
		inteiro maiorQtd, qtd

		maiorQtd = -1
		melhor = ""
		para (inteiro i = 1; i <= 3; i++)
		{
			escreva("Frase ", i, ": ")
			leia(frase)
			qtd = contarVogais(frase)
			se (qtd > maiorQtd)
			{
				maiorQtd = qtd
				melhor = frase
			}
		}

		escreva("Mais vogais (", maiorQtd, "): ", melhor, "\n")
	}

	funcao inteiro contarVogais(cadeia frase)
	{
		inteiro vogais = 0
		caracter c
		cadeia f = tx.caixa_baixa(frase)
		para (inteiro i = 0; i < tx.numero_caracteres(f); i++)
		{
			c = tx.obter_caracter(f, i)
			se (c == 'a' ou c == 'e' ou c == 'i' ou c == 'o' ou c == 'u')
			{
				vogais++
			}
		}
		retorne vogais
	}
}
```

**8.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro dia, mes, ano

		dia = lerInteiroEntre(1, 31)
		mes = lerInteiroEntre(1, 12)
		ano = lerInteiroEntre(1900, 2100)

		escreva("Data: ", dia, "/", mes, "/", ano, "\n")
	}

	funcao inteiro lerInteiroEntre(inteiro minimo, inteiro maximo)
	{
		inteiro valor
		faca
		{
			escreva("Valor (", minimo, " a ", maximo, "): ")
			leia(valor)
		}
		enquanto (valor < minimo ou valor > maximo)
		retorne valor
	}
}
```

**9.**

```portugol
programa
{
	funcao inicio()
	{
		real a = 0.0
		real b = 0.0

		lerDuasNotas(a, b)
		escreva("Média: ", media(a, b), "\n")
	}

	funcao lerDuasNotas(real &n1, real &n2)
	{
		escreva("Nota 1: ")
		leia(n1)
		escreva("Nota 2: ")
		leia(n2)
	}

	funcao real media(real a, real b)
	{
		retorne (a + b) / 2
	}
}
```

Comentário: uma função só pode `retorne` **um** valor. Para "devolver" dois, usam-se parâmetros por referência. As variáveis `a` e `b` são inicializadas com 0.0 porque o Portugol Studio não sabe que `lerDuasNotas` vai preenchê-las.

**10.**

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		real notas[4] = {6.0, 8.0, 10.0, 4.0}
		escreva("Desvio médio: ", desvioDaMedia(notas, 4), "\n")
	}

	funcao real mediaDoVetor(real v[], inteiro tamanho)
	{
		real soma = 0.0
		para (inteiro i = 0; i < tamanho; i++)
		{
			soma = soma + v[i]
		}
		retorne soma / tamanho
	}

	funcao real desvioDaMedia(real v[], inteiro tamanho)
	{
		real media = mediaDoVetor(v, tamanho)
		real soma = 0.0
		para (inteiro i = 0; i < tamanho; i++)
		{
			soma = soma + mat.valor_absoluto(v[i] - media)
		}
		retorne soma / tamanho
	}
}
```

Com as notas 6, 8, 10 e 4 (média 7), as distâncias são 1, 1, 3 e 3, e o desvio médio é `2.0`. Comentário: uma função chamando outra função que você escreveu. É assim que programas grandes são construídos: funções pequenas, combinadas.

**11.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro v[8] = {7, 3, 9, 1, 8, 2, 6, 5}

		ordenarVetor(v, 8)

		para (inteiro i = 0; i < 8; i++)
		{
			escreva(v[i], " ")
		}
		escreva("\n")
	}

	funcao ordenarVetor(inteiro v[], inteiro tamanho)
	{
		inteiro posMenor
		para (inteiro i = 0; i < tamanho - 1; i++)
		{
			posMenor = i
			para (inteiro j = i + 1; j < tamanho; j++)
			{
				se (v[j] < v[posMenor])
				{
					posMenor = j
				}
			}
			trocarPosicoes(v, i, posMenor)
		}
	}

	funcao trocarPosicoes(inteiro v[], inteiro i, inteiro j)
	{
		inteiro aux = v[i]
		v[i] = v[j]
		v[j] = aux
	}
}
```

Saída: `1 2 3 5 6 7 8 9`. Comentário: por que não usar a função `trocar(inteiro &a, inteiro &b)` do Problema 3, chamando `trocar(v[i], v[posMenor])`? Porque o Portugol Studio não aceita uma **posição de vetor** num parâmetro por referência: ele responde "Não é possível passar uma expressão constante para o parâmetro". A saída é passar o **vetor inteiro** (que já vai por referência) e os dois índices.

**12.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro opcao
		inteiro quantidade = 0
		real soma = 0.0

		faca
		{
			opcao = mostrarMenuELerOpcao()
			escolha (opcao)
			{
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
		}
		enquanto (opcao != 0)
	}

	funcao inteiro mostrarMenuELerOpcao()
	{
		inteiro opcao
		escreva("1 - Lançar nota\n")
		escreva("2 - Ver média da turma\n")
		escreva("0 - Sair\n")
		escreva("Opção: ")
		leia(opcao)
		retorne opcao
	}

	funcao real lerNotaValida()
	{
		real nota
		faca
		{
			escreva("Nota (0 a 10): ")
			leia(nota)
		}
		enquanto (nota < 0 ou nota > 10)
		retorne nota
	}

	funcao mostrarMedia(real soma, inteiro quantidade)
	{
		se (quantidade > 0)
		{
			escreva("Média da turma: ", soma / quantidade, "\n")
		}
		senao
		{
			escreva("Nenhuma nota lançada ainda.\n")
		}
	}
}
```

Comentário: compare com o Exemplo 10.3. O comportamento é o mesmo, mas a `inicio` agora cabe na tela e se lê como um índice do programa.

**13.**

```portugol
programa
{
	funcao inicio()
	{
		escreva("mmc(12, 18) = ", mmc(12, 18), "\n")
	}

	funcao inteiro mdc(inteiro a, inteiro b)
	{
		inteiro resto
		enquanto (b != 0)
		{
			resto = a % b
			a = b
			b = resto
		}
		retorne a
	}

	funcao inteiro mmc(inteiro a, inteiro b)
	{
		retorne a / mdc(a, b) * b
	}
}
```

Saída: `mmc(12, 18) = 36`. Comentário: a conta foi escrita como `a / mdc(a, b) * b` (dividindo **antes** de multiplicar) para não estourar o limite do `inteiro` com números grandes. Como `a` é divisível pelo MDC, a divisão é exata.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A, B

		leia(A)
		leia(B)

		escreva(mdc(A, B), "\n")
	}

	funcao inteiro mdc(inteiro a, inteiro b)
	{
		inteiro resto
		enquanto (b != 0)
		{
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
programa
{
	funcao inicio()
	{
		inteiro N
		logico achou

		leia(N)

		achou = falso
		para (inteiro p = 2; p + 2 <= N; p++)
		{
			se (ehPrimo(p) e ehPrimo(p + 2))
			{
				escreva(p, " ", p + 2, "\n")
				achou = verdadeiro
			}
		}

		se (nao achou)
		{
			escreva("nenhum\n")
		}
	}

	funcao logico ehPrimo(inteiro n)
	{
		se (n < 2)
		{
			retorne falso
		}
		para (inteiro d = 2; d * d <= n; d++)
		{
			se (n % d == 0)
			{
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

Comentário: com a função `ehPrimo`, a condição do laço principal se lê como a definição do problema: "p é primo **e** p + 2 é primo". No passo 3, o curto-circuito do `e` evita até a segunda chamada.

**Problema 3.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A, B, C

		leia(A)
		leia(B)
		leia(C)

		se (A > B)
		{
			trocar(A, B)
		}
		se (B > C)
		{
			trocar(B, C)
		}
		se (A > B)
		{
			trocar(A, B)
		}

		escreva(A, " ", B, " ", C, "\n")
	}

	funcao trocar(inteiro &x, inteiro &y)
	{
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

Saída: `2 5 9`. Comentário: depois dos passos 2 e 3, o maior número com certeza está em C (ele "afundou" como uma bolha). O passo 4 só precisa acertar A e B. Essa ideia, repetida para vetores maiores, é o algoritmo de ordenação conhecido como **método da bolha** (*bubble sort*).
