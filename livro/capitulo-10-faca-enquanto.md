# Capítulo 10 – A estrutura faca-enquanto: menus e validação

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Escrever** laços com `faca { ... } enquanto (...)`, que executam o bloco pelo menos uma vez.
2. **Explicar** a diferença prática entre `enquanto` e `faca-enquanto` e escolher entre os dois.
3. **Construir** um menu que se repete até o usuário escolher sair.
4. **Validar** a entrada de dados, pedindo de novo enquanto o valor digitado for inválido.

---

## Situação-problema: o menu que não volta e a nota 75

No capítulo 8, o Sistema de Notas ganhou um menu. A professora Helena testou e voltou com duas queixas:

> — Primeira: eu escolho uma opção, o programa faz e **acaba**. Para fazer outra coisa, tenho que executar de novo. Segunda: ontem eu digitei a nota **75** em vez de **7.5**, e o programa aceitou. A média da turma foi parar nas alturas.

A Bia percebeu que as duas queixas têm a mesma cara:

> — Nos dois casos, o programa precisa fazer uma coisa **pelo menos uma vez** (mostrar o menu, pedir a nota) e depois **decidir se repete**: o menu volta se a opção não foi "sair"; a nota é pedida de novo se estiver fora de 0 a 10.

O Caio tentou com o `enquanto` do capítulo 9:

```portugol
programa
{
	funcao inicio()
	{
		real nota

		escreva("Nota (0 a 10): ")
		leia(nota)
		enquanto (nota < 0 ou nota > 10)
		{
			escreva("Nota inválida! Nota (0 a 10): ")
			leia(nota)
		}
		escreva("Nota registrada: ", nota, "\n")
	}
}
```

Funciona, mas o pedido da nota aparece **duas vezes** no código: uma antes do laço e outra dentro. Este capítulo apresenta uma estrutura que evita essa repetição.

---

## 10.1 faca { ... } enquanto (...): executa pelo menos uma vez

```text
faca
{
	comandos que se repetem
}
enquanto (condição)
```

Funciona assim:

1. O programa executa o bloco.
2. **Depois**, testa a condição.
3. Se for **verdadeira**, volta ao passo 1. Se for **falsa**, segue em frente.

```mermaid
flowchart TD
    A[Comandos antes] --> C[bloco do faca]
    C --> B{condição?}
    B -- verdadeiro --> C
    B -- falso --> D[Comandos depois]
```

Compare com o fluxograma do `enquanto` (capítulo 9): lá, o losango vem **antes** do bloco; aqui, vem **depois**. Por isso o bloco do `faca-enquanto` sempre executa **pelo menos uma vez**, mesmo que a condição seja falsa desde o começo.

**Exemplo 10.1 – Validação da nota**

```portugol
programa
{
	funcao inicio()
	{
		real nota

		faca
		{
			escreva("Nota (0 a 10): ")
			leia(nota)
			se (nota < 0 ou nota > 10)
			{
				escreva("Nota inválida! Digite de novo.\n")
			}
		}
		enquanto (nota < 0 ou nota > 10)

		escreva("Nota registrada: ", nota, "\n")
	}
}
```

Com as entradas `75`, `-2` e `7.5`:

```text
Nota (0 a 10): 75
Nota inválida! Digite de novo.
Nota (0 a 10): -2
Nota inválida! Digite de novo.
Nota (0 a 10): 7.5
Nota registrada: 7.5
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `faca` | Marca o início do laço. Não tem condição: o bloco começa a executar direto. |
| `escreva` + `leia(nota)` | O pedido aparece **uma vez só** no código. |
| `se (nota < 0 ou nota > 10)` | Mensagem de erro, só para quem digitou errado. A condição é a mesma do laço. |
| `enquanto (nota < 0 ou nota > 10)` | Depois do bloco: "a nota está fora da faixa? Então repita". Repare que, aqui, o `enquanto` vem **depois** do `}`, e não tem bloco próprio. |
| `escreva("Nota registrada: ", ...)` | Só chega aqui com uma nota entre 0 e 10. |

> **Atenção:** a condição do `faca-enquanto` diz quando **repetir**, e não quando parar. Para validar, escreva a condição do valor **inválido**: "repita enquanto a nota for menor que 0 ou maior que 10". Um erro clássico é escrever a condição do valor válido (`nota >= 0 e nota <= 10`), o que repete justamente quando o usuário acerta.

---

## 10.2 Diferença prática entre enquanto e faca-enquanto

| | `enquanto` | `faca-enquanto` |
| --- | --- | --- |
| Onde fica o teste | **Antes** do bloco | **Depois** do bloco |
| Execuções mínimas | **Zero** | **Uma** |
| Quando usar | Quando pode ser que o bloco não deva executar nenhuma vez (lista vazia, sentinela digitado de cara) | Quando o bloco precisa acontecer pelo menos uma vez (menu, pedido de dado, jogada) |
| Leitura em voz alta | "Enquanto a condição valer, faça isto." | "Faça isto; e repita enquanto a condição valer." |

**Exemplo 10.2 – A mesma condição, resultados diferentes**

```portugol
programa
{
	funcao inicio()
	{
		inteiro x

		x = 10
		enquanto (x < 5)
		{
			escreva("enquanto: ", x, "\n")
			x++
		}

		x = 10
		faca
		{
			escreva("faca-enquanto: ", x, "\n")
			x++
		}
		enquanto (x < 5)
	}
}
```

```text
faca-enquanto: 10
```

A condição `x < 5` é falsa desde o início. O `enquanto` não executa nada. O `faca-enquanto` executa uma vez e só **depois** descobre que não deveria repetir.

> **Dica:** qualquer laço com `faca-enquanto` pode ser reescrito com `enquanto` (geralmente repetindo alguns comandos antes do laço, como no programa do Caio), e vice-versa (com um `se` em volta). Escolha o que deixa o código **mais curto e mais claro** para aquele problema.

---

## 10.3 Repetindo o menu até o usuário escolher sair

O menu é o uso mais típico do `faca-enquanto`: ele precisa aparecer pelo menos uma vez, e só deixa de aparecer quando o usuário escolhe "Sair".

**Exemplo 10.3 – O menu do Sistema de Notas, agora repetindo**

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 7.0
		inteiro opcao, quantidade
		real nota, soma

		quantidade = 0
		soma = 0.0

		faca
		{
			escreva("\n=== SISTEMA DE NOTAS - TURMA 1A ===\n")
			escreva("1 - Lançar nota\n")
			escreva("2 - Ver média da turma\n")
			escreva("0 - Sair\n")
			escreva("Opção: ")
			leia(opcao)

			escolha (opcao)
			{
				caso 1:
					faca
					{
						escreva("Nota (0 a 10): ")
						leia(nota)
					}
					enquanto (nota < 0 ou nota > 10)
					soma = soma + nota
					quantidade++
					escreva("Nota lançada. Total: ", quantidade, " nota(s).\n")
					pare
				caso 2:
					se (quantidade > 0)
					{
						escreva("Média da turma: ", soma / quantidade, "\n")
						se (soma / quantidade >= MEDIA_MINIMA)
						{
							escreva("A turma está acima da média mínima.\n")
						}
					}
					senao
					{
						escreva("Nenhuma nota lançada ainda.\n")
					}
					pare
				caso 0:
					escreva("Até logo, professora!\n")
					pare
				caso contrario:
					escreva("Opção inválida.\n")
			}
		}
		enquanto (opcao != 0)
	}
}
```

Uma sessão com as entradas `1`, `8`, `1`, `75`, `6`, `2`, `0`:

```text

=== SISTEMA DE NOTAS - TURMA 1A ===
1 - Lançar nota
2 - Ver média da turma
0 - Sair
Opção: 1
Nota (0 a 10): 8
Nota lançada. Total: 1 nota(s).

=== SISTEMA DE NOTAS - TURMA 1A ===
...
Opção: 1
Nota (0 a 10): 75
Nota (0 a 10): 6
Nota lançada. Total: 2 nota(s).

=== SISTEMA DE NOTAS - TURMA 1A ===
...
Opção: 2
Média da turma: 7.0
A turma está acima da média mínima.

=== SISTEMA DE NOTAS - TURMA 1A ===
...
Opção: 0
Até logo, professora!
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `quantidade = 0` e `soma = 0.0` | Contador e acumulador, **fora** do laço do menu: as notas lançadas precisam ser lembradas de uma volta para outra. |
| `faca {` (o de fora) | Começa o laço do menu. |
| O bloco de `escreva` + `leia(opcao)` | Mostra o menu a cada volta. O `\n` no começo separa um menu do outro. |
| `escolha (opcao)` | O mesmo `escolha` do capítulo 8, agora **dentro** de um laço. |
| `faca { ... } enquanto (nota < 0 ou nota > 10)` no `caso 1` | Um laço **dentro** de outro: a validação da nota. Só sai dele com uma nota válida. |
| `caso 2` | Usa o que foi acumulado nas voltas anteriores. O `se (quantidade > 0)` evita a divisão por zero. |
| `enquanto (opcao != 0)` | "Repita o menu enquanto a opção não for sair." Com 0, o `caso 0` se despede e o laço termina. |

> **Curiosidade:** quase todo programa interativo que você usa (o caixa eletrônico, a máquina de refrigerante, o menu de um jogo) tem, no fundo, esta mesma estrutura: um laço que mostra opções, lê uma escolha, executa e volta, até o usuário sair. Os programadores chamam isso de **laço principal** (*main loop*).

---

## 10.4 Validando a entrada

**Validar** é conferir se um dado digitado faz sentido **antes** de usá-lo. O padrão é sempre o mesmo:

```text
faca
{
	pedir o dado
	ler o dado
	(opcional) avisar se estiver errado
}
enquanto (dado inválido)
```

Exemplos de condições de dado **inválido**:

| Dado | Condição de inválido |
| --- | --- |
| Nota de 0 a 10 | `nota < 0 ou nota > 10` |
| Idade de aluno | `idade < 5 ou idade > 100` |
| Resposta S ou N | `resposta != 'S' e resposta != 'N'` |
| Quantidade positiva | `quantidade <= 0` |
| Opção do menu de 0 a 3 | `opcao < 0 ou opcao > 3` |

> **Atenção:** repare na linha "Resposta S ou N": a condição de inválido usa **`e`**. A resposta é inválida quando **não é S e também não é N**. Com `ou`, a condição seria sempre verdadeira (qualquer letra é diferente de S **ou** diferente de N), e o laço nunca terminaria. É a lei de De Morgan do capítulo 7: o contrário de `r == 'S' ou r == 'N'` é `r != 'S' e r != 'N'`.

**Exemplo 10.4 – Validando uma resposta S/N**

```portugol
programa
{
	funcao inicio()
	{
		caracter resposta

		faca
		{
			escreva("O aluno entregou o trabalho? (S/N) ")
			leia(resposta)
		}
		enquanto (resposta != 'S' e resposta != 'N')

		se (resposta == 'S')
		{
			escreva("Trabalho registrado.\n")
		}
		senao
		{
			escreva("Pendência registrada.\n")
		}
	}
}
```

Com as entradas `x`, `s` e `S`, a pergunta aparece três vezes (o `s` minúsculo também é recusado, porque `'s'` é diferente de `'S'`) e a saída final é `Trabalho registrado.`

---

## Testes de mesa

### Teste 1 – Usuário que digita duas notas inválidas (Exemplo 10.1)

Entradas: `75`, `-2`, `7.5`.

| Passo | Volta | Comando | nota | nota < 0 ou nota > 10? | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | `escreva` + `leia(nota)` | 75.0 | | `Nota (0 a 10): ` |
| 2 | 1 | `se` dentro do bloco | 75.0 | `F ou V` = V | `Nota inválida! Digite de novo.` |
| 3 | 1 | `enquanto` (teste no fim) | 75.0 | V: repete | |
| 4 | 2 | `escreva` + `leia(nota)` | -2.0 | | `Nota (0 a 10): ` |
| 5 | 2 | `se` dentro do bloco | -2.0 | `V ou F` = V | `Nota inválida! Digite de novo.` |
| 6 | 2 | `enquanto` | -2.0 | V: repete | |
| 7 | 3 | `escreva` + `leia(nota)` | 7.5 | | `Nota (0 a 10): ` |
| 8 | 3 | `se` dentro do bloco | 7.5 | `F ou F` = F | |
| 9 | 3 | `enquanto` | 7.5 | F: sai | |
| 10 | – | `escreva("Nota registrada: ", ...)` | 7.5 | | `Nota registrada: 7.5` |

Três voltas para três entradas: o bloco executou uma vez para cada tentativa, e só a última passou na validação.

### Teste 2 – Menu do Exemplo 10.3, volta a volta

Entradas: `1`, `8`, `1`, `75`, `6`, `2`, `0`.

| Passo | Volta do menu | opcao | Caso | Voltas da validação | soma | quantidade | opcao != 0? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | `caso 1` | 1 (nota 8) | 8.0 | 1 | V: repete |
| 2 | 2 | 1 | `caso 1` | 2 (75 recusado, 6 aceito) | 14.0 | 2 | V: repete |
| 3 | 3 | 2 | `caso 2` | – | 14.0 | 2 | V: repete |
| 4 | 4 | 0 | `caso 0` | – | 14.0 | 2 | F: sai |

No passo 3, a média mostrada é 14.0 / 2 = 7.0. O laço de fora deu 4 voltas; o de dentro deu 1 volta na primeira vez e 2 na segunda.

---

## Erros comuns

**1. Escrever a condição de "válido" em vez da de "repetir".**
`faca { leia(nota) } enquanto (nota >= 0 e nota <= 10)` repete quando a nota é **boa** e sai quando é ruim.
**Como corrigir:** a condição do `faca-enquanto` é a condição para **repetir**: na validação, é a do valor **inválido**.

**2. Usar ou no lugar de e na validação de opções.**
`enquanto (resposta != 'S' ou resposta != 'N')` é sempre verdadeiro: laço infinito.
**Como corrigir:** `resposta != 'S' e resposta != 'N'` (De Morgan).

**3. Colocar ponto e vírgula depois do enquanto.**
Em outras linguagens, `} while (...);` leva `;`. No Portugol Studio, `} enquanto (opcao != 0);` é erro.
**Como corrigir:** apague o `;`.

**4. Esquecer os parênteses da condição.**
`enquanto opcao != 0`.
**Como corrigir:** `enquanto (opcao != 0)`.

**5. Inicializar o acumulador dentro do laço do menu.**
`soma = 0.0` dentro do `faca` zera as notas a cada volta do menu.
**Como corrigir:** inicialize **antes** do `faca`.

**6. Usar faca-enquanto quando o bloco pode não ter que executar.**
Com sentinela, por exemplo: se a professora digitar `-1` logo de cara, um `faca-enquanto` mal escrito processaria o `-1`.
**Como corrigir:** se zero execuções é uma possibilidade real, prefira `enquanto`.

**7. Esquecer a opção de saída no menu.**
Um menu com `enquanto (opcao != 0)` que não mostra "0 - Sair" deixa o usuário preso.
**Como corrigir:** a opção de saída aparece no menu e é tratada num `caso`.

**8. Validar com se em vez de laço.**
`leia(nota)` e depois `se (nota > 10) { leia(nota) }`: se o usuário errar **duas** vezes, o segundo erro passa.
**Como corrigir:** validação é com laço, porque o usuário pode errar quantas vezes quiser.

---

## Para pensar

O programa abaixo deveria somar números digitados até aparecer um 0. Compare com o Problema 1 do capítulo 9, feito com `enquanto`. Ele funciona? O que acontece se o primeiro número digitado for 0? E se a entrada for `5`, `3`, `0`?

```portugol
programa
{
	funcao inicio()
	{
		inteiro n, soma

		soma = 0
		faca
		{
			leia(n)
			soma = soma + n
		}
		enquanto (n != 0)

		escreva(soma, "\n")
	}
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Quantas vezes o bloco é executado?

a) `x = 1` e `faca { x++ } enquanto (x < 5)` b) `x = 10` e `faca { x++ } enquanto (x < 5)` c) `x = 10` e `enquanto (x < 5) { x++ }`

**2.** Escreva a condição de dado **inválido** para:

a) mês de 1 a 12 b) letra do turno `M`, `T` ou `N` c) quantidade de pizzas entre 1 e 20 d) senha com exatamente 4 dígitos (de 1000 a 9999)

**3.** Diga se é melhor usar `enquanto` ou `faca-enquanto`, e por quê:

a) mostrar o menu de um jogo b) somar as compras de um cliente, que pode não ter comprado nada c) pedir a idade até ela ser válida d) ler médias até o sentinela -1

**4.** O que está errado neste trecho? `faca { leia(opcao) } enquanto (opcao < 0 ou opcao > 3);`

### Aplicação

**5.** Faça um programa que peça a idade de um aluno e repita a pergunta enquanto a idade estiver fora do intervalo de 5 a 100. No fim, mostre a idade aceita.

**6.** Faça um programa com menu repetido: 1 – somar dois números, 2 – multiplicar dois números, 0 – sair. Cada operação lê os dois números e mostra o resultado.

**7.** Faça um jogo de adivinhação: o número secreto é 42 (fixo no código). O usuário tenta até acertar; a cada erro, o programa diz `Mais alto` ou `Mais baixo`. No fim, mostre em quantas tentativas ele acertou.

**8.** Faça um programa que leia o número de alunos de uma turma (validado entre 1 e 50) e, em seguida, leia a nota de cada aluno (cada nota validada entre 0 e 10). Mostre a média da turma.

**9.** Faça um programa que pergunte `Deseja calcular outra média? (S/N)` ao final de cada cálculo de média de duas notas e só pare quando o usuário responder `N`. Aceite também `s` e `n` minúsculos.

### Desafio

**10.** Reescreva o Exemplo 10.1 usando apenas `enquanto` (sem `faca`), sem repetir o `escreva` do pedido da nota. Dica: use uma flag `logico notaValida` que começa falsa.

**11.** O Caio fez a validação da resposta abaixo e o programa nunca termina, qualquer que seja a letra digitada. Faça a tabela-verdade da condição para as entradas `S`, `N` e `X` e corrija.

```portugol infinito
programa
{
	funcao inicio()
	{
		caracter r = 'S'
		faca
		{
			escreva("Continuar? (S/N) ")
		}
		enquanto (r != 'S' ou r != 'N')
	}
}
```

**12.** Faça um programa de "caixa da cantina" com menu: 1 – registrar venda (lê o valor, validado como maior que 0), 2 – ver total e número de vendas, 3 – desfazer a última venda, 0 – fechar o caixa (mostra o resumo final). Pense: que informação você precisa guardar para conseguir desfazer **a última** venda?

**13.** Um número é **palíndromo** quando se lê igual de trás para frente (121, 4554, 7). Faça um programa que leia um inteiro positivo (validado) e diga se ele é palíndromo. Dica: monte o número invertido com o truque `n % 10` e `n / 10` do capítulo 9 e compare com o original.

---

## Problemas estilo olimpíada

### Problema 1 – Senha do cofre

O cofre da secretaria tem uma senha numérica. O Caio esqueceu a senha e foi testando os números que lembrava, um por um, até o cofre abrir.

- **Tarefa:** dizer em qual tentativa o cofre abriu.
- **Entrada:** a primeira linha contém o inteiro S, a senha correta. Cada linha seguinte contém um inteiro T, uma tentativa, na ordem em que foram feitas. É garantido que alguma tentativa é igual a S. Depois dela, não há mais linhas.
- **Saída:** uma linha com o número da tentativa em que o cofre abriu.
- **Restrições:** 1000 ≤ S, T ≤ 9999; no máximo 1000 tentativas.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `1234`<br>`1111`<br>`4321`<br>`1234` | `3` |
| 2 | `2026`<br>`2026` | `1` |

### Problema 2 – Caixa eletrônico

O caixa eletrônico da escola tem cédulas de 100, 50, 20, 10 e 5 reais, em quantidade suficiente. Para economizar cédulas, ele sempre entrega o saque com a **menor quantidade possível** de cédulas.

- **Tarefa:** dizer quantas cédulas o caixa entrega para um saque.
- **Entrada:** uma linha com o inteiro V, o valor do saque.
- **Saída:** uma linha com a quantidade de cédulas.
- **Restrições:** 5 ≤ V ≤ 10000; V é múltiplo de 5.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `185` | `5` |
| 2 | `40` | `2` |
| 3 | `5` | `1` |
| 4 | `300` | `3` |

> **Dica:** a cada passo, entregue a **maior** cédula que não passa do valor que ainda falta. Para 185: 100 (faltam 85), 50 (faltam 35), 20 (faltam 15), 10 (faltam 5), 5 (falta 0). Com estas cédulas, essa estratégia sempre dá o menor número possível.

---

## Resumo do capítulo

- `faca { ... } enquanto (condição)` executa o bloco e **depois** testa: o bloco roda **pelo menos uma vez**.
- `enquanto` testa **antes** (zero ou mais execuções); `faca-enquanto` testa **depois** (uma ou mais).
- No Portugol Studio, não há `;` depois do `enquanto (...)` do `faca-enquanto`.
- O **menu repetido** é o uso clássico: `faca { mostrar, ler, escolha } enquanto (opcao != SAIR)`.
- **Validar** é pedir de novo enquanto o dado for inválido. A condição do laço é a do valor **inválido**.
- Para "diferente de A e diferente de B", use **`e`**: com `ou`, a condição é sempre verdadeira.
- Contadores e acumuladores de um menu ficam **fora** do laço, para serem lembrados entre as voltas.

---

## Gabarito comentado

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
