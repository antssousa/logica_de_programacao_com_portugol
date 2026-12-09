# Capítulo 4 – Operadores aritméticos e expressões

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Usar** os operadores `+`, `-`, `*`, `/` e `%` em expressões no Portugol Studio.
2. **Prever** o resultado de uma divisão entre inteiros e de uma divisão com números reais.
3. **Calcular** o valor de uma expressão respeitando a precedência dos operadores e **usar** parênteses para mudar a ordem das contas.
4. **Aplicar** os operadores `++`, `--`, `+=` e similares para atualizar variáveis.
5. **Montar** textos juntando cadeias e valores com o operador `+`.

---

## Situação-problema: a média de 18

Chegou a hora de o Sistema de Notas da Turma 1A fazer a primeira conta de verdade: a média da Bia. Ela tirou **7**, **8** e **9**. O Caio, que já tinha aprendido variáveis, se ofereceu para escrever o programa:

```portugol
programa
{
	funcao inicio()
	{
		real nota1 = 7.0, nota2 = 8.0, nota3 = 9.0
		real media

		media = nota1 + nota2 + nota3 / 3

		escreva("Média da Bia: ", media, "\n")
	}
}
```

O programa rodou sem nenhum erro. A saída:

```text
Média da Bia: 18.0
```

> — Dezoito? — riu a Bia. — Eu sou boa, mas não tanto. A nota máxima é 10!

O programa não tem erro de **sintaxe**: o Portugol Studio entendeu tudo. O erro é de **semântica** (capítulo 1): o programa faz uma conta diferente da que o Caio queria. Ele já tinha aparecido no teste de mesa do capítulo 1, e agora você vai entender a regra por trás dele, a **precedência**, e aprender a corrigi-lo. No caminho, vai descobrir que a divisão no computador tem mais surpresas do que parece.

---

## 4.1 Os operadores aritméticos

Uma **expressão** é uma conta que o computador calcula e transforma num único valor. Ela é formada por **operandos** (números ou variáveis) e **operadores** (os sinais das contas).

| Operador | Operação | Exemplo | Resultado |
| --- | --- | --- | --- |
| `+` | Adição | `7 + 3` | `10` |
| `-` | Subtração | `7 - 3` | `4` |
| `*` | Multiplicação | `7 * 3` | `21` |
| `/` | Divisão | `7.0 / 2` | `3.5` |
| `%` | Resto da divisão inteira | `7 % 3` | `1` |

Duas diferenças em relação ao caderno de matemática:

- A multiplicação é o **asterisco** `*`. O `x` seria confundido com uma variável chamada `x`, e o ponto `·` não existe no teclado.
- Não existe operador de potência. Para `3²`, escreva `3 * 3`. (No capítulo 14, você vai conhecer a biblioteca `Matematica`, que tem uma função para potências.)

### A divisão entre inteiros

Aqui está a primeira surpresa. Execute este programa:

**Exemplo 4.1 – Dividindo pizzas**

```portugol
programa
{
	funcao inicio()
	{
		inteiro fatias = 7
		inteiro pessoas = 2
		inteiro porPessoa
		inteiro sobra

		porPessoa = fatias / pessoas
		sobra = fatias % pessoas

		escreva("Cada pessoa come ", porPessoa, " fatias.\n")
		escreva("Sobra(m) ", sobra, " fatia(s).\n")
	}
}
```

```text
Cada pessoa come 3 fatias.
Sobra(m) 1 fatia(s).
```

7 dividido por 2 não é 3.5? Na matemática, sim. Mas no Portugol Studio, quando os **dois** operandos são `inteiro`, a divisão também é inteira: o resultado é só o **quociente**, e a parte decimal é **descartada** (não arredondada). É a "conta armada" do ensino fundamental:

```text
  7 | 2
 -6   3   <- quociente:  7 / 2  = 3
  1       <- resto:      7 % 2  = 1
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `inteiro fatias = 7` e `inteiro pessoas = 2` | Os dois operandos são inteiros. Isso decide como a divisão vai funcionar. |
| `porPessoa = fatias / pessoas` | Divisão entre inteiros: 7 / 2 = **3** (o 0.5 é descartado). |
| `sobra = fatias % pessoas` | O operador `%` (lê-se "resto" ou "módulo") devolve o **resto** da divisão inteira: 7 % 2 = **1**. |
| `escreva(...)` | Mostra os dois resultados. |

Basta **um** dos operandos ser `real` para a divisão ser real, com parte decimal:

| Expressão | Tipos | Resultado |
| --- | --- | --- |
| `7 / 2` | inteiro / inteiro | `3` |
| `7.0 / 2` | real / inteiro | `3.5` |
| `7 / 2.0` | inteiro / real | `3.5` |
| `7.0 / 2.0` | real / real | `3.5` |
| `10 / 3` | inteiro / inteiro | `3` |
| `2 / 5` | inteiro / inteiro | `0` |

> **Atenção:** a divisão inteira acontece **antes** de o resultado ser guardado. Em `real r = 7 / 2`, o computador calcula `7 / 2 = 3` (inteiro) e só depois guarda na gaveta `real`, que fica com `3.0`. A gaveta ser `real` não salva a conta. Para ter `3.5`, um dos operandos precisa ser real: `real r = 7.0 / 2`.

### Para que serve o resto?

O `%` parece estranho no começo, mas aparece o tempo todo na programação:

| Pergunta | Expressão | Exemplo |
| --- | --- | --- |
| Quantas sobram depois de formar grupos? | `total % tamanhoDoGrupo` | 23 alunos em grupos de 5: `23 % 5 = 3` ficam de fora |
| O número é par? | `n % 2` dá 0 | `14 % 2 = 0`; `15 % 2 = 1` |
| Qual o último dígito de um número? | `n % 10` | `2026 % 10 = 6` |
| Tirando o último dígito, o que fica? | `n / 10` | `2026 / 10 = 202` |

> **Atenção:** o `%` só funciona com **inteiros**. E dividir por zero (`/ 0` ou `% 0`) é um erro que interrompe o programa, como na matemática.

---

## 4.2 Precedência e parênteses

Voltemos à média de 18. Quando uma expressão tem vários operadores, o computador não faz as contas da esquerda para a direita, simplesmente. Ele segue a mesma regra da matemática, chamada **precedência**:

| Prioridade | Operadores | Regra |
| --- | --- | --- |
| 1ª (feita primeiro) | `( )` | O que está entre parênteses é calculado antes de tudo. |
| 2ª | `*`, `/`, `%` | Multiplicação, divisão e resto, da esquerda para a direita. |
| 3ª (feita por último) | `+`, `-` | Adição e subtração, da esquerda para a direita. |

Na conta do Caio, `nota1 + nota2 + nota3 / 3`, a divisão tem prioridade. O computador fez:

```text
7.0 + 8.0 + 9.0 / 3
7.0 + 8.0 + 3.0        <- primeiro a divisão: 9.0 / 3 = 3.0
15.0 + 3.0             <- depois as somas, da esquerda para a direita
18.0
```

Para que a soma aconteça antes da divisão, ela precisa estar **entre parênteses**:

**Exemplo 4.2 – Média com e sem parênteses**

```portugol
programa
{
	funcao inicio()
	{
		real nota1 = 7.0, nota2 = 8.0, nota3 = 9.0
		real errada, certa

		// sem parênteses: só nota3 é dividida por 3
		errada = nota1 + nota2 + nota3 / 3

		// com parênteses: a soma inteira é dividida por 3
		certa = (nota1 + nota2 + nota3) / 3

		escreva("Sem parênteses: ", errada, "\n")
		escreva("Com parênteses: ", certa, "\n")
	}
}
```

```text
Sem parênteses: 18.0
Com parênteses: 8.0
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `real nota1 = 7.0, nota2 = 8.0, nota3 = 9.0` | Notas como `real`, para que a divisão tenha parte decimal quando precisar. |
| `errada = nota1 + nota2 + nota3 / 3` | A divisão vem primeiro: `7.0 + 8.0 + 3.0 = 18.0`. |
| `certa = (nota1 + nota2 + nota3) / 3` | Os parênteses forçam a soma primeiro: `24.0 / 3 = 8.0`. |
| `escreva(...)` | Mostra as duas versões, lado a lado, para comparar. |

> **Dica:** na dúvida, use parênteses. `(a * b) + c` dá o mesmo resultado que `a * b + c`, mas deixa claro para quem lê o que você quis fazer. Parênteses a mais nunca atrapalham; parênteses a menos geram erros como o do Caio.

Os parênteses podem ser **aninhados** (um dentro do outro). Nesse caso, resolve-se primeiro o mais de dentro:

```text
((2 + 3) * (10 - 4)) / 3
(  5     *    6    ) / 3
        30          / 3
        10
```

> **Atenção:** em programação, só existem parênteses. Colchetes `[ ]` e chaves `{ }` têm outros significados e não servem para agrupar contas.

---

## 4.3 Incremento e operadores compostos

Muitas vezes queremos **atualizar** o valor de uma variável a partir dela mesma: somar 1 ao número de gols, tirar 2 do estoque, dobrar a pontuação. Com o que você já sabe:

```text
gols = gols + 1
```

Lembre: o lado direito é calculado primeiro (com o valor **atual** de `gols`), e o resultado substitui o valor antigo. Como isso é muito comum, existem atalhos:

| Atalho | Equivale a | Exemplo (com `x = 10` antes) | `x` depois |
| --- | --- | --- | --- |
| `x++` | `x = x + 1` | `x++` | `11` |
| `x--` | `x = x - 1` | `x--` | `9` |
| `x += n` | `x = x + n` | `x += 5` | `15` |
| `x -= n` | `x = x - n` | `x -= 3` | `7` |
| `x *= n` | `x = x * n` | `x *= 2` | `20` |
| `x /= n` | `x = x / n` | `x /= 4` | `2` (divisão inteira!) |

**Exemplo 4.3 – Placar do jogo**

```portugol
programa
{
	funcao inicio()
	{
		inteiro golsBia = 0
		inteiro pontos = 0

		golsBia++          // primeiro gol
		golsBia++          // segundo gol
		pontos += 3        // vitória vale 3 pontos
		pontos *= 2        // rodada dupla: pontos em dobro

		escreva("Gols da Bia: ", golsBia, "\n")
		escreva("Pontos do time: ", pontos, "\n")
	}
}
```

```text
Gols da Bia: 2
Pontos do time: 6
```

> **Dica:** o `++` e o `--` vão aparecer muito a partir do capítulo 9, nas estruturas de repetição, para contar quantas vezes algo aconteceu. Por isso vale a pena se acostumar com eles agora.

---

## 4.4 Concatenação de textos com +

Com cadeias, o `+` não soma: ele **junta** (concatena) os textos, na ordem.

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome = "Beatriz"
		cadeia sobrenome = "Souza"
		cadeia nomeCompleto

		nomeCompleto = nome + " " + sobrenome

		escreva(nomeCompleto, "\n")
	}
}
```

```text
Beatriz Souza
```

Repare no `" "` no meio: sem ele, o resultado seria `BeatrizSouza`. O `+` não coloca espaços por conta própria.

Quando um dos lados é uma cadeia e o outro é um número, o Portugol Studio transforma o número em texto e junta os dois. Isso permite montar uma frase inteira numa variável:

```portugol
programa
{
	funcao inicio()
	{
		cadeia turma = "1A"
		inteiro alunos = 35
		cadeia legenda

		legenda = "Turma " + turma + ": " + alunos + " alunos"

		escreva(legenda, "\n")
	}
}
```

```text
Turma 1A: 35 alunos
```

> **Atenção:** "5" + "3" é `"53"`, e não 8: com aspas, são textos, e o `+` só junta. E cuidado com a ordem: em `"Total: " + 2 + 3`, o computador faz `"Total: " + 2` primeiro (dá `"Total: 2"`) e depois junta o 3, mostrando `Total: 23`. Para somar antes, use parênteses: `"Total: " + (2 + 3)` dá `Total: 5`.

> **Dica:** para **mostrar** um texto com valores, a vírgula do `escreva` resolve: `escreva("Turma ", turma)`. A concatenação com `+` é útil quando você quer **guardar** o texto montado numa variável `cadeia`, para usar depois.

---

## 4.5 Separando horas, minutos e segundos

Juntando `/` e `%`, dá para resolver um problema clássico: converter uma quantidade de segundos em horas, minutos e segundos. O cronômetro da gincana da escola marcou **3725 segundos**. Quanto tempo é isso?

O raciocínio:

1. Uma hora tem 3600 segundos. Quantas horas **completas** cabem em 3725? É uma divisão inteira: `3725 / 3600 = 1`.
2. O que **sobrou** depois de tirar as horas? É o resto: `3725 % 3600 = 125` segundos.
3. Desses 125, quantos minutos completos? `125 / 60 = 2`.
4. E os segundos que sobram? `125 % 60 = 5`.

**Exemplo 4.4 – Tempo da gincana**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro SEGUNDOS_POR_HORA = 3600
		const inteiro SEGUNDOS_POR_MINUTO = 60

		inteiro totalSegundos = 3725
		inteiro horas, minutos, segundos, resto

		horas = totalSegundos / SEGUNDOS_POR_HORA
		resto = totalSegundos % SEGUNDOS_POR_HORA
		minutos = resto / SEGUNDOS_POR_MINUTO
		segundos = resto % SEGUNDOS_POR_MINUTO

		escreva(totalSegundos, " segundos = ")
		escreva(horas, "h ", minutos, "min ", segundos, "s\n")
	}
}
```

```text
3725 segundos = 1h 2min 5s
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const inteiro SEGUNDOS_POR_HORA = 3600` | Constante: deixa claro de onde vem o 3600 (capítulo 3). |
| `inteiro totalSegundos = 3725` | O valor a converter. Tudo é `inteiro`, porque queremos divisões inteiras. |
| `horas = totalSegundos / SEGUNDOS_POR_HORA` | Quantas horas completas: `3725 / 3600 = 1`. |
| `resto = totalSegundos % SEGUNDOS_POR_HORA` | Segundos que sobram depois das horas: `125`. |
| `minutos = resto / SEGUNDOS_POR_MINUTO` | Minutos completos nos 125 segundos: `2`. |
| `segundos = resto % SEGUNDOS_POR_MINUTO` | Segundos restantes: `5`. |
| Os dois `escreva` | O primeiro não termina com `\n`, então o segundo continua na mesma linha (capítulo 2). |

Esse mesmo padrão, **"quantos cabem" com `/` e "quanto sobra" com `%`**, resolve problemas de troco, de grupos, de embalagens e de calendários.

---

## Testes de mesa

Neste capítulo, o teste de mesa tem duas formas: **passo a passo dentro de uma expressão**, para ver a precedência funcionando, e **comando a comando**, acompanhando as variáveis.

### Teste 1 – Uma expressão com precedência

Qual o valor de `resultado` depois de `inteiro resultado = 20 - 4 * 3 + 10 / 4 % 2`?

| Passo | Operação feita | Por quê | Expressão depois do passo |
| --- | --- | --- | --- |
| 0 | (expressão original) | | `20 - 4 * 3 + 10 / 4 % 2` |
| 1 | `4 * 3 = 12` | `*`, `/` e `%` vêm antes; entre eles, da esquerda para a direita, o `*` é o primeiro | `20 - 12 + 10 / 4 % 2` |
| 2 | `10 / 4 = 2` | Próximo da 2ª prioridade; divisão entre inteiros | `20 - 12 + 2 % 2` |
| 3 | `2 % 2 = 0` | Último da 2ª prioridade | `20 - 12 + 0` |
| 4 | `20 - 12 = 8` | Agora `+` e `-`, da esquerda para a direita | `8 + 0` |
| 5 | `8 + 0 = 8` | Última operação | `8` |

Resultado: **8**. Os dois cuidados: `10 / 4` é `2` (e não 2.5), porque os dois são inteiros; e o `%` foi feito **depois** da divisão, porque eles têm a mesma prioridade e a divisão está mais à esquerda.

### Teste 2 – Conversão de segundos

O programa do Exemplo 4.4, com `totalSegundos = 7384`:

| Passo | Comando | totalSegundos | horas | resto | minutos | segundos | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `inteiro totalSegundos = 7384` | 7384 | | | | | |
| 2 | `horas = totalSegundos / 3600` | 7384 | 2 | | | | |
| 3 | `resto = totalSegundos % 3600` | 7384 | 2 | 184 | | | |
| 4 | `minutos = resto / 60` | 7384 | 2 | 184 | 3 | | |
| 5 | `segundos = resto % 60` | 7384 | 2 | 184 | 3 | 4 | |
| 6 | os dois `escreva` | 7384 | 2 | 184 | 3 | 4 | `7384 segundos = 2h 3min 4s` |

Conferência: 2 × 3600 + 3 × 60 + 4 = 7200 + 180 + 4 = 7384. Bateu. Essa "conta de volta" é a melhor forma de conferir uma conversão.

### Teste 3 – Atualizando uma variável

```portugol
programa
{
	funcao inicio()
	{
		inteiro estoque = 20
		estoque -= 6
		estoque++
		estoque *= 2
		estoque = estoque / 3
		escreva(estoque, "\n")
	}
}
```

| Passo | Comando | Conta feita | estoque | Saída |
| --- | --- | --- | --- | --- |
| 1 | `inteiro estoque = 20` | | 20 | |
| 2 | `estoque -= 6` | 20 − 6 | 14 | |
| 3 | `estoque++` | 14 + 1 | 15 | |
| 4 | `estoque *= 2` | 15 × 2 | 30 | |
| 5 | `estoque = estoque / 3` | 30 / 3 | 10 | |
| 6 | `escreva(estoque, "\n")` | | 10 | `10` |

---

## Erros comuns

**1. Esquecer os parênteses na média.**
`media = n1 + n2 + n3 / 3`. Só a última nota é dividida.
**Como corrigir:** `media = (n1 + n2 + n3) / 3`.

**2. Achar que a variável `real` salva uma divisão entre inteiros.**
O Caio fez `inteiro soma = 23` e `real media = soma / 3`. Esperava `7.666...`, recebeu `7.0`.
**Como corrigir:** faça pelo menos um operando ser real: `media = soma / 3.0`.

**3. Usar `x` ou `·` para multiplicar.**
`area = base x altura`.
**Como corrigir:** `area = base * altura`.

**4. Usar `^` para potência.**
`quadrado = lado ^ 2` não existe no Portugol.
**Como corrigir:** `quadrado = lado * lado`.

**5. Usar `%` como porcentagem.**
O Caio quis 10% de desconto e escreveu `desconto = preco % 10`. Isso dá o **resto** da divisão (e nem funciona se o preço for `real`).
**Como corrigir:** porcentagem é multiplicação: `desconto = preco * 10 / 100` ou `desconto = preco * 0.10`.

**6. Colchetes e chaves nas contas.**
`[(a + b) * 2] / 4`.
**Como corrigir:** use só parênteses: `((a + b) * 2) / 4`.

**7. Somar textos que parecem números.**
`"7" + "8"` dá `"78"`.
**Como corrigir:** números de verdade vão sem aspas e em variáveis `inteiro` ou `real`.

**8. Esquecer o espaço na concatenação.**
`nome + sobrenome` dá `BeatrizSouza`.
**Como corrigir:** `nome + " " + sobrenome`.

**9. Escrever a conta "ao contrário".**
`nome + " " + sobrenome = nomeCompleto`. Do lado esquerdo do `=` só pode haver **uma variável**.
**Como corrigir:** `nomeCompleto = nome + " " + sobrenome`.

---

## Para pensar

Antes de executar, anote o que você acha que aparece em cada linha.

```portugol
programa
{
	funcao inicio()
	{
		inteiro a = 7, b = 2
		real r1, r2, r3

		r1 = a / b
		r2 = a / 2.0
		r3 = (a + b) / 2

		escreva(r1, "\n")
		escreva(r2, "\n")
		escreva(r3, "\n")
		escreva(a % b, " ", b % a, "\n")
	}
}
```

Pergunta extra: o que muda em `r3` se a linha for `r3 = (a + b) / 2.0`? (Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Calcule o valor de cada expressão, considerando que todos os números sem ponto são `inteiro`:

a) `17 / 5` b) `17 % 5` c) `17.0 / 5` d) `5 / 17` e) `5 % 17` f) `100 % 10` g) `9 / 2 * 2` h) `9 * 2 / 2`

**2.** Calcule, mostrando a ordem das operações:

a) `3 + 4 * 2` b) `(3 + 4) * 2` c) `20 / 4 / 5` d) `20 / (4 / 2)` e) `10 - 2 - 3` f) `10 - (2 - 3)`

**3.** Reescreva cada linha usando um atalho (`++`, `--`, `+=`, `-=`, `*=`, `/=`):

a) `pontos = pontos + 10` b) `vidas = vidas - 1` c) `saldo = saldo - 25` d) `nivel = nivel + 1` e) `bonus = bonus * 3`

**4.** Diga o que é mostrado em cada `escreva`:

a) `escreva("2" + "2")` b) `escreva(2 + 2)` c) `escreva("2 + 2")` d) `escreva("Soma: " + (2 + 2))`

### Aplicação

**5.** Faça um programa que calcule e mostre a média **ponderada** da Bia, com nota1 = 6.0 (peso 2) e nota2 = 9.0 (peso 3). A fórmula é `(nota1 * 2 + nota2 * 3) / 5`. Confira: o resultado deve ser 7.8.

**6.** Uma pizza tem 8 fatias. Faça um programa que, para 30 alunos, mostre quantas pizzas **inteiras** são necessárias para que cada aluno coma 1 fatia e quantas fatias vão sobrar. (Dica: pense primeiro em quantas pizzas completas os 30 alunos consomem e quantas fatias ficam faltando.)

**7.** Faça um programa que calcule o preço final de um tênis de R$ 250.00 com 15% de desconto, mostrando o valor do desconto e o preço final.

**8.** Faça um programa que guarde um número de três dígitos (por exemplo, 472) e mostre cada dígito separado: `Centena: 4`, `Dezena: 7`, `Unidade: 2`. Use apenas `/` e `%`.

**9.** Faça um programa que monte, numa variável `cadeia`, a frase `Bia tirou 8 na prova de Lógica` a partir das variáveis `nome = "Bia"`, `nota = 8` e `disciplina = "Lógica"`, usando concatenação com `+`. Depois, mostre a variável.

### Desafio

**10.** Converta 1000 dias em **anos**, **semanas** e **dias**, considerando que todo ano tem 365 dias. Faça o teste de mesa e confira com a "conta de volta".

**11.** O Caio fez um programa para converter graus Celsius em Fahrenheit e testou com 25 °C. Esperava 77, mas o programa mostrou 57. Encontre o erro, explique-o usando a precedência e corrija.

```portugol
programa
{
	funcao inicio()
	{
		inteiro celsius = 25
		inteiro fahrenheit
		fahrenheit = celsius * (9 / 5) + 32
		escreva(fahrenheit, "\n")
	}
}
```

> **Dica:** faça a conta à mão primeiro: 25 °C deveria dar quanto? Depois, faça o teste de mesa da expressão, uma operação por passo.

**12.** Sem executar, descubra o valor final de `x`:

```portugol
programa
{
	funcao inicio()
	{
		inteiro x = 5
		x += x * 2
		x = x % 4 + x / 4
		x--
		escreva(x, "\n")
	}
}
```

**13.** O número de um ônibus escolar tem 4 dígitos. Faça um programa que calcule a **soma dos dígitos** de um número de 4 dígitos (por exemplo, 2026 → 2 + 0 + 2 + 6 = 10), usando só `/`, `%` e variáveis.

---

## Problemas estilo olimpíada

Assim como no capítulo 3, os valores começam fixos no código. Troque-os pelos valores de cada exemplo para testar. No capítulo 5, você vai transformar estas soluções em programas que leem a entrada, prontos para um juiz automático.

### Problema 1 – Pacotes de figurinhas

A papelaria da escola recebeu uma caixa com **F** figurinhas soltas e vai montar pacotes com **P** figurinhas cada. Só pacotes **completos** são vendidos; as figurinhas que sobrarem viram brinde.

- **Tarefa:** calcular quantos pacotes completos podem ser montados e quantas figurinhas sobram.
- **Entrada:** os inteiros `F` e `P`, guardados em variáveis no início do programa.
- **Saída:** uma linha com dois inteiros separados por um espaço: o número de pacotes completos e o número de figurinhas que sobram.
- **Restrições:** 0 ≤ F ≤ 1 000 000; 1 ≤ P ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `F = 23`, `P = 5` | `4 3` |
| 2 | `F = 40`, `P = 8` | `5 0` |
| 3 | `F = 3`, `P = 10` | `0 3` |

> **Dica:** "quantos cabem" e "quanto sobra" são as duas operações da seção 4.5.

### Problema 2 – Relógio da escola

O relógio digital do pátio só sabe contar **segundos** desde o começo do dia. O técnico de informática pediu à turma 1A um programa que converta esse número em horas, minutos e segundos.

- **Tarefa:** converter `S` segundos em horas, minutos e segundos.
- **Entrada:** o inteiro `S`, guardado numa variável no início do programa.
- **Saída:** uma linha com três inteiros separados por `:`, na ordem horas, minutos e segundos, **sem zeros à esquerda**.
- **Restrições:** 0 ≤ S < 86 400 (um dia tem 86 400 segundos).

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `S = 3725` | `1:2:5` |
| 2 | `S = 45296` | `12:34:56` |
| 3 | `S = 59` | `0:0:59` |

> **Dica:** o formato pede `:` entre os números e nenhum espaço. Monte a saída com um único `escreva` e confira cada caractere.

---

## Resumo do capítulo

- Os operadores aritméticos são `+`, `-`, `*`, `/` e `%` (resto). Não há operador de potência: use multiplicações.
- **Divisão entre inteiros** descarta a parte decimal: `7 / 2 = 3`. Basta um operando real para a divisão ser real: `7.0 / 2 = 3.5`. Guardar o resultado numa variável `real` **não** muda o tipo da divisão.
- O `%` dá o **resto** da divisão inteira e só funciona com inteiros. Com `/` e `%`, você resolve problemas de "quantos cabem" e "quanto sobra".
- **Precedência:** primeiro parênteses; depois `*`, `/`, `%`; por último `+`, `-`. Operadores de mesma prioridade são feitos da esquerda para a direita.
- Parênteses mudam a ordem das contas. Na dúvida, use-os.
- `x++`, `x--`, `x += n`, `x -= n`, `x *= n` e `x /= n` são atalhos para atualizar uma variável a partir do próprio valor.
- Com cadeias, o `+` **concatena** (junta) textos. Números são convertidos em texto quando somados a uma cadeia.
- O teste de mesa de uma expressão resolve **uma operação por passo**, na ordem da precedência. Para conferir uma conversão, faça a "conta de volta".

---

## Gabarito comentado

**Para pensar.** A saída é:

```text
3.0
3.5
4.0
1 2
```

| Passo | Comando | Conta feita | r1 | r2 | r3 | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `r1 = a / b` | `7 / 2 = 3` (inteiros) | 3.0 | | | |
| 2 | `r2 = a / 2.0` | `7 / 2.0 = 3.5` (um real) | 3.0 | 3.5 | | |
| 3 | `r3 = (a + b) / 2` | `9 / 2 = 4` (inteiros) | 3.0 | 3.5 | 4.0 | |
| 4 | três `escreva` | | 3.0 | 3.5 | 4.0 | `3.0`, `3.5`, `4.0` |
| 5 | `escreva(a % b, " ", b % a, "\n")` | `7 % 2 = 1`; `2 % 7 = 2` | 3.0 | 3.5 | 4.0 | `1 2` |

`r1` e `r3` são `real`, mas as contas foram feitas só com inteiros, então a parte decimal se perdeu **antes** de chegar à variável. E `2 % 7 = 2`: quando o dividendo é menor que o divisor, o quociente é 0 e o resto é o próprio dividendo. Com `r3 = (a + b) / 2.0`, a divisão passa a ser real, e `r3` vale `4.5`.

**1.** a) `3` b) `2` c) `3.4` d) `0` e) `5` f) `0` g) `8` (primeiro `9 / 2 = 4`, depois `4 * 2 = 8`) h) `9` (primeiro `9 * 2 = 18`, depois `18 / 2 = 9`). Os itens g e h mostram que, com divisão inteira, a **ordem** das operações muda o resultado.

**2.** a) `4 * 2 = 8`; `3 + 8 = 11`. b) `3 + 4 = 7`; `7 * 2 = 14`. c) `20 / 4 = 5`; `5 / 5 = 1` (da esquerda para a direita). d) `4 / 2 = 2`; `20 / 2 = 10`. e) `10 - 2 = 8`; `8 - 3 = 5`. f) `2 - 3 = -1`; `10 - (-1) = 11`.

**3.** a) `pontos += 10` b) `vidas--` (ou `vidas -= 1`) c) `saldo -= 25` d) `nivel++` e) `bonus *= 3`

**4.** a) `22`: são textos, e o `+` junta. b) `4`: são números, e o `+` soma. c) `2 + 2`: está entre aspas, é só texto. d) `Soma: 4`: os parênteses fazem a soma primeiro, e depois o 4 é juntado ao texto.

**5.**

```portugol
programa
{
	funcao inicio()
	{
		real nota1 = 6.0, nota2 = 9.0
		real media

		media = (nota1 * 2 + nota2 * 3) / 5

		escreva("Média ponderada: ", media, "\n")
	}
}
```

Conta: `(12.0 + 27.0) / 5 = 39.0 / 5 = 7.8`. Os parênteses são indispensáveis: sem eles, só `nota2 * 3` seria dividido por 5. As multiplicações não precisam de parênteses, porque já têm prioridade sobre a soma.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		const inteiro FATIAS_POR_PIZZA = 8
		inteiro alunos = 30
		inteiro pizzas, sobra

		// (alunos + 7) / 8 arredonda a divisão "para cima"
		pizzas = (alunos + FATIAS_POR_PIZZA - 1) / FATIAS_POR_PIZZA
		sobra = pizzas * FATIAS_POR_PIZZA - alunos

		escreva("Pizzas: ", pizzas, "\n")
		escreva("Fatias que sobram: ", sobra, "\n")
	}
}
```

Saída: `Pizzas: 4` e `Fatias que sobram: 2`. Comentário: `30 / 8 = 3` pizzas completas não bastam (faltariam 6 fatias). Somar `FATIAS_POR_PIZZA - 1` antes de dividir é um truque clássico para **arredondar a divisão inteira para cima** sem usar decisões: `(30 + 7) / 8 = 37 / 8 = 4`. Se fossem 32 alunos, `(32 + 7) / 8 = 4` também, sem pizza a mais. Uma solução com decisão ("se sobrar alguém, mais uma pizza") também é correta, e você vai saber escrevê-la no capítulo 6.

**7.**

```portugol
programa
{
	funcao inicio()
	{
		real preco = 250.0
		real percentual = 15.0
		real desconto, precoFinal

		desconto = preco * percentual / 100
		precoFinal = preco - desconto

		escreva("Desconto: R$ ", desconto, "\n")
		escreva("Preço final: R$ ", precoFinal, "\n")
	}
}
```

Saída: `Desconto: R$ 37.5` e `Preço final: R$ 212.5`.

**8.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero = 472
		inteiro centena, dezena, unidade

		centena = numero / 100
		dezena = numero / 10 % 10
		unidade = numero % 10

		escreva("Centena: ", centena, "\n")
		escreva("Dezena: ", dezena, "\n")
		escreva("Unidade: ", unidade, "\n")
	}
}
```

Comentário: `472 / 10 = 47` e `47 % 10 = 7`. Como `/` e `%` têm a mesma prioridade, `numero / 10 % 10` é feito da esquerda para a direita, exatamente nessa ordem.

**9.**

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome = "Bia"
		inteiro nota = 8
		cadeia disciplina = "Lógica"
		cadeia frase

		frase = nome + " tirou " + nota + " na prova de " + disciplina

		escreva(frase, "\n")
	}
}
```

**10.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro totalDias = 1000
		inteiro anos, semanas, dias, resto

		anos = totalDias / 365
		resto = totalDias % 365
		semanas = resto / 7
		dias = resto % 7

		escreva(anos, " anos, ", semanas, " semanas e ", dias, " dias\n")
	}
}
```

| Passo | Comando | totalDias | anos | resto | semanas | dias |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `inteiro totalDias = 1000` | 1000 | | | | |
| 2 | `anos = totalDias / 365` | 1000 | 2 | | | |
| 3 | `resto = totalDias % 365` | 1000 | 2 | 270 | | |
| 4 | `semanas = resto / 7` | 1000 | 2 | 270 | 38 | |
| 5 | `dias = resto % 7` | 1000 | 2 | 270 | 38 | 4 |

Saída: `2 anos, 38 semanas e 4 dias`. Conta de volta: 2 × 365 + 38 × 7 + 4 = 730 + 266 + 4 = 1000.

**11.** A conta certa é `25 × 9 / 5 + 32 = 45 + 32 = 77`. O programa do Caio fez:

| Passo | Operação feita | Expressão depois do passo |
| --- | --- | --- |
| 0 | (expressão original) | `celsius * (9 / 5) + 32` |
| 1 | `9 / 5 = 1` (parênteses primeiro; divisão entre inteiros) | `25 * 1 + 32` |
| 2 | `25 * 1 = 25` | `25 + 32` |
| 3 | `25 + 32 = 57` | `57` |

O erro está nos parênteses em volta de `9 / 5`: eles obrigam essa divisão a ser feita primeiro, e, como 9 e 5 são inteiros, o resultado é 1 (e não 1.8). A fórmula da matemática está certa; o problema é a divisão inteira. Há duas correções. Tirar os parênteses, `celsius * 9 / 5 + 32`, faz a multiplicação primeiro (`225 / 5 = 45`, divisão exata) e dá 77, mas continua perdendo a parte decimal para temperaturas como 26 °C. A correção mais segura usa reais:

```portugol
programa
{
	funcao inicio()
	{
		real celsius = 25.0
		real fahrenheit
		fahrenheit = celsius * 9.0 / 5.0 + 32.0
		escreva(fahrenheit, "\n")
	}
}
```

Ela mostra `77.0`, e com 26 °C mostraria `78.8`.

**12.** `x` termina valendo **5**.

| Passo | Comando | Conta feita | x |
| --- | --- | --- | --- |
| 1 | `inteiro x = 5` | | 5 |
| 2 | `x += x * 2` | `5 + (5 * 2) = 15` | 15 |
| 3 | `x = x % 4 + x / 4` | `15 % 4 = 3`; `15 / 4 = 3`; `3 + 3 = 6` | 6 |
| 4 | `x--` | `6 - 1` | 5 |

No passo 2, `x += x * 2` significa `x = x + (x * 2)`: o lado direito inteiro é calculado antes.

**13.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero = 2026
		inteiro d1, d2, d3, d4, soma

		d1 = numero / 1000          // milhar
		d2 = numero / 100 % 10      // centena
		d3 = numero / 10 % 10       // dezena
		d4 = numero % 10            // unidade
		soma = d1 + d2 + d3 + d4

		escreva("Soma dos dígitos de ", numero, ": ", soma, "\n")
	}
}
```

Saída: `Soma dos dígitos de 2026: 10`. Comentário: no capítulo 9, com repetição, você vai fazer isso para números com **qualquer** quantidade de dígitos.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		// valores do exemplo 1
		inteiro F = 23
		inteiro P = 5
		inteiro pacotes, sobra

		pacotes = F / P
		sobra = F % P

		escreva(pacotes, " ", sobra, "\n")
	}
}
```

| Passo | Comando | F | P | pacotes | sobra | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | declarações | 23 | 5 | | | |
| 2 | `pacotes = F / P` | 23 | 5 | 4 | | |
| 3 | `sobra = F % P` | 23 | 5 | 4 | 3 | |
| 4 | `escreva(pacotes, " ", sobra, "\n")` | 23 | 5 | 4 | 3 | `4 3` |

Exemplo 2: `40 / 8 = 5` e `40 % 8 = 0`. Exemplo 3: `3 / 10 = 0` e `3 % 10 = 3`, o caso em que não dá para montar nenhum pacote. Conta de volta: `pacotes * P + sobra` sempre dá `F`.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		// valor do exemplo 2
		inteiro S = 45296
		inteiro h, m, seg, resto

		h = S / 3600
		resto = S % 3600
		m = resto / 60
		seg = resto % 60

		escreva(h, ":", m, ":", seg, "\n")
	}
}
```

| Passo | Comando | S | h | resto | m | seg | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `inteiro S = 45296` | 45296 | | | | | |
| 2 | `h = S / 3600` | 45296 | 12 | | | | |
| 3 | `resto = S % 3600` | 45296 | 12 | 2096 | | | |
| 4 | `m = resto / 60` | 45296 | 12 | 2096 | 34 | | |
| 5 | `seg = resto % 60` | 45296 | 12 | 2096 | 34 | 56 | |
| 6 | `escreva(...)` | 45296 | 12 | 2096 | 34 | 56 | `12:34:56` |

Conta de volta: 12 × 3600 + 34 × 60 + 56 = 43 200 + 2 040 + 56 = 45 296. Comentário: a restrição "sem zeros à esquerda" foi colocada de propósito. Mostrar `00:00:59` exige decidir se o número é menor que 10, o que você vai aprender no capítulo 6.
