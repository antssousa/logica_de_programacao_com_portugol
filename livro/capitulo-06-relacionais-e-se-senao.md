# Capítulo 6 – Operadores relacionais e a estrutura se/senao

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Avaliar** expressões relacionais, dizendo se valem `verdadeiro` ou `falso`.
2. **Usar** os operadores `>`, `<`, `>=`, `<=`, `==` e `!=` com números, caracteres e cadeias.
3. **Escrever** programas que executam um bloco de comandos só quando uma condição é verdadeira, com `se`.
4. **Escrever** programas que escolhem entre dois caminhos, com `se ... senao`.
5. **Identificar**, num teste de mesa, qual caminho o programa seguiu para cada entrada.

---

## Situação-problema: aprovada ou não?

O boletim do capítulo 5 já lê as notas e calcula a média. Mas a professora Helena encontrou um problema na reunião de pais:

> — O boletim mostra a média e mostra a média mínima. Aí cada pai tem que comparar os dois números de cabeça. O programa não pode dizer logo se o aluno está **aprovado**?

A Bia pensou alto:

> — Ele precisa fazer uma pergunta: "a média é maior ou igual a 7?". Se a resposta for sim, mostra "Aprovado". Se for não, mostra "Reprovado".

O Caio achou que era fácil:

```portugol
programa
{
	funcao inicio()
	{
		real media = 8.0
		escreva("Aprovado\n")
		escreva("Reprovado\n")
	}
}
```

> — Aí aparece as duas coisas — riu a Bia. — O pai escolhe a que preferir?

Até agora, **todos** os comandos dos nossos programas foram executados, um depois do outro, de cima para baixo. Para responder à professora, o programa precisa **decidir**: executar alguns comandos e pular outros, dependendo de uma condição. É o losango do fluxograma do capítulo 1, que agora vira código.

---

## 6.1 Expressões que valem verdadeiro ou falso

No capítulo 4, você viu expressões aritméticas, que resultam num **número**: `7 + 3` vale `10`. Agora vamos usar expressões que resultam num valor **lógico**: `verdadeiro` ou `falso`. São perguntas de sim ou não:

| Pergunta em português | Expressão | Resultado (com `media = 8.0`) |
| --- | --- | --- |
| A média é maior ou igual a 7? | `media >= 7` | `verdadeiro` |
| A média é menor que 5? | `media < 5` | `falso` |
| A média é exatamente 10? | `media == 10` | `falso` |

Essas expressões se chamam **expressões relacionais** (ou **condições**), porque comparam a **relação** entre dois valores. O resultado delas pode ser mostrado com `escreva` ou guardado numa variável `logico` (capítulo 3):

```portugol
programa
{
	funcao inicio()
	{
		real media = 8.0
		logico aprovado

		aprovado = media >= 7

		escreva("Aprovado? ", aprovado, "\n")
		escreva("Média é 10? ", media == 10, "\n")
	}
}
```

```text
Aprovado? verdadeiro
Média é 10? falso
```

> **Dica:** sempre que você ler uma condição, transforme-a numa pergunta em voz alta: `media >= 7` vira "a média é maior ou igual a 7?". Se a resposta for "sim", a condição vale `verdadeiro`.

---

## 6.2 Os operadores relacionais

| Operador | Significado | Exemplo | Resultado |
| --- | --- | --- | --- |
| `>` | maior que | `8 > 7` | `verdadeiro` |
| `<` | menor que | `8 < 7` | `falso` |
| `>=` | maior ou igual a | `7 >= 7` | `verdadeiro` |
| `<=` | menor ou igual a | `6.9 <= 7` | `verdadeiro` |
| `==` | igual a | `7 == 7.0` | `verdadeiro` |
| `!=` | diferente de | `7 != 7` | `falso` |

Os detalhes que mais causam erros:

- **`==` (dois iguais) compara; `=` (um igual) atribui.** `media = 7` guarda 7 em `media`; `media == 7` **pergunta** se `media` vale 7. Trocar um pelo outro é o erro mais comum deste capítulo.
- **`>=` e `<=` se escrevem nessa ordem**, com o sinal de igual por último: `>=`, e não `=>`.
- **Não há espaço** entre os dois sinais: `> =` não funciona.
- **Fronteira:** `7 > 7` é `falso`, mas `7 >= 7` é `verdadeiro`. A diferença entre "maior que" e "maior ou igual" decide se o aluno com média exatamente 7 passa ou não.

### Comparando outros tipos

| Tipos comparados | Operadores que funcionam | Exemplo |
| --- | --- | --- |
| `inteiro` e `real` | Todos os seis | `nota >= 7.0`, `idade < 18` |
| `caracter` | Todos os seis | `turno == 'M'`, `letra != 'X'` |
| `cadeia` | Só `==` e `!=` | `turma == "1A"`, `senha != "1234"` |
| `logico` | `==` e `!=` | `pagou == verdadeiro` |

> **Atenção:** comparações de cadeias diferenciam maiúsculas de minúsculas: `"Bia" == "bia"` vale `falso`. E o Portugol Studio não deixa usar `<` ou `>` com cadeias.

> **Curiosidade:** os operadores relacionais têm prioridade **menor** que os aritméticos. Em `nota1 + nota2 >= 14`, a soma é feita primeiro e só depois vem a comparação, exatamente como você esperaria.

---

## 6.3 Condicional simples: se

A estrutura **`se`** executa um bloco de comandos **somente se** a condição for verdadeira. Se for falsa, o bloco inteiro é **pulado**, e o programa continua depois dele.

```text
se (condição)
{
	comandos executados só quando a condição é verdadeira
}
```

```mermaid
flowchart TD
    A[Comandos antes] --> B{condição?}
    B -- verdadeiro --> C[bloco do se]
    C --> D[Comandos depois]
    B -- falso --> D
```

**Exemplo 6.1 – Aviso de média baixa**

```portugol
programa
{
	funcao inicio()
	{
		real media

		escreva("Média do aluno: ")
		leia(media)

		se (media < 5)
		{
			escreva("Atenção: média muito baixa!\n")
			escreva("Procure a coordenação.\n")
		}

		escreva("Fim do boletim.\n")
	}
}
```

Com média `4.0`:

```text
Média do aluno: 4.0
Atenção: média muito baixa!
Procure a coordenação.
Fim do boletim.
```

Com média `8.0`:

```text
Média do aluno: 8.0
Fim do boletim.
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `leia(media)` | Recebe a média. |
| `se (media < 5)` | Faz a pergunta "a média é menor que 5?". A condição vai **sempre entre parênteses**. |
| `{` | Abre o bloco do `se`. |
| Os dois `escreva` de dentro | Só executam se a resposta for **sim**. |
| `}` | Fecha o bloco do `se`. |
| `escreva("Fim do boletim.\n")` | Está **fora** do bloco: executa sempre, com qualquer média. |

---

## 6.4 Condicional composta: se ... senao

Muitas vezes há **dois** caminhos, e exatamente um deles deve ser seguido: aprovado **ou** reprovado, par **ou** ímpar. Para isso existe o **`senao`**, que vem logo depois do bloco do `se`:

```text
se (condição)
{
	comandos quando a condição é verdadeira
}
senao
{
	comandos quando a condição é falsa
}
```

```mermaid
flowchart TD
    A[Comandos antes] --> B{condição?}
    B -- verdadeiro --> C[bloco do se]
    B -- falso --> E[bloco do senao]
    C --> D[Comandos depois]
    E --> D
```

Agora o programa da Bia:

**Exemplo 6.2 – Aprovado ou reprovado**

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 7.0
		cadeia nome
		real nota1, nota2, nota3, media

		// ENTRADA
		escreva("Nome: ")
		leia(nome)
		escreva("Notas (uma por linha): ")
		leia(nota1)
		leia(nota2)
		leia(nota3)

		// PROCESSAMENTO
		media = (nota1 + nota2 + nota3) / 3

		// SAÍDA
		escreva(nome, ", sua média é ", media, ".\n")
		se (media >= MEDIA_MINIMA)
		{
			escreva("Situação: APROVADO\n")
		}
		senao
		{
			escreva("Situação: REPROVADO\n")
			escreva("Faltaram ", MEDIA_MINIMA - media, " pontos na média.\n")
		}
	}
}
```

Com `Bia`, `6.5`, `8.0`, `9.5`:

```text
Nome: Bia
Notas (uma por linha): 6.5
8.0
9.5
Bia, sua média é 8.0.
Situação: APROVADO
```

Com `Caio`, `5.0`, `6.0`, `7.0`:

```text
Nome: Caio
Notas (uma por linha): 5.0
6.0
7.0
Caio, sua média é 6.0.
Situação: REPROVADO
Faltaram 1.0 pontos na média.
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const real MEDIA_MINIMA = 7.0` | A constante do capítulo 3, finalmente usada para decidir. |
| Bloco de entrada | Lê o nome e as três notas. |
| `media = (nota1 + nota2 + nota3) / 3` | Calcula a média, com parênteses. |
| `escreva(nome, ", sua média é ", media, ".\n")` | Fora do `se`: aparece para todo mundo. |
| `se (media >= MEDIA_MINIMA)` | Pergunta: "a média é maior ou igual a 7?". |
| Bloco do `se` | Executa só para quem respondeu **sim**. |
| `senao` | "Caso contrário". Não tem condição própria: é o caminho de quem respondeu **não**. |
| Bloco do `senao` | Pode ter vários comandos. Aqui, mostra também quanto faltou, com uma conta dentro do `escreva`. |

> **Atenção:** o `senao` **nunca** tem condição. `senao (media < 7)` é erro. A condição do `senao` é, automaticamente, "a condição do `se` deu falso".

### Outro exemplo: o maior de dois números

**Exemplo 6.3 – Maior de dois**

```portugol
programa
{
	funcao inicio()
	{
		inteiro a, b, maior

		leia(a)
		leia(b)

		se (a > b)
		{
			maior = a
		}
		senao
		{
			maior = b
		}

		escreva(maior, "\n")
	}
}
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `leia(a)` e `leia(b)` | Entrada no formato de olimpíada: sem mensagens. |
| `se (a > b)` | "O primeiro é maior que o segundo?" |
| `maior = a` | Se sim, o maior é `a`. |
| `senao` + `maior = b` | Se não, o maior é `b`. Repare que isso inclui o caso de **empate**: se `a` e `b` forem iguais, `a > b` é falso, e `maior` recebe `b`, que tem o mesmo valor. Resultado correto. |
| `escreva(maior, "\n")` | Fora do `se`: mostra o resultado de qualquer um dos caminhos. |

> **Dica:** perceba a técnica: o `se` não mostra nada, só **decide o valor** de uma variável. Depois, um único `escreva` mostra o resultado. Isso evita repetir o `escreva` nos dois caminhos e deixa o programa mais fácil de mudar.

---

## 6.5 Blocos e indentação

Um **bloco** é um grupo de comandos entre `{` e `}`. Tudo que está dentro do bloco do `se` executa junto, ou não executa nada.

O Portugol Studio aceita um `se` sem chaves quando o bloco tem **um único** comando:

```portugol
programa
{
	funcao inicio()
	{
		inteiro nota = 10
		se (nota == 10)
			escreva("Nota máxima!\n")
		escreva("Fim.\n")
	}
}
```

Mas cuidado: sem chaves, **só o primeiro comando** pertence ao `se`. O segundo `escreva`, mesmo recuado para a direita, ficaria **fora** do `se`. Por isso, neste livro, **usamos sempre chaves**, mesmo com um comando só. Assim, ao acrescentar um segundo comando mais tarde, você não cai nessa armadilha.

A **indentação** (o recuo) não muda o que o programa faz, mas mostra a estrutura para quem lê. Compare:

```portugol
programa
{
	funcao inicio()
	{
	inteiro idade = 15
	se (idade >= 16)
	{
	escreva("Pode votar.\n")
	}
	senao
	{
	escreva("Ainda não pode votar.\n")
	}
	}
}
```

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade = 15
		se (idade >= 16)
		{
			escreva("Pode votar.\n")
		}
		senao
		{
			escreva("Ainda não pode votar.\n")
		}
	}
}
```

Os dois programas fazem a mesma coisa. Só o segundo dá para entender de relance.

> **Dica:** sempre que abrir uma chave `{`, recue as linhas seguintes com **Tab**; ao fechar com `}`, volte o recuo. Se o seu programa estiver bagunçado, arrume a indentação antes de procurar erros: muitos erros aparecem sozinhos.

---

## Testes de mesa

Num programa com decisões, o teste de mesa ganha uma coluna para a **condição** e outra para o **caminho** seguido. E, para testar de verdade, é preciso executar o programa **mais de uma vez**: pelo menos uma entrada para cada caminho, mais a fronteira.

### Teste 1 – O Exemplo 6.2 com duas entradas diferentes

**Execução A:** `Bia`, `6.5`, `8.0`, `9.5`.

| Passo | Comando | media | media >= 7.0? | Caminho | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | leituras | | | | |
| 2 | `media = (6.5 + 8.0 + 9.5) / 3` | 8.0 | | | |
| 3 | `escreva(nome, ...)` | 8.0 | | | `Bia, sua média é 8.0.` |
| 4 | `se (media >= MEDIA_MINIMA)` | 8.0 | verdadeiro | entra no `se` | |
| 5 | `escreva("Situação: APROVADO\n")` | 8.0 | | `se` | `Situação: APROVADO` |
| 6 | (bloco do `senao` é pulado) | 8.0 | | | |

**Execução B:** `Caio`, `5.0`, `6.0`, `7.0`.

| Passo | Comando | media | media >= 7.0? | Caminho | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | leituras | | | | |
| 2 | `media = (5.0 + 6.0 + 7.0) / 3` | 6.0 | | | |
| 3 | `escreva(nome, ...)` | 6.0 | | | `Caio, sua média é 6.0.` |
| 4 | `se (media >= MEDIA_MINIMA)` | 6.0 | falso | vai para o `senao` | |
| 5 | (bloco do `se` é pulado) | 6.0 | | | |
| 6 | `escreva("Situação: REPROVADO\n")` | 6.0 | | `senao` | `Situação: REPROVADO` |
| 7 | `escreva("Faltaram ", 7.0 - 6.0, ...)` | 6.0 | | `senao` | `Faltaram 1.0 pontos na média.` |

**Execução C (fronteira):** notas `7.0`, `7.0`, `7.0`. A média é 7.0, `7.0 >= 7.0` é **verdadeiro**, e o resultado é APROVADO. Se o programa tivesse `media > MEDIA_MINIMA`, esse aluno seria reprovado injustamente. Só um teste na fronteira mostra isso.

### Teste 2 – Maior de dois (Exemplo 6.3)

| Execução | Entrada | a | b | a > b? | Caminho | maior | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `8`, `3` | 8 | 3 | verdadeiro | `se` | 8 | `8` |
| 2 | `2`, `9` | 2 | 9 | falso | `senao` | 9 | `9` |
| 3 | `5`, `5` | 5 | 5 | falso | `senao` | 5 | `5` |

A execução 3 é o **caso de empate**. Ela segue pelo `senao`, mas o resultado continua certo, porque `b` tem o mesmo valor de `a`.

---

## Erros comuns

**1. Usar `=` no lugar de `==`.**
`se (media = 10)`. O Portugol Studio não executa: dentro da condição, ele espera uma comparação.
**Como corrigir:** `se (media == 10)`.

**2. Escrever `=>` ou `=<`.**
**Como corrigir:** o sinal de igual vem por último: `>=` e `<=`.

**3. Esquecer os parênteses da condição.**
`se media >= 7`.
**Como corrigir:** `se (media >= 7)`.

**4. Colocar condição no senao.**
`senao (media < 7)`.
**Como corrigir:** o `senao` não tem condição. Se você precisa de uma segunda pergunta, ela é um novo `se` (no capítulo 7, você vai aprender o `senao se`).

**5. Errar a fronteira.**
`se (media > 7)` reprova quem tirou exatamente 7.
**Como corrigir:** leia o enunciado com atenção: "pelo menos 7", "a partir de 7" e "no mínimo 7" significam `>= 7`. "Mais de 7" significa `> 7`.

**6. Esquecer as chaves com dois comandos.**
O Caio escreveu:

```portugol
programa
{
	funcao inicio()
	{
		real media = 8.0
		se (media < 7)
			escreva("Reprovado.\n")
			escreva("Vá para a recuperação.\n")
	}
}
```

Com média 8.0, aparece "Vá para a recuperação.", porque só o primeiro `escreva` pertence ao `se`. A indentação engana: o computador não liga para ela.
**Como corrigir:** use sempre chaves.

**7. Ponto e vírgula depois do bloco ou da condição.**
`se (media >= 7);` ou `};`. O Portugol Studio não aceita esse `;`.
**Como corrigir:** apague o `;`.

**8. Comparar cadeias sem pensar em maiúsculas.**
O usuário digita `sim`, e o programa testa `resposta == "Sim"`.
**Como corrigir:** diga ao usuário exatamente o que digitar, por exemplo `(S/N)`, e compare com esse valor.

---

## Para pensar

Sem executar, descubra o que aparece na tela quando o usuário digita `10`. E quando digita `3`?

```portugol
programa
{
	funcao inicio()
	{
		inteiro x
		leia(x)

		se (x > 5)
		{
			x = x - 5
		}

		se (x > 5)
		{
			escreva("grande\n")
		}
		senao
		{
			escreva("pequeno\n")
		}

		escreva(x, "\n")
	}
}
```

Dica: depois do primeiro `se`, o valor de `x` pode ter mudado. (Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Com `a = 4`, `b = 7` e `c = 4`, diga se cada expressão vale `verdadeiro` ou `falso`:

a) `a < b` b) `a == c` c) `a != c` d) `b <= a` e) `a >= c` f) `a + c > b` g) `b % 2 == 1` h) `a * 2 == b + 1`

**2.** Traduza cada frase para uma expressão relacional:

a) a idade é pelo menos 16 b) a nota é menor que 5 c) o turno não é `'N'` d) a turma é `"1A"` e) o total passou de 100 f) o número é par

**3.** Para o programa abaixo, diga o que aparece na tela para cada entrada: a) `12` b) `18` c) `17`

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade
		leia(idade)
		se (idade >= 18)
		{
			escreva("Maior de idade\n")
		}
		senao
		{
			escreva("Menor de idade\n")
		}
	}
}
```

**4.** Explique a diferença entre `nota = 10` e `nota == 10`. Em que situação cada um é usado?

### Aplicação

**5.** Faça um programa que leia um número inteiro e diga se ele é **par** ou **ímpar**.

**6.** Faça um programa que leia a idade de uma pessoa e diga se ela **pode** ou **não pode** tirar a carteira de motorista (idade mínima: 18 anos).

**7.** A cantina dá 10% de desconto em compras **acima de** R$ 30.00. Faça um programa que leia o valor da compra e mostre o valor a pagar.

**8.** Faça um programa que leia a quantidade de faltas de um aluno e o total de aulas do bimestre, e diga se ele está com frequência **suficiente** (pelo menos 75% de presença) ou **insuficiente**.

**9.** Faça um programa que leia a senha digitada pelo usuário e mostre `Acesso liberado` se ela for igual a `"ifpi2026"`, ou `Senha incorreta`, caso contrário.

### Desafio

**10.** Faça um programa que leia **três** números inteiros e mostre o maior deles. Use só `se ... senao` simples (sem colocar um `se` dentro de outro). Dica: use a técnica do Exemplo 6.3 duas vezes, com uma variável `maior`.

**11.** O programa do Caio deve mostrar `Recuperação` ou `Aprovado` e, em seguida, `Boletim emitido` **para todos**. A Bia olhou a indentação e disse: "`Boletim emitido` só aparece para quem foi aprovado". Faça o teste de mesa com média 8.0 e depois com média 5.0 (trocando o valor na primeira linha), diga quem tem razão e reescreva o programa com chaves.

```portugol
programa
{
	funcao inicio()
	{
		real media = 8.0
		se (media < 7)
			escreva("Recuperação\n")
		senao
			escreva("Aprovado\n")
			escreva("Boletim emitido\n")
	}
}
```

**12.** Melhore o programa de troco da cantina (exercício 8 do capítulo 5): se o dinheiro entregue for menor que o total, mostre `Dinheiro insuficiente. Faltam R$ X`; caso contrário, mostre o troco.

**13.** No exercício 6 do capítulo 4, você usou o truque `(alunos + 7) / 8` para arredondar uma divisão para cima. Reescreva o cálculo do número de pizzas **sem o truque**, usando `/`, `%` e um `se`. Faça o teste de mesa com 30 e com 32 alunos.

---

## Problemas estilo olimpíada

### Problema 1 – Elevador lotado

O elevador do prédio da escola suporta no máximo **L** quilos. Três professores querem subir juntos, com seus materiais. Cada um sabe quanto pesa (com o material).

- **Tarefa:** dizer se os três podem subir juntos sem passar do limite.
- **Entrada:** quatro linhas. A primeira contém o inteiro L, o limite do elevador em quilos. As três seguintes contêm os inteiros P1, P2 e P3, o peso de cada professor.
- **Saída:** uma linha com a letra `S` se o peso total for **menor ou igual** ao limite, ou `N` caso contrário.
- **Restrições:** 1 ≤ L ≤ 1000; 1 ≤ P1, P2, P3 ≤ 300.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `250`<br>`80`<br>`90`<br>`70` | `S` |
| 2 | `200`<br>`80`<br>`90`<br>`70` | `N` |
| 3 | `240`<br>`80`<br>`90`<br>`70` | `S` |

> **Dica:** o exemplo 3 é a fronteira. Releia a saída: "menor **ou igual**".

### Problema 2 – Par ou ímpar na hora do recreio

Na hora do recreio, Bia e Caio disputam a última coxinha no par ou ímpar. A Bia escolhe primeiro (`P` para par ou `I` para ímpar), e o Caio fica com a outra opção. Os dois mostram os dedos ao mesmo tempo. Se a soma dos dedos tiver a paridade escolhida pela Bia, ela ganha; senão, ganha o Caio.

- **Tarefa:** dizer quem ganhou a coxinha.
- **Entrada:** três linhas. A primeira contém um caractere, `P` ou `I`, a escolha da Bia. A segunda e a terceira contêm os inteiros B e C, os dedos mostrados pela Bia e pelo Caio.
- **Saída:** uma linha com `Bia` ou `Caio`, o nome de quem ganhou.
- **Restrições:** 0 ≤ B, C ≤ 5.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `P`<br>`3`<br>`1` | `Bia` |
| 2 | `P`<br>`2`<br>`1` | `Caio` |
| 3 | `I`<br>`0`<br>`0` | `Caio` |

> **Dica:** resolva em duas etapas, com dois `se ... senao` em sequência: primeiro descubra se a soma é par ou ímpar e guarde o resultado num `caracter` (`'P'` ou `'I'`); depois compare esse resultado com a escolha da Bia.

---

## Resumo do capítulo

- Uma **expressão relacional** compara dois valores e resulta em `verdadeiro` ou `falso`. Ela pode ser guardada numa variável `logico`.
- Os operadores relacionais são `>`, `<`, `>=`, `<=`, `==` (igual) e `!=` (diferente). Com cadeias, use só `==` e `!=`.
- **`==` compara; `=` atribui.** Trocar um pelo outro é o erro mais comum.
- `se (condição) { ... }` executa o bloco só quando a condição é verdadeira; caso contrário, pula o bloco.
- `se (condição) { ... } senao { ... }` escolhe exatamente um de dois caminhos. O `senao` não tem condição.
- Use **sempre chaves** nos blocos e mantenha a **indentação**: sem chaves, só o primeiro comando pertence ao `se`.
- Teste um programa com decisão com **uma entrada para cada caminho** e com o **valor de fronteira**.

---

## Gabarito comentado

**Para pensar.** Com `10`, a saída é `pequeno` e depois `5`. Com `3`, a saída é `pequeno` e depois `3`.

| Execução | Entrada | 1º `se`: x > 5? | x depois do 1º `se` | 2º `se`: x > 5? | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `10` | verdadeiro: `x = 10 - 5` | 5 | falso (5 > 5 é falso) | `pequeno`<br>`5` |
| 2 | `3` | falso: bloco pulado | 3 | falso | `pequeno`<br>`3` |

A pegadinha está na execução 1: quem respondeu "grande" usou o valor **antigo** de `x`. O segundo `se` testa o valor **atual**, que já foi alterado pelo primeiro. E `5 > 5` é falso.

**1.** a) `verdadeiro` b) `verdadeiro` c) `falso` d) `falso` e) `verdadeiro` (4 >= 4) f) `verdadeiro` (8 > 7) g) `verdadeiro` (7 % 2 = 1) h) `verdadeiro` (8 == 8)

**2.** a) `idade >= 16` b) `nota < 5` c) `turno != 'N'` d) `turma == "1A"` e) `total > 100` f) `numero % 2 == 0`

**3.** a) `Menor de idade` b) `Maior de idade` (fronteira: 18 >= 18 é verdadeiro) c) `Menor de idade`

**4.** `nota = 10` é uma **atribuição**: guarda 10 na variável `nota`, e é usada como comando. `nota == 10` é uma **comparação**: pergunta se `nota` vale 10 e resulta em `verdadeiro` ou `falso`; é usada em condições de `se`.

**5.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero

		escreva("Número: ")
		leia(numero)

		se (numero % 2 == 0)
		{
			escreva(numero, " é par\n")
		}
		senao
		{
			escreva(numero, " é ímpar\n")
		}
	}
}
```

Comentário: na condição, o `%` é calculado primeiro (prioridade dos aritméticos) e o `==` depois.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro IDADE_MINIMA = 18
		inteiro idade

		escreva("Idade: ")
		leia(idade)

		se (idade >= IDADE_MINIMA)
		{
			escreva("Pode tirar a carteira.\n")
		}
		senao
		{
			escreva("Ainda não pode. Faltam ", IDADE_MINIMA - idade, " ano(s).\n")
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
		real compra, aPagar

		escreva("Valor da compra: R$ ")
		leia(compra)

		aPagar = compra
		se (compra > 30.0)
		{
			aPagar = compra * 0.9
		}

		escreva("Valor a pagar: R$ ", aPagar, "\n")
	}
}
```

Comentário: aqui basta um `se` simples. O valor a pagar começa igual à compra e só muda se houver desconto. "Acima de 30" significa `> 30`: uma compra de exatamente R$ 30.00 não tem desconto. Com 40.00, o valor a pagar é 36.0.

**8.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro faltas, totalAulas
		real presenca

		escreva("Faltas: ")
		leia(faltas)
		escreva("Total de aulas: ")
		leia(totalAulas)

		presenca = (totalAulas - faltas) * 100.0 / totalAulas

		escreva("Presença: ", presenca, "%\n")
		se (presenca >= 75)
		{
			escreva("Frequência suficiente\n")
		}
		senao
		{
			escreva("Frequência insuficiente\n")
		}
	}
}
```

Comentário: o `100.0` faz a conta ser real (capítulo 4). Com 10 faltas em 40 aulas, a presença é 75.0%, exatamente a fronteira: frequência suficiente.

**9.**

```portugol
programa
{
	funcao inicio()
	{
		cadeia senha

		escreva("Senha: ")
		leia(senha)

		se (senha == "ifpi2026")
		{
			escreva("Acesso liberado\n")
		}
		senao
		{
			escreva("Senha incorreta\n")
		}
	}
}
```

**10.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro a, b, c, maior

		leia(a)
		leia(b)
		leia(c)

		// começa supondo que o maior é o primeiro
		maior = a

		se (b > maior)
		{
			maior = b
		}
		se (c > maior)
		{
			maior = c
		}

		escreva(maior, "\n")
	}
}
```

| Entrada | maior = a | b > maior? | maior | c > maior? | maior | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| `4`, `9`, `7` | 4 | 9 > 4: sim | 9 | 7 > 9: não | 9 | `9` |

Comentário: a ideia de "supor que o primeiro é o maior e corrigir se aparecer um maior" vai ser muito usada com repetição e vetores, quando houver 30 ou 300 números em vez de 3.

**11.** A Bia se enganou, e quem a enganou foi a indentação. Sem chaves, o `senao` controla só o **primeiro** comando depois dele; o `escreva("Boletim emitido\n")` está fora do `senao` e executa sempre:

| Média | `media < 7`? | Comandos executados | Saída |
| --- | --- | --- | --- |
| 8.0 | falso | `escreva("Aprovado\n")`, `escreva("Boletim emitido\n")` | `Aprovado`<br>`Boletim emitido` |
| 5.0 | verdadeiro | `escreva("Recuperação\n")`, `escreva("Boletim emitido\n")` | `Recuperação`<br>`Boletim emitido` |

O programa **funciona**, como o teste mostra. O problema é a **indentação**: ela faz parecer que `Boletim emitido` pertence ao `senao`, e o próximo programador (ou o próprio Caio daqui a uma semana) vai se confundir. Versão corrigida, com chaves e indentação honesta:

```portugol
programa
{
	funcao inicio()
	{
		real media = 8.0
		se (media < 7)
		{
			escreva("Recuperação\n")
		}
		senao
		{
			escreva("Aprovado\n")
		}
		escreva("Boletim emitido\n")
	}
}
```

Moral: o teste de mesa evita duas conclusões apressadas, a de que o programa está errado e a de que ele está bom. Ele funciona, mas está escrito de um jeito que convida ao erro.

**12.**

```portugol
programa
{
	funcao inicio()
	{
		const real PRECO_COXINHA = 5.50
		inteiro quantidade
		real pago, total

		escreva("Quantas coxinhas? ")
		leia(quantidade)
		escreva("Valor entregue: R$ ")
		leia(pago)

		total = quantidade * PRECO_COXINHA

		se (pago < total)
		{
			escreva("Dinheiro insuficiente. Faltam R$ ", total - pago, "\n")
		}
		senao
		{
			escreva("Troco: R$ ", pago - total, "\n")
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
		const inteiro FATIAS_POR_PIZZA = 8
		inteiro alunos, pizzas

		leia(alunos)

		pizzas = alunos / FATIAS_POR_PIZZA
		se (alunos % FATIAS_POR_PIZZA != 0)
		{
			pizzas++
		}

		escreva(pizzas, "\n")
	}
}
```

| Entrada | alunos / 8 | alunos % 8 | resto != 0? | pizzas | Saída |
| --- | --- | --- | --- | --- | --- |
| `30` | 3 | 6 | sim: `pizzas++` | 4 | `4` |
| `32` | 4 | 0 | não | 4 | `4` |

Comentário: esta versão é mais fácil de entender que o truque `(alunos + 7) / 8`. As duas estão certas.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro L, P1, P2, P3, total

		leia(L)
		leia(P1)
		leia(P2)
		leia(P3)

		total = P1 + P2 + P3

		se (total <= L)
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

Teste de mesa com os três exemplos:

| Passo | Exemplo | L | total | total <= L? | Caminho | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 250 | 240 | verdadeiro | `se` | `S` |
| 2 | 2 | 200 | 240 | falso | `senao` | `N` |
| 3 | 3 | 240 | 240 | verdadeiro | `se` | `S` |

Comentário: quem escrevesse `total < L` acertaria os exemplos 1 e 2 e erraria o 3. É por isso que os bons problemas de olimpíada colocam a fronteira nos exemplos (e, principalmente, nos testes secretos do juiz).

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		caracter escolhaBia, resultado
		inteiro B, C

		leia(escolhaBia)
		leia(B)
		leia(C)

		// etapa 1: a soma é par ou ímpar?
		se ((B + C) % 2 == 0)
		{
			resultado = 'P'
		}
		senao
		{
			resultado = 'I'
		}

		// etapa 2: o resultado é o que a Bia escolheu?
		se (resultado == escolhaBia)
		{
			escreva("Bia\n")
		}
		senao
		{
			escreva("Caio\n")
		}
	}
}
```

Teste de mesa com os três exemplos:

| Passo | Exemplo | escolhaBia | B + C | (B + C) % 2 == 0? | resultado | resultado == escolhaBia? | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | P | 4 | verdadeiro | P | verdadeiro | `Bia` |
| 2 | 2 | P | 3 | falso | I | falso | `Caio` |
| 3 | 3 | I | 0 | verdadeiro | P | falso | `Caio` |

Comentário: o exemplo 3 lembra que zero é par. Dividir o problema em duas decisões simples, uma depois da outra, evita colocar um `se` dentro do outro, técnica que você vai estudar no capítulo 7.
