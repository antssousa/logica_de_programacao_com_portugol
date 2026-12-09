# Capítulo 8 – Escolha/caso: menus e opções

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Reconhecer** quando uma cadeia de `senao se` pode ser trocada por `escolha`.
2. **Escrever** a estrutura `escolha` com `caso`, `pare` e `caso contrario`.
3. **Usar** o `escolha` com valores `inteiro` e `caracter`.
4. **Explicar**, com um teste de mesa, o que acontece quando se esquece o `pare`.
5. **Construir** um menu de opções para o usuário.

---

## Situação-problema: o sistema ganha um menu

O Sistema de Notas da Turma 1A já faz bastante coisa: lê as notas, calcula a média, diz a situação do aluno. Mas cada tarefa está num programa separado, e a professora Helena precisa lembrar qual abrir.

> — Eu queria abrir **um** programa só, e ele me perguntar o que eu quero fazer — pediu ela. — Tipo o menu do caixa eletrônico.

A Bia rabiscou a tela no caderno:

```text
=== SISTEMA DE NOTAS - TURMA 1A ===
1 - Lançar notas
2 - Ver situação
3 - Ver média mínima
0 - Sair
Opção:
```

O Caio já tinha a resposta pronta, com o que aprendeu no capítulo 7:

```text
se (opcao == 1) { ... }
senao se (opcao == 2) { ... }
senao se (opcao == 3) { ... }
senao se (opcao == 0) { ... }
senao { ... }
```

> — Funciona — disse a professora. — Mas olhe quantas vezes você escreveu `opcao ==`. Quando a pergunta é sempre "qual é o valor desta variável?", existe uma estrutura feita sob medida para isso.

---

## 8.1 Quando trocar vários senao se por escolha

Compare as perguntas destas duas cadeias:

| Cadeia A | Cadeia B |
| --- | --- |
| `se (media >= 7)` | `se (opcao == 1)` |
| `senao se (media >= 5)` | `senao se (opcao == 2)` |
| `senao se (frequencia < 75)` | `senao se (opcao == 3)` |

Na cadeia A, cada pergunta é diferente: compara faixas, usa variáveis diferentes. Na cadeia B, **todas** as perguntas têm a mesma forma: "a variável `opcao` é **igual** a este valor?". Esse é o caso para o **`escolha`**:

- Uma **única** variável (ou expressão) é examinada.
- Ela é comparada **por igualdade** com valores fixos.
- Cada valor leva a um caminho diferente.

Quando a pergunta envolve faixas (`>=`, `<`), várias variáveis, ou `e`/`ou`, continue usando `se ... senao se`.

---

## 8.2 caso, pare e caso contrario

A forma geral é:

```text
escolha (variável)
{
	caso valor1:
		comandos
		pare
	caso valor2:
		comandos
		pare
	caso contrario:
		comandos
}
```

| Parte | Papel |
| --- | --- |
| `escolha (opcao)` | Diz qual valor será examinado. Os parênteses são obrigatórios. |
| `caso 1:` | "Se o valor for 1, comece a executar a partir daqui." Repare nos **dois-pontos** depois do valor. |
| `pare` | "Saia do `escolha` agora." Sem ele, o programa continua executando os casos de baixo (seção 8.5). |
| `caso contrario:` | Executado quando o valor não é igual a nenhum dos casos. É opcional e, por convenção, vem por último. |

```mermaid
flowchart TD
    A[opcao] --> B{valor de opcao}
    B -- 1 --> C[Lançar notas]
    B -- 2 --> D[Ver situação]
    B -- 3 --> E[Ver média mínima]
    B -- 0 --> F[Sair]
    B -- outro --> G[Opção inválida]
    C --> H[Fim]
    D --> H
    E --> H
    F --> H
    G --> H
```

> **Dica:** o losango do fluxograma deixou de ter só duas saídas (verdadeiro/falso). O `escolha` é uma decisão de **várias saídas**, uma para cada valor.

---

## 8.3 escolha com inteiro e com caracter

**Exemplo 8.1 – O menu do Sistema de Notas**

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 7.0
		inteiro opcao
		real nota1, nota2, media

		escreva("=== SISTEMA DE NOTAS - TURMA 1A ===\n")
		escreva("1 - Lançar notas\n")
		escreva("2 - Ver situação\n")
		escreva("3 - Ver média mínima\n")
		escreva("0 - Sair\n")
		escreva("Opção: ")
		leia(opcao)

		escolha (opcao)
		{
			caso 1:
				escreva("Nota 1: ")
				leia(nota1)
				escreva("Nota 2: ")
				leia(nota2)
				media = (nota1 + nota2) / 2
				escreva("Média calculada: ", media, "\n")
				pare
			caso 2:
				escreva("Média do aluno: ")
				leia(media)
				se (media >= MEDIA_MINIMA)
				{
					escreva("Aprovado\n")
				}
				senao
				{
					escreva("Não aprovado\n")
				}
				pare
			caso 3:
				escreva("A média mínima é ", MEDIA_MINIMA, "\n")
				pare
			caso 0:
				escreva("Até logo, professora!\n")
				pare
			caso contrario:
				escreva("Opção inválida.\n")
		}
	}
}
```

Com a opção `3`:

```text
=== SISTEMA DE NOTAS - TURMA 1A ===
1 - Lançar notas
2 - Ver situação
3 - Ver média mínima
0 - Sair
Opção: 3
A média mínima é 7.0
```

Com a opção `7`:

```text
...
Opção: 7
Opção inválida.
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| Os `escreva` do início | Desenham o menu. |
| `leia(opcao)` | O usuário digita o número da opção. |
| `escolha (opcao)` | Examina o valor digitado. |
| `caso 1:` ... `pare` | Um caso pode ter **vários comandos**: leituras, contas, saídas. Não precisa de chaves; o bloco vai do `caso` até o `pare`. |
| `caso 2:` | Dentro de um caso pode haver um `se ... senao` (ou qualquer outro comando). |
| `caso 0:` | Sair. Por enquanto, o programa termina de qualquer jeito depois de uma opção. |
| `caso contrario:` | Pega qualquer número que não seja 0, 1, 2 ou 3. Como é o último, não precisa de `pare`. |

> **Curiosidade:** o menu ainda tem um defeito: ele executa **uma** opção e o programa acaba. Um menu de verdade volta a aparecer até o usuário escolher "Sair". Para isso, falta a **repetição**, assunto dos capítulos 9 e 10. Lá, este mesmo menu vai ganhar vida.

**Exemplo 8.2 – Sabores de sorvete com caracter**

A sorveteria da festa junina tem quatro sabores, identificados por uma letra:

```portugol
programa
{
	funcao inicio()
	{
		caracter sabor

		escreva("Sabor (C = chocolate, M = morango, A = açaí, L = limão): ")
		leia(sabor)

		escolha (sabor)
		{
			caso 'C':
			caso 'c':
				escreva("Chocolate: R$ 6.00\n")
				pare
			caso 'M':
			caso 'm':
				escreva("Morango: R$ 5.50\n")
				pare
			caso 'A':
			caso 'a':
				escreva("Açaí: R$ 8.00\n")
				pare
			caso 'L':
			caso 'l':
				escreva("Limão: R$ 4.50\n")
				pare
			caso contrario:
				escreva("Sabor indisponível.\n")
		}
	}
}
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `caracter sabor` | O `escolha` funciona com `caracter`. Os valores dos casos ficam entre **aspas simples**. |
| `caso 'C':` seguido de `caso 'c':` | Dois casos **empilhados**, sem comandos entre eles: se o valor for `'C'`, o programa começa ali, não encontra `pare` e "desce" para o `caso 'c'`, executando os comandos dele. Assim, maiúscula e minúscula levam ao mesmo resultado. |
| `pare` | Só depois dos comandos do sabor. |

> **Atenção:** o `escolha` do Portugol Studio só aceita valores dos tipos **`inteiro`** e **`caracter`**. Com `real` ou `cadeia`, aparece o erro "Tipos incompatíveis! O comando escolha espera uma expressão do tipo inteiro ou caracter". Para comparar cadeias, use `se ... senao se` com `==`.

### Regras dos valores de caso

- Cada `caso` tem **um** valor. `caso 1, 2:` não funciona; para dois valores levarem ao mesmo lugar, empilhe os casos, como no Exemplo 8.2.
- Dois casos com o **mesmo** valor (dois `caso 1:`) são erro de compilação.
- O valor do caso precisa ser do mesmo tipo da variável examinada: `caso '1':` (caracter) não combina com `escolha` de um `inteiro`.

---

## 8.4 Construindo um menu de opções

Um bom menu segue quatro regras:

1. **Mostra todas as opções** antes de pedir a escolha, com números ou letras fáceis de digitar.
2. **Diz claramente o que digitar** (`Opção:`).
3. **Trata a opção inválida** com `caso contrario`. Usuários digitam coisas inesperadas.
4. **Deixa uma opção de saída** (normalmente o `0`), mesmo que hoje o programa acabe sozinho: quando o menu repetir, ela será indispensável.

**Exemplo 8.3 – Conversor de unidades com menu**

```portugol
programa
{
	funcao inicio()
	{
		inteiro opcao
		real valor

		escreva("1 - Metros para centímetros\n")
		escreva("2 - Quilos para gramas\n")
		escreva("3 - Horas para minutos\n")
		escreva("Opção: ")
		leia(opcao)

		escolha (opcao)
		{
			caso 1:
				escreva("Metros: ")
				leia(valor)
				escreva(valor, " m = ", valor * 100, " cm\n")
				pare
			caso 2:
				escreva("Quilos: ")
				leia(valor)
				escreva(valor, " kg = ", valor * 1000, " g\n")
				pare
			caso 3:
				escreva("Horas: ")
				leia(valor)
				escreva(valor, " h = ", valor * 60, " min\n")
				pare
			caso contrario:
				escreva("Opção inválida.\n")
		}
	}
}
```

Com a opção `2` e o valor `1.5`, a saída é `1.5 kg = 1500.0 g`.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `leia(opcao)` | Primeira leitura: qual conversão. |
| `leia(valor)` dentro de cada caso | A segunda leitura só acontece **depois** de saber a opção, porque a pergunta muda ("Metros:", "Quilos:", "Horas:"). |
| `valor * 100` | A conta é feita direto dentro do `escreva`. |
| `caso contrario` | Se a opção for inválida, o programa nem pede o valor. |

> **Dica:** uma variação comum é ler o valor **antes** do `escolha` e, dentro dos casos, só fazer a conta. Funciona quando a pergunta é a mesma para todas as opções.

---

## Testes de mesa

### Teste 1 – O que acontece quando se esquece o pare

O Caio escreveu um programa que mostra o prêmio de cada colocação na gincana, mas esqueceu dois `pare`:

```portugol
programa
{
	funcao inicio()
	{
		inteiro lugar

		leia(lugar)

		escolha (lugar)
		{
			caso 1:
				escreva("Medalha de ouro\n")
			caso 2:
				escreva("Medalha de prata\n")
			caso 3:
				escreva("Medalha de bronze\n")
				pare
			caso contrario:
				escreva("Certificado de participação\n")
		}
	}
}
```

Execução com `lugar = 1`:

| Passo | Comando | lugar | Saída |
| --- | --- | --- | --- |
| 1 | `leia(lugar)` | 1 | |
| 2 | `escolha (lugar)`: vai para `caso 1:` | 1 | |
| 3 | `escreva("Medalha de ouro\n")` | 1 | `Medalha de ouro` |
| 4 | (sem `pare`: continua no `caso 2`) | 1 | |
| 5 | `escreva("Medalha de prata\n")` | 1 | `Medalha de prata` |
| 6 | (sem `pare`: continua no `caso 3`) | 1 | |
| 7 | `escreva("Medalha de bronze\n")` | 1 | `Medalha de bronze` |
| 8 | `pare`: sai do `escolha` | 1 | |

O campeão recebeu as três medalhas. Repare: o `caso` só indica **onde começar**. Depois de entrar, o programa segue linha a linha até encontrar um `pare` ou o fim do `escolha`. Os valores dos outros casos **não são testados** no caminho.

Execuções com os outros valores:

| Execução | lugar | Começa em | Para em | Saída |
| --- | --- | --- | --- | --- |
| A | 1 | `caso 1` | `pare` do caso 3 | ouro, prata, bronze |
| B | 2 | `caso 2` | `pare` do caso 3 | prata, bronze |
| C | 3 | `caso 3` | `pare` do caso 3 | bronze |
| D | 8 | `caso contrario` | fim do `escolha` | certificado |

Só os casos 3 e "contrário" funcionam. A correção é colocar `pare` no fim dos casos 1 e 2.

### Teste 2 – O menu do Exemplo 8.1 com três usuários

| Passo | Entrada | opcao | Caso executado | Leituras extras | Saída principal |
| --- | --- | --- | --- | --- | --- |
| 1 | `1`, `6.0`, `9.0` | 1 | `caso 1` | nota1 = 6.0, nota2 = 9.0 | `Média calculada: 7.5` |
| 2 | `2`, `6.5` | 2 | `caso 2` (no `se`: 6.5 >= 7 é falso) | media = 6.5 | `Não aprovado` |
| 3 | `9` | 9 | `caso contrario` | nenhuma | `Opção inválida.` |

Na linha 2, o teste de mesa entra em dois níveis: o `escolha` decide o caso, e, dentro dele, o `se` decide o resultado.

---

## Erros comuns

**1. Esquecer o pare.**
O programa "vaza" para os casos de baixo (Teste 1).
**Como corrigir:** termine cada caso com `pare`, menos o último. Quando você **quiser** que dois valores levem ao mesmo comando, empilhe os casos sem comandos entre eles, e deixe isso visível.

**2. Esquecer os dois-pontos.**
`caso 1` em vez de `caso 1:`.
**Como corrigir:** o Portugol Studio avisa "O caracter ':' é necessário após o caso".

**3. Usar escolha com real ou cadeia.**
`escolha (media)` ou `escolha (nome)`.
**Como corrigir:** o `escolha` só aceita `inteiro` e `caracter`. Para faixas de média ou para nomes, use `se ... senao se`.

**4. Tentar usar faixas ou condições no caso.**
`caso >= 7:` ou `caso media > 5:`.
**Como corrigir:** o `caso` compara por igualdade com um valor. Faixas são trabalho para `se ... senao se`.

**5. Listar vários valores num caso.**
`caso 1, 2:`.
**Como corrigir:** empilhe: `caso 1:` em uma linha e `caso 2:` na seguinte, com os comandos depois do último.

**6. Misturar aspas no caracter.**
`caso "S":` (aspas duplas são de cadeia) ou `caso S:` (sem aspas, o Portugol Studio procura uma variável chamada `S`).
**Como corrigir:** `caso 'S':`.

**7. Esquecer o caso contrario.**
O usuário digita uma opção que não existe e o programa simplesmente não faz nada, sem explicação.
**Como corrigir:** sempre trate a opção inválida.

**8. Repetir o mesmo valor em dois casos.**
Dois `caso 2:` no mesmo `escolha`. O Portugol Studio recusa o programa com uma mensagem confusa sobre "duplicate case label".
**Como corrigir:** cada valor só pode aparecer em um caso.

---

## Para pensar

Sem executar, diga o que aparece na tela quando o usuário digita `2`. E quando digita `4`?

```portugol
programa
{
	funcao inicio()
	{
		inteiro n, pontos

		leia(n)
		pontos = 0

		escolha (n)
		{
			caso 1:
				pontos = pontos + 10
			caso 2:
				pontos = pontos + 20
			caso 3:
				pontos = pontos + 30
				pare
			caso 4:
				pontos = pontos + 40
			caso contrario:
				pontos = pontos + 1
		}

		escreva(pontos, "\n")
	}
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Responda com suas palavras:

a) Para que serve o `pare`? b) Quando o `caso contrario` é executado? c) Com quais tipos de variável o `escolha` funciona no Portugol Studio?

**2.** Para cada situação, diga se é melhor usar `escolha` ou `se ... senao se`, e por quê:

a) mostrar o nome do mês a partir do número (1 a 12) b) classificar a temperatura em frio, agradável ou quente c) mostrar o preço do lanche a partir do código `'X'`, `'Y'` ou `'Z'` d) dizer se o aluno está aprovado com média e frequência

**3.** Reescreva com `escolha`:

```portugol
programa
{
	funcao inicio()
	{
		inteiro turma
		leia(turma)
		se (turma == 1)
		{
			escreva("Turma 1A\n")
		}
		senao se (turma == 2)
		{
			escreva("Turma 1B\n")
		}
		senao
		{
			escreva("Turma não encontrada\n")
		}
	}
}
```

**4.** No programa de medalhas do Teste 1 (com os `pare` faltando), o que aparece para `lugar = 2`? E para `lugar = 0`?

### Aplicação

**5.** Faça um programa que leia um número de 1 a 12 e mostre o nome do mês correspondente, ou `Mês inválido`.

**6.** O refeitório serve um prato diferente a cada dia útil: 2 = arroz com feijão e frango, 3 = macarronada, 4 = feijoada, 5 = peixe, 6 = sopa. Faça um programa que leia o número do dia e mostre o prato. Para 1 (domingo) e 7 (sábado), mostre `Refeitório fechado`, usando casos empilhados.

**7.** Faça um programa que leia o turno de um aluno (`M`, `T` ou `N`, maiúscula ou minúscula) e mostre o horário de entrada: manhã 7:00, tarde 13:00, noite 18:30.

**8.** Faça um programa com o menu: 1 – área do quadrado, 2 – área do retângulo, 3 – área do triângulo. Depois da opção, leia as medidas necessárias para aquela figura e mostre a área.

**9.** Faça um programa que leia a nota de 0 a 10 **inteira** de um aluno e mostre o conceito com `escolha`: 10 e 9 = `A`; 8 e 7 = `B`; 6 e 5 = `C`; de 0 a 4 = `D`; outro valor = `Nota inválida`.

### Desafio

**10.** A Bia quer um "dado de RPG": o usuário digita uma letra (`a`, `b`, `c` ou `d`) e o programa mostra o número de faces correspondente (4, 6, 8 ou 20). Em seguida, o usuário digita o resultado que tirou, e o programa diz se o valor é possível naquele dado (entre 1 e o número de faces). Use `escolha` para descobrir as faces e `se` para a validação.

**11.** Explique por que o `escolha` não é uma boa escolha para o Problema 3 do capítulo 7 (desempate do campeonato), mas é ótima para o Problema 1 deste capítulo (calculadora de bolso).

**12.** O Caio quis aproveitar o "vazamento" do `escolha` de propósito. Ele quer um programa que, dado o número do mês (1 a 12), mostre **quantos meses faltam** para acabar o ano, escrevendo um `*` para cada um. Complete e corrija o programa abaixo, explique por que o vazamento ajuda aqui e mostre o teste de mesa para o mês 10.

```portugol
programa
{
	funcao inicio()
	{
		inteiro mes
		leia(mes)
		escolha (mes)
		{
			caso 10:
				escreva("*")
			caso 11:
				escreva("*")
			caso 12:
				escreva("\n")
		}
	}
}
```

**13.** Faça um programa de "pedra, papel e tesoura" para dois jogadores: cada um digita uma letra (`R` = pedra, `P` = papel, `T` = tesoura) e o programa diz quem venceu ou se empatou. Use `escolha` para a jogada do primeiro jogador e `se` dentro de cada caso para a do segundo.

---

## Problemas estilo olimpíada

### Problema 1 – Calculadora de bolso

A calculadora do Caio quebrou na véspera da prova, e ele resolveu programar uma. Ela trabalha só com números inteiros: a divisão dá o **quociente inteiro**.

- **Tarefa:** calcular o resultado de uma operação entre dois inteiros.
- **Entrada:** três linhas. A primeira contém o inteiro A. A segunda contém um caractere: `+`, `-`, `*` ou `/`. A terceira contém o inteiro B.
- **Saída:** uma linha com o resultado da operação. Se a operação for `/` e B for 0, a saída deve ser `erro`.
- **Restrições:** −1000 ≤ A, B ≤ 1000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `7`<br>`+`<br>`5` | `12` |
| 2 | `7`<br>`/`<br>`2` | `3` |
| 3 | `8`<br>`/`<br>`0` | `erro` |
| 4 | `-6`<br>`*`<br>`4` | `-24` |

### Problema 2 – Dia da semana

O calendário da secretaria numera os dias da semana de 1 a 7, começando no domingo. A professora Helena quer que o sistema mostre o nome do dia.

- **Tarefa:** converter o número do dia no nome do dia.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha com o nome do dia em letras minúsculas e sem acento (`domingo`, `segunda`, `terca`, `quarta`, `quinta`, `sexta`, `sabado`), ou `invalido` se N não estiver entre 1 e 7.
- **Restrições:** −100 ≤ N ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `1` | `domingo` |
| 2 | `4` | `quarta` |
| 3 | `7` | `sabado` |
| 4 | `0` | `invalido` |

---

## Resumo do capítulo

- O `escolha` examina **um** valor e o compara por **igualdade** com vários casos. É a alternativa ao `senao se` quando todas as perguntas são "a variável é igual a X?".
- Forma: `escolha (variável) { caso valor: comandos pare ... caso contrario: comandos }`.
- O `caso` indica **onde começar**; o `pare` indica **onde sair**. Sem `pare`, a execução "vaza" para os casos de baixo.
- Casos **empilhados** (sem comandos entre eles) levam vários valores ao mesmo bloco.
- O `caso contrario` trata os valores que não estão em nenhum caso: use-o para avisar sobre opção inválida.
- No Portugol Studio, o `escolha` aceita só **`inteiro`** e **`caracter`**. Faixas, reais, cadeias e condições com `e`/`ou` continuam com `se`.
- Um menu mostra as opções, lê a escolha, trata a opção inválida e tem uma opção de saída. Ele só vai repetir quando você aprender as estruturas de repetição.

---

## Gabarito comentado

**Para pensar.** Com `2`, a saída é `50`. Com `4`, a saída é `41`.

| Execução | n | Começa em | Comandos executados | Para em | pontos | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | `caso 2` | `+ 20`, `+ 30` | `pare` do caso 3 | 50 | `50` |
| 2 | 4 | `caso 4` | `+ 40`, `+ 1` | fim do `escolha` | 41 | `41` |

Na execução 2, o `caso 4` não tem `pare`, e o programa desce até o `caso contrario`, mesmo o valor sendo 4. Lembre: o `caso contrario` não "testa" nada; ele é só mais um ponto de entrada, e quem já está dentro passa por ele.

**1.** a) Faz o programa sair do `escolha`, sem executar os casos de baixo. b) Quando o valor examinado não é igual a nenhum dos casos (ou quando o programa "vaza" de um caso sem `pare` até ele). c) `inteiro` e `caracter`.

**2.** a) `escolha`: um valor comparado por igualdade com 12 números. b) `se ... senao se`: são faixas de valores. c) `escolha`: um `caracter` comparado com valores fixos. d) `se`: há duas variáveis e comparações com `>=`.

**3.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro turma
		leia(turma)
		escolha (turma)
		{
			caso 1:
				escreva("Turma 1A\n")
				pare
			caso 2:
				escreva("Turma 1B\n")
				pare
			caso contrario:
				escreva("Turma não encontrada\n")
		}
	}
}
```

**4.** Com `lugar = 2`: `Medalha de prata` e `Medalha de bronze`. Com `lugar = 0`: `Certificado de participação`.

**5.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro mes

		escreva("Número do mês: ")
		leia(mes)

		escolha (mes)
		{
			caso 1:
				escreva("Janeiro\n")
				pare
			caso 2:
				escreva("Fevereiro\n")
				pare
			caso 3:
				escreva("Março\n")
				pare
			caso 4:
				escreva("Abril\n")
				pare
			caso 5:
				escreva("Maio\n")
				pare
			caso 6:
				escreva("Junho\n")
				pare
			caso 7:
				escreva("Julho\n")
				pare
			caso 8:
				escreva("Agosto\n")
				pare
			caso 9:
				escreva("Setembro\n")
				pare
			caso 10:
				escreva("Outubro\n")
				pare
			caso 11:
				escreva("Novembro\n")
				pare
			caso 12:
				escreva("Dezembro\n")
				pare
			caso contrario:
				escreva("Mês inválido\n")
		}
	}
}
```

Comentário: é longo, mas cada linha é óbvia. Quando você aprender vetores (capítulo 12), dá para guardar os 12 nomes numa lista e trocar tudo isso por uma linha.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro dia

		escreva("Dia (1 = domingo ... 7 = sábado): ")
		leia(dia)

		escolha (dia)
		{
			caso 1:
			caso 7:
				escreva("Refeitório fechado\n")
				pare
			caso 2:
				escreva("Arroz com feijão e frango\n")
				pare
			caso 3:
				escreva("Macarronada\n")
				pare
			caso 4:
				escreva("Feijoada\n")
				pare
			caso 5:
				escreva("Peixe\n")
				pare
			caso 6:
				escreva("Sopa\n")
				pare
			caso contrario:
				escreva("Dia inválido\n")
		}
	}
}
```

**7.**

```portugol
programa
{
	funcao inicio()
	{
		caracter turno

		escreva("Turno (M/T/N): ")
		leia(turno)

		escolha (turno)
		{
			caso 'M':
			caso 'm':
				escreva("Entrada às 7:00\n")
				pare
			caso 'T':
			caso 't':
				escreva("Entrada às 13:00\n")
				pare
			caso 'N':
			caso 'n':
				escreva("Entrada às 18:30\n")
				pare
			caso contrario:
				escreva("Turno inválido\n")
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
		inteiro opcao
		real lado, base, altura

		escreva("1 - Quadrado\n")
		escreva("2 - Retângulo\n")
		escreva("3 - Triângulo\n")
		escreva("Opção: ")
		leia(opcao)

		escolha (opcao)
		{
			caso 1:
				escreva("Lado: ")
				leia(lado)
				escreva("Área: ", lado * lado, "\n")
				pare
			caso 2:
				escreva("Base: ")
				leia(base)
				escreva("Altura: ")
				leia(altura)
				escreva("Área: ", base * altura, "\n")
				pare
			caso 3:
				escreva("Base: ")
				leia(base)
				escreva("Altura: ")
				leia(altura)
				escreva("Área: ", base * altura / 2, "\n")
				pare
			caso contrario:
				escreva("Opção inválida\n")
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
		inteiro nota

		escreva("Nota (0 a 10): ")
		leia(nota)

		escolha (nota)
		{
			caso 10:
			caso 9:
				escreva("A\n")
				pare
			caso 8:
			caso 7:
				escreva("B\n")
				pare
			caso 6:
			caso 5:
				escreva("C\n")
				pare
			caso 4:
			caso 3:
			caso 2:
			caso 1:
			caso 0:
				escreva("D\n")
				pare
			caso contrario:
				escreva("Nota inválida\n")
		}
	}
}
```

Comentário: funciona porque as notas são inteiras e poucas. Com notas reais (7.5), seria impossível listar todos os valores, e o `se ... senao se` do capítulo 7 volta a ser a ferramenta certa.

**10.**

```portugol
programa
{
	funcao inicio()
	{
		caracter dado
		inteiro faces, resultado

		escreva("Dado (a = d4, b = d6, c = d8, d = d20): ")
		leia(dado)

		faces = 0
		escolha (dado)
		{
			caso 'a':
				faces = 4
				pare
			caso 'b':
				faces = 6
				pare
			caso 'c':
				faces = 8
				pare
			caso 'd':
				faces = 20
				pare
			caso contrario:
				escreva("Dado desconhecido\n")
		}

		se (faces != 0)
		{
			escreva("Dado de ", faces, " faces. Resultado: ")
			leia(resultado)
			se (resultado >= 1 e resultado <= faces)
			{
				escreva("Valor possível\n")
			}
			senao
			{
				escreva("Valor impossível neste dado\n")
			}
		}
	}
}
```

Comentário: `faces = 0` antes do `escolha` funciona como um aviso: se continuar 0, o dado era desconhecido, e o programa não pede o resultado.

**11.** No desempate, as perguntas comparam **duas variáveis** entre si (`P1 > P2`, `S1 > S2`) e usam `>`: não há um único valor sendo comparado por igualdade com constantes. Já no Problema 1 deste capítulo, há um único valor (o operador) comparado com quatro caracteres fixos, que é exatamente o que o `escolha` faz.

**12.** A ideia: entrar no caso do mês e "vazar" até o fim, escrevendo um `*` em cada caso pelo caminho. O programa do Caio só tem os casos de 10 a 12. Faltam os casos de 1 a 9, e o `caso 12` precisa também escrever o seu `*` (em dezembro, falta 1 mês: o próprio dezembro).

```portugol
programa
{
	funcao inicio()
	{
		inteiro mes
		leia(mes)
		escolha (mes)
		{
			caso 1:
				escreva("*")
			caso 2:
				escreva("*")
			caso 3:
				escreva("*")
			caso 4:
				escreva("*")
			caso 5:
				escreva("*")
			caso 6:
				escreva("*")
			caso 7:
				escreva("*")
			caso 8:
				escreva("*")
			caso 9:
				escreva("*")
			caso 10:
				escreva("*")
			caso 11:
				escreva("*")
			caso 12:
				escreva("*")
				escreva("\n")
				pare
			caso contrario:
				escreva("Mês inválido\n")
		}
	}
}
```

| Passo | Comando | mes | Saída acumulada |
| --- | --- | --- | --- |
| 1 | `leia(mes)` | 10 | |
| 2 | `escolha`: começa no `caso 10` | 10 | |
| 3 | `escreva("*")` do caso 10 | 10 | `*` |
| 4 | vaza para o caso 11: `escreva("*")` | 10 | `**` |
| 5 | vaza para o caso 12: `escreva("*")` | 10 | `***` |
| 6 | `escreva("\n")` e `pare` | 10 | `***` |

Comentário: aqui o vazamento é **intencional**, e o efeito é contar "do mês até dezembro". É um truque curioso, mas difícil de ler; com a repetição (capítulo 9), o mesmo resultado sai em três linhas.

**13.**

```portugol
programa
{
	funcao inicio()
	{
		caracter j1, j2

		escreva("Jogador 1 (R/P/T): ")
		leia(j1)
		escreva("Jogador 2 (R/P/T): ")
		leia(j2)

		escolha (j1)
		{
			caso 'R':
				se (j2 == 'R')
				{
					escreva("Empate\n")
				}
				senao se (j2 == 'T')
				{
					escreva("Jogador 1 venceu\n")
				}
				senao
				{
					escreva("Jogador 2 venceu\n")
				}
				pare
			caso 'P':
				se (j2 == 'P')
				{
					escreva("Empate\n")
				}
				senao se (j2 == 'R')
				{
					escreva("Jogador 1 venceu\n")
				}
				senao
				{
					escreva("Jogador 2 venceu\n")
				}
				pare
			caso 'T':
				se (j2 == 'T')
				{
					escreva("Empate\n")
				}
				senao se (j2 == 'P')
				{
					escreva("Jogador 1 venceu\n")
				}
				senao
				{
					escreva("Jogador 2 venceu\n")
				}
				pare
			caso contrario:
				escreva("Jogada inválida\n")
		}
	}
}
```

Comentário: o programa supõe que o jogador 2 digitou uma letra válida. Validar as duas jogadas com `e`/`ou` é uma boa melhoria.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A, B
		caracter op

		leia(A)
		leia(op)
		leia(B)

		escolha (op)
		{
			caso '+':
				escreva(A + B, "\n")
				pare
			caso '-':
				escreva(A - B, "\n")
				pare
			caso '*':
				escreva(A * B, "\n")
				pare
			caso '/':
				se (B == 0)
				{
					escreva("erro\n")
				}
				senao
				{
					escreva(A / B, "\n")
				}
				pare
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | Exemplo | A | op | B | Caso | B == 0? | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 7 | `+` | 5 | `caso '+'` | (não testa) | `12` |
| 2 | 2 | 7 | `/` | 2 | `caso '/'` | falso | `3` |
| 3 | 3 | 8 | `/` | 0 | `caso '/'` | verdadeiro | `erro` |
| 4 | 4 | -6 | `*` | 4 | `caso '*'` | (não testa) | `-24` |

Comentário: o enunciado garante que o operador é um dos quatro, então o `caso contrario` não é necessário. A verificação de B == 0 fica **dentro** do caso da divisão: é o único lugar onde ela importa. Como A e B são inteiros, `7 / 2` dá 3, exatamente o quociente inteiro pedido.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro N

		leia(N)

		escolha (N)
		{
			caso 1:
				escreva("domingo\n")
				pare
			caso 2:
				escreva("segunda\n")
				pare
			caso 3:
				escreva("terca\n")
				pare
			caso 4:
				escreva("quarta\n")
				pare
			caso 5:
				escreva("quinta\n")
				pare
			caso 6:
				escreva("sexta\n")
				pare
			caso 7:
				escreva("sabado\n")
				pare
			caso contrario:
				escreva("invalido\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | Exemplo | N | Caso executado | Saída |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | `caso 1` | `domingo` |
| 2 | 2 | 4 | `caso 4` | `quarta` |
| 3 | 3 | 7 | `caso 7` | `sabado` |
| 4 | 4 | 0 | `caso contrario` | `invalido` |

Comentário: as restrições permitem N negativo ou maior que 7, e o juiz certamente testa esses valores. Sem o `caso contrario`, o programa não escreveria nada, e a resposta seria considerada errada.
