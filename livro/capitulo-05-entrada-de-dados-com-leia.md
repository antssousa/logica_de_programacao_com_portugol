# Capítulo 5 – Entrada de dados com leia

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Usar o comando `leia` para receber valores digitados pelo usuário, em variáveis de qualquer tipo.
2. Combinar `escreva` e `leia` para que o programa explique ao usuário o que ele deve digitar.
3. Construir programas completos com as três etapas: entrada, processamento e saída.
4. Adaptar um programa ao formato de olimpíada: ler sem mensagens e mostrar só o que o enunciado pede.
5. Fazer o teste de mesa de um programa com leitura, registrando os valores digitados.

---

## Situação-problema: um programa por aluno?

O Sistema de Notas da Turma 1A já calcula a média da Bia corretamente. A professora Helena testou e gostou. Depois, fez uma pergunta:

> — E a média do Caio? E a dos outros 33 alunos?

A Bia olhou para o código:

```portugol
programa
{
	funcao inicio()
	{
		real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5
		real media = (nota1 + nota2 + nota3) / 3
		escreva("Média: ", media, "\n")
	}
}
```

> — Para calcular a média do Caio, eu teria que abrir o programa, trocar os três números, executar, depois trocar de novo para o próximo aluno...

> — Ou seja, quem usa o programa precisaria saber programar — disse a professora. — Imagina se, para usar o aplicativo do banco, você tivesse que editar o código dele!

O que falta é o programa **perguntar** as notas a quem está usando. Até agora, os valores vinham **de dentro** do código. Neste capítulo, eles vão vir **de fora**, do teclado. É a parte que faltava no esquema **entrada, processamento e saída** do capítulo 1.

---

## 5.1 O programa conversando com o usuário

Pense num caixa eletrônico. Ele **mostra** uma mensagem ("Digite sua senha"), **espera** você digitar e **usa** o que você digitou. Um programa interativo funciona igual:

```mermaid
flowchart LR
    A["escreva<br/>pergunta ao usuário"] --> B["leia<br/>espera a resposta e guarda numa variável"] --> C["processamento<br/>usa o valor guardado"] --> D["escreva<br/>mostra o resultado"]
```

O comando **`leia`** faz o programa **parar e esperar** até o usuário digitar um valor no console e apertar **Enter**. O valor digitado é guardado na variável que está entre os parênteses.

**Exemplo 5.1 – Primeira leitura**

```portugol
programa
{
	funcao inicio()
	{
		inteiro presentes

		leia(presentes)

		escreva("Hoje vieram ", presentes, " alunos.\n")
	}
}
```

Ao executar, o console fica **vazio**, com o cursor piscando. O programa está parado no `leia`, esperando. Se o usuário digitar `32` e apertar Enter:

```text
32
Hoje vieram 32 alunos.
```

A primeira linha é o que o **usuário** digitou (o próprio console mostra enquanto ele digita). A segunda é o que o **programa** mostrou.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `inteiro presentes` | Cria a gaveta que vai receber o valor digitado. A variável precisa existir **antes** do `leia`. |
| `leia(presentes)` | Para a execução, espera o usuário digitar e apertar Enter, e guarda o valor em `presentes`. É como uma atribuição, só que o valor vem do teclado. |
| `escreva(...)` | Usa o valor que foi lido. |

> **Atenção:** o `leia` só funciona com **variáveis**. `leia(32)` ou `leia("nome")` não fazem sentido: não dá para guardar algo dentro de um número ou de um texto fixo. E constantes também não podem ser lidas, porque o valor delas não muda.

---

## 5.2 leia com cada tipo de dado

O `leia` funciona com os cinco tipos do capítulo 3. O que o usuário precisa digitar depende do tipo da variável:

| Tipo da variável | O que o usuário digita | Exemplo de digitação |
| --- | --- | --- |
| `inteiro` | Um número sem parte decimal | `15` |
| `real` | Um número, com **ponto** decimal | `8.5` |
| `caracter` | Um único caractere | `M` |
| `cadeia` | Um texto (sem aspas) | `Beatriz Souza` |
| `logico` | A palavra `verdadeiro` ou `falso` | `verdadeiro` |

**Exemplo 5.2 – Ficha com leitura**

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome
		inteiro idade
		real altura
		caracter turno

		leia(nome)
		leia(idade)
		leia(altura)
		leia(turno)

		escreva("Nome: ", nome, "\n")
		escreva("Idade: ", idade, "\n")
		escreva("Altura: ", altura, "\n")
		escreva("Turno: ", turno, "\n")
	}
}
```

Uma execução possível (as quatro primeiras linhas foram digitadas pelo usuário):

```text
Beatriz Souza
15
1.62
M
Nome: Beatriz Souza
Idade: 15
Altura: 1.62
Turno: M
```

Repare em dois detalhes:

- Cada `leia` espera **um Enter**. Neste livro, cada valor é digitado numa linha.
- Na digitação, o texto vai **sem aspas**. As aspas são só para escrever cadeias **dentro do código**.

> **Atenção:** se o tipo do valor digitado não combina com a variável (por exemplo, `quinze` numa variável `inteiro`), o Portugol Studio mostra um erro. E, para números reais, digite com **ponto**: `8.5`, e não `8,5`.

> **Dica:** um `real` aceita um número digitado sem parte decimal: se o usuário digitar `8` numa variável `real`, ela guarda `8.0`.

---

## 5.3 A pergunta antes da leitura

O Exemplo 5.2 funciona, mas imagine a cena: o usuário executa e vê o console vazio, com o cursor piscando. O que ele deve digitar? O nome? A idade? Em que ordem?

Um bom programa sempre **avisa** o que espera antes de cada leitura. Por isso, quase todo `leia` vem logo depois de um `escreva` com uma pergunta:

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome
		inteiro idade

		escreva("Qual é o seu nome? ")
		leia(nome)
		escreva("Quantos anos você tem? ")
		leia(idade)

		escreva("Olá, ", nome, "! Você tem ", idade, " anos.\n")
	}
}
```

```text
Qual é o seu nome? Bia
Quantos anos você tem? 15
Olá, Bia! Você tem 15 anos.
```

Três cuidados que fazem diferença:

1. **Termine a pergunta com um espaço e sem `\n`.** Assim, o usuário digita na **mesma linha** da pergunta, logo depois do espaço, como na saída acima. Com `\n`, ele digitaria na linha de baixo, o que também funciona, mas fica menos natural.
2. **Seja específico.** "Digite a 1ª nota (0 a 10): " é melhor que "Digite um valor: ".
3. **Respeite a ordem.** A pergunta vem **antes** do `leia`. Se vier depois, o usuário só vê a pergunta quando já respondeu.

> **Curiosidade:** a mensagem que pede um dado ao usuário se chama, em inglês, *prompt*. É a mesma palavra usada para o texto que você digita para pedir algo a um assistente de inteligência artificial.

---

## 5.4 Entrada, processamento e saída

Agora o Sistema de Notas pode funcionar para qualquer aluno. Veja como a Bia organizou o programa nas três etapas do capítulo 1, usando comentários para separar cada uma.

**Exemplo 5.3 – Boletim com leitura**

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 7.0

		cadeia nome
		real nota1, nota2, nota3
		real media

		// ===== ENTRADA =====
		escreva("Nome do aluno: ")
		leia(nome)
		escreva("1ª nota: ")
		leia(nota1)
		escreva("2ª nota: ")
		leia(nota2)
		escreva("3ª nota: ")
		leia(nota3)

		// ===== PROCESSAMENTO =====
		media = (nota1 + nota2 + nota3) / 3

		// ===== SAÍDA =====
		escreva("\n----- BOLETIM -----\n")
		escreva("Aluno: ", nome, "\n")
		escreva("Notas: ", nota1, " | ", nota2, " | ", nota3, "\n")
		escreva("Média: ", media, "\n")
		escreva("Média mínima para aprovação: ", MEDIA_MINIMA, "\n")
	}
}
```

Uma execução, com as notas da Bia:

```text
Nome do aluno: Bia
1ª nota: 6.5
2ª nota: 8.0
3ª nota: 9.5

----- BOLETIM -----
Aluno: Bia
Notas: 6.5 | 8.0 | 9.5
Média: 8.0
Média mínima para aprovação: 7.0
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `const real MEDIA_MINIMA = 7.0` | Constante do capítulo 3. Ainda só é mostrada; no capítulo 6, ela vai decidir se o aluno foi aprovado. |
| `cadeia nome` e `real nota1, nota2, nota3` | Gavetas para os dados de **entrada**. |
| `real media` | Gaveta para o resultado do **processamento**. |
| `escreva("Nome do aluno: ")` + `leia(nome)` | O par pergunta + leitura. Sem `\n`, o usuário digita na mesma linha. |
| Os outros três pares | Mesma ideia, um para cada nota. |
| `media = (nota1 + nota2 + nota3) / 3` | O processamento: a fórmula com parênteses do capítulo 4. Como as notas são `real`, a divisão também é real. |
| `escreva("\n----- BOLETIM -----\n")` | O `\n` do começo deixa uma linha em branco entre as perguntas e o boletim. |
| Os demais `escreva` | A saída, com textos e variáveis. |

> **Atenção:** com outras notas, a média pode ter muitas casas decimais. Com 7.0, 8.0 e 8.0, por exemplo, ela vale 7.666..., e o Portugol Studio mostra algo como `7.666666666666667`. Arredondar para uma ou duas casas fica para o capítulo 14, com a biblioteca `Matematica`.

> **Dica:** separar o código em **entrada**, **processamento** e **saída** com comentários é um hábito que facilita muito encontrar erros. Se a média saiu errada, você sabe que o problema está no bloco do processamento (ou nos dados que entraram).

---

## 5.5 Entrada e saída no estilo olimpíada

Nas olimpíadas de programação, quem "usa" o seu programa não é uma pessoa: é o **juiz automático** (capítulo 2). Ele digita a entrada do teste no lugar do usuário e compara a saída do programa com a resposta esperada, **caractere por caractere**. Isso muda duas regras:

1. **Não escreva mensagens antes da leitura.** O juiz não lê o `"Nome do aluno: "`. Para ele, esse texto é saída, e saída que não estava na resposta esperada. Resultado: resposta errada.
2. **Mostre só o que o enunciado pede**, no formato exato. Nada de "A média é", a não ser que o enunciado peça.

Veja o boletim reescrito para um problema que diz: *"A entrada tem três números reais, um por linha. A saída é uma linha com a média."*

**Exemplo 5.4 – Média no formato de olimpíada**

```portugol
programa
{
	funcao inicio()
	{
		real nota1, nota2, nota3, media

		leia(nota1)
		leia(nota2)
		leia(nota3)

		media = (nota1 + nota2 + nota3) / 3

		escreva(media, "\n")
	}
}
```

| Entrada | Saída |
| --- | --- |
| `6.5`<br>`8.0`<br>`9.5` | `8.0` |

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `real nota1, nota2, nota3, media` | As mesmas variáveis de antes. |
| Os três `leia` | Leitura **sem** `escreva` antes: o juiz já sabe o que digitar. |
| `media = ...` | Processamento idêntico ao do Exemplo 5.3. A lógica não mudou. |
| `escreva(media, "\n")` | Só o número pedido, seguido de quebra de linha. Sem rótulo, sem enfeite. |

Compare os dois exemplos: o **processamento é o mesmo**. O que muda é a "conversa" com quem usa o programa. Para uma pessoa, mensagens claras; para um juiz, só os dados.

> **Atenção:** neste livro, a entrada dos problemas de olimpíada sempre traz **um valor por linha**, porque cada `leia` do Portugol Studio espera um Enter. Em olimpíadas reais, é comum vários valores virem na mesma linha, separados por espaço. Quando você estiver programando em outras linguagens, como o JavaScript da Parte V, vai aprender a separar esses valores.

---

## Testes de mesa

Num programa com `leia`, o teste de mesa ganha uma coluna nova: **Entrada digitada**. Antes de começar, escolha os valores que o "usuário" vai digitar, de preferência valores cujo resultado você sabe de cabeça.

### Teste 1 – Leitura das três notas e cálculo da média

O programa do Exemplo 5.3, com as entradas `Caio`, `5.0`, `7.0` e `9.0` (média esperada: 7.0).

| Passo | Comando | Entrada digitada | nome | nota1 | nota2 | nota3 | media | Saída na tela |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `escreva("Nome do aluno: ")` | | | | | | | `Nome do aluno: ` |
| 2 | `leia(nome)` | `Caio` | Caio | | | | | |
| 3 | `escreva("1ª nota: ")` | | Caio | | | | | `1ª nota: ` |
| 4 | `leia(nota1)` | `5.0` | Caio | 5.0 | | | | |
| 5 | `escreva("2ª nota: ")` | | Caio | 5.0 | | | | `2ª nota: ` |
| 6 | `leia(nota2)` | `7.0` | Caio | 5.0 | 7.0 | | | |
| 7 | `escreva("3ª nota: ")` | | Caio | 5.0 | 7.0 | | | `3ª nota: ` |
| 8 | `leia(nota3)` | `9.0` | Caio | 5.0 | 7.0 | 9.0 | | |
| 9 | `media = (nota1 + nota2 + nota3) / 3` | | Caio | 5.0 | 7.0 | 9.0 | 7.0 | |
| 10 | os `escreva` do boletim | | Caio | 5.0 | 7.0 | 9.0 | 7.0 | boletim com `Média: 7.0` |

Os passos 2, 4, 6 e 8 são os únicos em que uma variável recebe valor **de fora**. Repare que, entre um `leia` e outro, a tabela não muda: o `escreva` não mexe na memória.

### Teste 2 – A ordem errada do Caio

O Caio escreveu a pergunta **depois** da leitura:

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade
		leia(idade)
		escreva("Digite sua idade: ")
		escreva("Você tem ", idade, " anos.\n")
	}
}
```

| Passo | Comando | Entrada digitada | idade | O que o usuário vê no console |
| --- | --- | --- | --- | --- |
| 1 | `leia(idade)` | `15` | 15 | (console vazio, o usuário não sabe o que digitar) |
| 2 | `escreva("Digite sua idade: ")` | | 15 | `Digite sua idade: ` (tarde demais!) |
| 3 | `escreva("Você tem ", idade, " anos.\n")` | | 15 | `Digite sua idade: Você tem 15 anos.` |

O programa não tem erro de sintaxe e até mostra a idade certa, mas é confuso de usar: o usuário só sabe o que digitar **se adivinhar**. A correção é trocar a ordem dos passos 1 e 2.

---

## Erros comuns

**1. Usar a variável no leia sem declará-la.**
`leia(nota)` sem `real nota` antes.
**Como corrigir:** declare todas as variáveis no começo da função, com o tipo certo.

**2. Pergunta depois do leia.**
É o erro do Teste 2.
**Como corrigir:** a ordem é sempre `escreva` (pergunta) e depois `leia` (resposta).

**3. Colocar a pergunta dentro do leia.**
O Caio tentou `leia("Digite a nota: ", nota)`, como se o `leia` também mostrasse texto.
**Como corrigir:** o `leia` só recebe variáveis. A pergunta vai num `escreva` separado.

**4. Tipo da variável diferente do que o usuário vai digitar.**
`inteiro nota` e o usuário digita `8.5`.
**Como corrigir:** pense no que pode ser digitado. Nota pode ter parte decimal, então é `real`.

**5. Digitar número real com vírgula.**
O usuário digita `8,5`.
**Como corrigir:** avise na própria pergunta: `escreva("Nota (use ponto, ex.: 8.5): ")`.

**6. Calcular antes de ler.**
`media = (n1 + n2 + n3) / 3` escrito **antes** dos `leia`. A conta usaria gavetas ainda vazias. O Portugol Studio percebe e nem executa: "A variável \"n1\" não foi inicializada".
**Como corrigir:** siga a ordem entrada, processamento, saída. O processamento só pode usar valores que já entraram.

**7. Mensagens no formato de olimpíada.**
`escreva("Digite N: ")` num problema corrigido por juiz automático.
**Como corrigir:** em olimpíada, leia sem mensagens e mostre só o que o enunciado pede.

**8. Esquecer o espaço no fim da pergunta.**
`escreva("Nome:")` faz o texto digitado grudar: `Nome:Bia`.
**Como corrigir:** `escreva("Nome: ")`, com um espaço antes de fechar as aspas.

---

## Para pensar

Suponha que o usuário digite `3` e depois `5`. Sem executar, o que este programa mostra?

```portugol
programa
{
	funcao inicio()
	{
		inteiro x, y
		leia(x)
		leia(y)
		x = x + y
		y = x - y
		x = x - y
		escreva(x, " ", y, "\n")
	}
}
```

E se o usuário digitar `10` e `10`? Que "superpoder" este programa tem?

---

## Exercícios sugeridos

### Fixação

**1.** Para cada dado, escreva a declaração da variável e o par `escreva` + `leia` adequado:

a) a idade do usuário b) o preço de um produto c) o nome da cidade d) o tamanho da camiseta (P, M ou G)

**2.** O programa abaixo tem a ordem dos comandos embaralhada. Reorganize-o para que funcione corretamente.

```text
escreva("Dobro: ", dobro, "\n")
leia(numero)
dobro = numero * 2
escreva("Digite um número: ")
```

**3.** Explique, com suas palavras, por que um programa para olimpíada **não** deve ter mensagens como "Digite um número".

**4.** Para cada par (tipo da variável, valor digitado), diga se a leitura funciona:

a) `inteiro`, `42` b) `inteiro`, `4.2` c) `real`, `42` d) `cadeia`, `42` e) `caracter`, `AB` f) `logico`, `verdadeiro`

### Aplicação

**5.** Faça um programa que leia o primeiro nome e o sobrenome do usuário e mostre o sobrenome, uma vírgula e o primeiro nome. Exemplo: entradas `José` e `Silva`, saída `Silva, José`.

**6.** Faça um programa que leia o ano de nascimento do usuário e o ano atual e mostre quantos anos ele completa no ano atual.

**7.** Faça um programa que leia uma temperatura em graus Celsius e mostre a temperatura em Kelvin (K = C + 273.15) e em Fahrenheit (F = 1.8 × C + 32). Teste com 28 °C: o resultado deve ser 301.15 K e 82.4 °F.

**8.** A cantina vende coxinhas a R$ 5.50. Faça um programa que leia quantas coxinhas o cliente quer e quanto dinheiro ele entregou, e mostre o valor total e o troco.

**9.** Oito pedreiros levam 72 horas para construir um muro. Faça um programa que leia quantos pedreiros estão disponíveis e mostre quantas horas eles vão levar, supondo que todos trabalham no mesmo ritmo. (Dica: 8 pedreiros × 72 horas = 576 "horas de trabalho" no total.) Teste com 2 pedreiros: devem ser 288 horas.

### Desafio

**10.** Faça um programa que leia uma quantia em **segundos** e mostre quantas horas, minutos e segundos ela representa, no formato `h:m:s`. Reaproveite a solução do problema *Relógio da escola* do capítulo 4. O que mudou em relação àquela versão?

**11.** Faça um programa que leia o salário mensal de uma pessoa e quantas horas ela trabalha por dia, e mostre quanto ela ganha por hora, considerando um mês de 22 dias úteis. Faça o teste de mesa com salário 1760.00 e 8 horas por dia.

**12.** O programa abaixo deveria ler dois números inteiros e mostrar a soma e a média deles, mas tem **três** problemas: dois impedem o programa de rodar e um faz a média sair errada. Encontre e corrija.

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro a, b, soma
		real media
		soma = a + b
		escreva("Digite o primeiro número: ")
		leia(a)
		escreva("Digite o segundo número: ")
		leia("b")
		media = soma / 2
		escreva("Soma: ", soma, " Média: ", media, "\n")
	}
}
```

**13.** Transforme o programa do exercício 8 em uma versão **para olimpíada**: a entrada tem dois valores, um por linha (a quantidade de coxinhas, inteiro, e o dinheiro entregue, real), e a saída é uma única linha com o troco.

---

## Problemas estilo olimpíada

A partir deste capítulo, os problemas têm **entrada de verdade**: o seu programa lê os valores com `leia`, sem mensagens, e mostra só o que é pedido. Teste cada exemplo digitando a entrada no console.

### Problema 1 – Ônibus da excursão

A escola vai levar **N** alunos para uma excursão. Cada ônibus fretado leva no máximo **C** alunos sentados, e ninguém pode viajar em pé. A diretora quer saber quantos ônibus precisa contratar.

- **Tarefa:** calcular o menor número de ônibus que leva todos os alunos.
- **Entrada:** duas linhas. A primeira contém o inteiro N, o número de alunos. A segunda contém o inteiro C, a capacidade de cada ônibus.
- **Saída:** uma linha com um inteiro, o número de ônibus.
- **Restrições:** 1 ≤ N ≤ 10 000; 1 ≤ C ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `90`<br>`40` | `3` |
| 2 | `80`<br>`40` | `2` |
| 3 | `1`<br>`50` | `1` |

> **Dica:** `N / C` dá o número de ônibus **cheios**. Se sobrar aluno, é preciso mais um ônibus. Para arredondar a divisão para cima sem usar decisões, some `C - 1` a `N` antes de dividir.

### Problema 2 – Troco na cantina

A máquina de troco da cantina só tem moedas de 1 real (100 centavos), 50, 25, 10, 5 e 1 centavo, em quantidade suficiente. Ela sempre devolve o troco com o **menor número possível de moedas**, usando o máximo possível das moedas maiores primeiro.

- **Tarefa:** dado o troco em centavos, calcular quantas moedas de cada valor a máquina devolve.
- **Entrada:** uma linha com o inteiro V, o valor do troco em centavos.
- **Saída:** uma linha com seis inteiros separados por um espaço: a quantidade de moedas de 100, 50, 25, 10, 5 e 1 centavo, nessa ordem.
- **Restrições:** 0 ≤ V ≤ 100 000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `287` | `2 1 1 1 0 2` |
| 2 | `99` | `0 1 1 2 0 4` |
| 3 | `0` | `0 0 0 0 0 0` |

> **Dica:** é o mesmo padrão das horas, minutos e segundos (capítulo 4): "quantas cabem" com `/` e "quanto sobra" com `%`, de moeda em moeda, da maior para a menor.

---

## Resumo do capítulo

- O comando `leia(variavel)` para o programa, espera o usuário digitar um valor e apertar Enter, e guarda o valor na variável.
- O `leia` funciona com os cinco tipos. Na digitação, cadeias vão sem aspas, e números reais usam **ponto**.
- A variável precisa estar declarada antes do `leia`. Constantes e textos fixos não podem ser lidos.
- Para pessoas, todo `leia` vem depois de um `escreva` com uma pergunta clara, terminada com espaço e sem `\n`.
- Um programa completo segue as etapas **entrada**, **processamento** e **saída**, nessa ordem. Comentários ajudam a separar as três.
- No formato de **olimpíada**, o programa lê sem mensagens e mostra só o que o enunciado pede, no formato exato. O processamento não muda.
- No teste de mesa de um programa com leitura, a coluna **Entrada digitada** registra o que o usuário digitou em cada `leia`.
