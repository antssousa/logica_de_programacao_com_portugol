# Capítulo 3 – Variáveis, tipos e constantes

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Explicar** o que é uma variável usando a analogia das gavetas da memória.
2. **Escolher** o tipo adequado (`inteiro`, `real`, `caracter`, `cadeia` ou `logico`) para cada dado de um problema.
3. **Declarar** variáveis e constantes com nomes válidos e **atribuir** valores a elas.
4. **Mostrar** o valor de variáveis no console, misturando-as com texto no `escreva`.
5. **Acompanhar**, num teste de mesa, como o valor de cada variável muda a cada atribuição.

---

## Situação-problema: a ficha da Bia

O cabeçalho do boletim do capítulo 2 ficou bonito, mas a professora Helena apontou um problema:

> — Bia, o seu programa só serve para a turma 1A, no 1º bimestre. Se eu quiser o boletim de outra turma, vou ter que caçar cada texto no meio do código e trocar. E ainda falta o principal: as **notas**.

A Bia pensou um pouco:

> — Então o programa precisa **guardar** as informações em algum lugar: o nome, a turma, as três notas. E aí o `escreva` mostra o que estiver guardado.

> — Exatamente. Esse "lugar" se chama **variável**.

O Caio, que estava ouvindo, resolveu adiantar o serviço e escreveu:

```portugol erro
programa
{
	funcao inicio()
	{
		nome da aluna = "Beatriz"
		nota 1 = 6,5
		escreva(nome da aluna)
	}
}
```

O Portugol Studio encheu a tela de erros. Neste capítulo você vai descobrir por que **nenhuma** dessas três linhas funciona e como guardar, de forma correta, os dados da ficha da Bia: nome, turma e três notas.

---

## 3.1 Memória como um armário de gavetas

Quando um programa roda, ele usa a **memória** do computador para guardar os dados com que está trabalhando. Imagine a memória como um **armário cheio de gavetas**:

- cada gaveta tem uma **etiqueta** com um nome, como `nome` ou `nota1`;
- cada gaveta só aceita um **tipo** de coisa: uma gaveta de meias não guarda livros;
- cada gaveta guarda **um valor por vez**. Se você colocar algo novo, o que estava lá antes é jogado fora.

Uma **variável** é exatamente isso: uma gaveta da memória, com **nome**, **tipo** e **valor**.

| Gaveta (variável) | Tipo | Valor guardado |
| --- | --- | --- |
| `nome` | cadeia (texto) | `"Beatriz"` |
| `idade` | inteiro | `15` |
| `nota1` | real | `6.5` |

O nome "variável" vem do fato de que o valor **pode variar** durante a execução: a gaveta `nota1` pode começar com `6.5` e, mais adiante, receber `7.0`.

> **Atenção:** a gaveta guarda **só o último valor**. Você já viu isso no "Para pensar" do capítulo 1: depois de `a <- a + b`, o valor antigo de `a` não existe mais.

---

## 3.2 Os cinco tipos do Portugol

Cada variável tem um **tipo**, que diz que espécie de valor ela pode guardar. O Portugol Studio tem cinco tipos básicos:

| Tipo | O que guarda | Exemplos de valores | Usado para |
| --- | --- | --- | --- |
| `inteiro` | Números sem parte decimal, positivos ou negativos | `15`, `0`, `-3`, `2026` | Idade, quantidade de alunos, ano, gols |
| `real` | Números com parte decimal | `6.5`, `8.0`, `-0.75`, `1.80` | Notas, preços, altura, temperatura |
| `caracter` | **Um único** caractere, entre aspas **simples** | `'A'`, `'M'`, `'7'`, `'?'` | Turno (`'M'`, `'T'`, `'N'`), tamanho de camiseta, conceito (`'A'`) |
| `cadeia` | Um texto de qualquer tamanho, entre aspas **duplas** | `"Beatriz"`, `"1A"`, `""` | Nome, turma, endereço, e-mail |
| `logico` | Só dois valores possíveis: `verdadeiro` ou `falso` | `verdadeiro`, `falso` | "Está matriculada?", "Pagou a cantina?" |

Três detalhes que confundem no começo:

- **O separador decimal é o ponto**, e não a vírgula: `6.5`, e não `6,5`. A vírgula, na programação, serve para **separar** coisas (como no `escreva("a", "b")`).
- **`'A'` e `"A"` são diferentes:** com aspas simples é um `caracter`; com aspas duplas é uma `cadeia` que, por acaso, tem uma letra só.
- **`"15"` não é número:** entre aspas, `15` é um texto formado pelos caracteres `1` e `5`. Você não consegue fazer contas com ele.

> **Dica:** para escolher o tipo, faça duas perguntas. **"Vou fazer conta com isso?"** Se não, provavelmente é `cadeia` (o número de telefone, por exemplo, é `cadeia`!). **"Pode ter vírgula?"** Se sim, é `real`; se nunca, é `inteiro`.

---

## 3.3 Declarando variáveis e escolhendo nomes

Antes de usar uma gaveta, você precisa **criá-la**. Isso se chama **declarar** a variável: escrever o tipo e, depois, o nome.

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome
		cadeia turma
		real nota1
		real nota2
		real nota3
	}
}
```

Variáveis do mesmo tipo podem ser declaradas na mesma linha, separadas por vírgula:

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome, turma
		real nota1, nota2, nota3
	}
}
```

Os dois programas fazem a mesma coisa: criam cinco gavetas vazias. Ainda não aparece nada na tela, porque não há nenhum `escreva`.

### Regras para os nomes

O nome de uma variável é um **identificador**. As regras do Portugol Studio são:

| Regra | Válido | Inválido |
| --- | --- | --- |
| Começa com letra (ou `_`) | `nota1`, `_total` | `1nota` |
| Depois, só letras, números e `_` | `nota_final`, `aluno2` | `nota-final`, `nota.final` |
| Sem espaço | `nomeAluno` | `nome aluno` |
| Sem acento nem `ç` | `media`, `opcao` | `média`, `opção` |
| Não pode ser palavra da linguagem | `valor` | `inteiro`, `real`, `programa`, `funcao`, `se` |

Além das regras, há **boas práticas**:

- **Nomes que dizem o que guardam.** `nota1` é melhor que `n1`; `anoNascimento` é muito melhor que `x`.
- **camelCase** para nomes compostos: a primeira palavra em minúscula e as seguintes começando com maiúscula, como uma "corcova de camelo": `anoNascimento`, `nomeDoAluno`, `precoDaCoxinha`.
- O Portugol Studio **diferencia maiúsculas de minúsculas**: `nota`, `Nota` e `NOTA` seriam três variáveis diferentes. Escolha um jeito e mantenha.

> **Atenção:** declare cada variável **uma vez só**. Declarar `real nota1` duas vezes na mesma função é erro: seria como pregar duas etiquetas iguais em gavetas diferentes.

---

## 3.4 Atribuição: colocando valores nas gavetas

Para guardar um valor numa variável, usamos a **atribuição**, com o sinal `=`:

```text
nomeDaVariavel = valor
```

Leia o `=` como **"recebe"**: `nota1 = 6.5` se lê "**nota1 recebe 6.5**". É o mesmo que a seta `<-` do pseudocódigo do capítulo 1.

> **Atenção:** o `=` da programação **não** é o "igual" da matemática. Na matemática, `x = x + 1` é impossível. Na programação, significa "calcule `x + 1` e guarde o resultado em `x`". O lado **direito** é calculado primeiro; o resultado vai para a variável do lado **esquerdo**.

### Atribuindo um valor fixo

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome
		real nota1

		nome = "Beatriz"
		nota1 = 6.5
	}
}
```

### Declarando e atribuindo de uma vez

É muito comum declarar a variável já com um **valor inicial**:

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome = "Beatriz", turma = "1A"
		real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5
	}
}
```

### Atribuindo o valor de outra variável

O lado direito também pode ser **outra variável**. Nesse caso, o valor é **copiado**: as duas gavetas passam a ter o mesmo conteúdo, e cada uma continua independente.

```portugol
programa
{
	funcao inicio()
	{
		real notaProva = 7.5
		real notaRecuperacao

		notaRecuperacao = notaProva   // copia 7.5 para notaRecuperacao
		notaProva = 4.0               // muda só notaProva
	}
}
```

No fim, `notaProva` vale `4.0` e `notaRecuperacao` continua valendo `7.5`. Mudar uma gaveta não muda a outra.

### Tipos combinando

O valor precisa combinar com o tipo da gaveta:

| Atribuição | Funciona? | Por quê |
| --- | --- | --- |
| `inteiro idade = 15` | Sim | Número inteiro em gaveta `inteiro`. |
| `real nota = 8` | Sim | Um inteiro cabe numa gaveta `real`; ela passa a guardar `8.0`. |
| `inteiro idade = 15.5` | Não como você espera | Um número com parte decimal não cabe inteiro numa gaveta `inteiro`. O Portugol Studio mostra um **aviso** ("o valor será truncado") e guarda só `15`: a parte decimal é **cortada**, sem arredondar. |
| `cadeia turma = 1A` | Não | Faltam as aspas: `"1A"`. |
| `caracter turno = "M"` | Não | Aspas duplas formam uma `cadeia`; para `caracter` use `'M'`. |
| `logico pagou = "verdadeiro"` | Não | Com aspas é texto. O valor lógico é `verdadeiro`, sem aspas. |

---

## 3.5 Constantes com const

Alguns valores **nunca mudam** durante o programa. Na escola da Bia, a média para aprovação é sempre 7.0, e cada bimestre tem sempre 3 provas. Para esses casos existem as **constantes**: gavetas trancadas com cadeado, cujo valor é definido uma vez e não pode mais ser alterado.

Declara-se uma constante com a palavra `const` antes do tipo, e o valor é obrigatório na declaração:

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 7.0
		const inteiro QUANTIDADE_PROVAS = 3

		escreva("Para ser aprovado, é preciso média ", MEDIA_MINIMA, "\n")
		escreva("O bimestre tem ", QUANTIDADE_PROVAS, " provas\n")
	}
}
```

```text
Para ser aprovado, é preciso média 7.0
O bimestre tem 3 provas
```

Por convenção, nomes de constantes são escritos **em maiúsculas**, com as palavras separadas por `_`. Assim, só de olhar, você sabe que aquele valor não muda.

Vantagens de usar constantes:

- **Clareza:** `MEDIA_MINIMA` diz o que o número significa; um `7.0` solto no código, não.
- **Manutenção:** se a escola mudar a média para 6.0, você troca **uma** linha, e não cada `7.0` espalhado pelo programa.
- **Segurança:** se, por engano, o código tentar fazer `MEDIA_MINIMA = 5.0`, o Portugol Studio mostra um erro em vez de aceitar.

> **Curiosidade:** as constantes também podem ser declaradas fora da função `inicio`, logo depois de `programa {`. Assim, elas valem para o programa inteiro. Você vai usar isso quando o programa tiver várias funções, no capítulo 15.

---

## 3.6 Mostrando variáveis com escreva

Para mostrar o **valor** de uma variável, escreva o nome dela no `escreva`, **sem aspas**:

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome = "Beatriz"
		escreva(nome)
		escreva("\n")
		escreva("nome")
	}
}
```

```text
Beatriz
nome
```

A diferença é toda das aspas: `nome` (sem aspas) é a **gaveta**, e o `escreva` mostra o que está dentro dela; `"nome"` (com aspas) é o **texto** n-o-m-e.

Como você viu no capítulo 2, o `escreva` aceita vários itens separados por vírgula. Agora eles podem misturar textos e variáveis:

**Exemplo 3.1 – Ficha da aluna**

```portugol
programa
{
	funcao inicio()
	{
		// Dados da aluna
		cadeia nome = "Beatriz Souza"
		cadeia turma = "1A"
		caracter turno = 'M'
		inteiro idade = 15
		logico matriculada = verdadeiro

		// Notas do 1º bimestre
		real nota1 = 6.5
		real nota2 = 8.0
		real nota3 = 9.5

		// Ficha
		escreva("===== FICHA DA ALUNA =====\n")
		escreva("Nome:       ", nome, "\n")
		escreva("Turma:      ", turma, " (turno ", turno, ")\n")
		escreva("Idade:      ", idade, " anos\n")
		escreva("Matriculada: ", matriculada, "\n")
		escreva("Notas:      ", nota1, " | ", nota2, " | ", nota3, "\n")
	}
}
```

Saída:

```text
===== FICHA DA ALUNA =====
Nome:       Beatriz Souza
Turma:      1A (turno M)
Idade:      15 anos
Matriculada: verdadeiro
Notas:      6.5 | 8.0 | 9.5
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `cadeia nome = "Beatriz Souza"` | Cria a gaveta `nome`, do tipo texto, e guarda o nome completo. |
| `cadeia turma = "1A"` | Turma é `cadeia`, e não número: tem letra, e ninguém faz conta com ela. |
| `caracter turno = 'M'` | Um único caractere, com aspas simples: `M` de manhã. |
| `inteiro idade = 15` | Idade em anos completos: número sem vírgula. |
| `logico matriculada = verdadeiro` | Uma resposta de sim ou não. `verdadeiro` vai sem aspas. |
| `real nota1 = 6.5` (e as outras) | Notas podem ter parte decimal, então são `real`. Ponto no lugar da vírgula. |
| `escreva("Nome:       ", nome, "\n")` | Três itens: o rótulo (texto fixo), o **valor** de `nome` e a quebra de linha. |
| `escreva("Turma:      ", turma, " (turno ", turno, ")\n")` | Cinco itens, alternando texto e variáveis. Repare nos espaços **dentro** das aspas: o `escreva` não coloca espaço sozinho entre os itens. |
| `escreva("Matriculada: ", matriculada, "\n")` | Uma variável `logico` aparece como `verdadeiro` ou `falso`. |
| `escreva("Notas:      ", nota1, ...)` | `8.0` aparece com `.0`: o Portugol Studio sempre mostra um `real` com parte decimal. |

### Usando variáveis em contas simples

O lado direito de uma atribuição também pode ser uma conta. Você vai estudar todos os operadores no capítulo 4, mas a subtração da matemática já resolve um problema clássico:

**Exemplo 3.2 – Idade pelo ano de nascimento**

```portugol
programa
{
	funcao inicio()
	{
		inteiro anoAtual = 2026
		inteiro anoNascimento = 2011
		inteiro idade

		idade = anoAtual - anoNascimento

		escreva("Quem nasceu em ", anoNascimento, " faz ", idade, " anos em ", anoAtual, ".\n")
	}
}
```

```text
Quem nasceu em 2011 faz 15 anos em 2026.
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `inteiro anoAtual = 2026` | Ano é número inteiro, e vamos fazer conta com ele. |
| `inteiro anoNascimento = 2011` | Idem. |
| `inteiro idade` | Gaveta criada vazia: o valor ainda vai ser calculado. |
| `idade = anoAtual - anoNascimento` | O lado direito é calculado primeiro (2026 − 2011 = 15) e o resultado vai para `idade`. |
| `escreva(...)` | Mostra textos e três variáveis na mesma frase. |

> **Dica:** "faz 15 anos **em** 2026" está certo, mas a pessoa pode ainda não ter feito aniversário. Para saber a idade exata, o programa precisaria do mês e do dia. Perceber esse tipo de detalhe é **abstração** (capítulo 1): decidir o que importa para o problema.

---

## Testes de mesa

Agora há variáveis, e o teste de mesa volta a ser como o do capítulo 1: uma coluna para cada variável e uma linha para cada comando. Uma célula vazia significa que a variável ainda não recebeu valor; quando uma variável recebe um valor novo, o antigo é riscado da memória (na tabela, ele simplesmente é trocado).

### Teste 1 – Sequência de atribuições

```portugol
programa
{
	funcao inicio()
	{
		inteiro a = 4
		inteiro b
		b = a
		a = 10
		b = b + a
		escreva(a, " ", b, "\n")
	}
}
```

| Passo | Comando | a | b | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | `inteiro a = 4` | 4 | | |
| 2 | `inteiro b` | 4 | (sem valor) | |
| 3 | `b = a` | 4 | 4 | |
| 4 | `a = 10` | 10 | 4 | |
| 5 | `b = b + a` | 10 | 14 | |
| 6 | `escreva(a, " ", b, "\n")` | 10 | 14 | `10 14` |

Dois momentos importantes:

- **Passo 4:** `a` mudou para 10, mas `b` **continuou** 4. O passo 3 copiou o valor; ele não "amarrou" uma variável à outra.
- **Passo 5:** o lado direito (`b + a`) usa os valores **daquele momento**: 4 + 10 = 14.

### Teste 2 – Trocando o valor de duas variáveis

A professora Helena digitou as notas trocadas: `nota1` ficou com a nota da segunda prova e `nota2` com a da primeira. O Caio tentou corrigir assim:

```portugol
programa
{
	funcao inicio()
	{
		real nota1 = 9.0
		real nota2 = 6.0
		nota1 = nota2
		nota2 = nota1
		escreva(nota1, " ", nota2, "\n")
	}
}
```

| Passo | Comando | nota1 | nota2 | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | `real nota1 = 9.0` | 9.0 | | |
| 2 | `real nota2 = 6.0` | 9.0 | 6.0 | |
| 3 | `nota1 = nota2` | 6.0 | 6.0 | |
| 4 | `nota2 = nota1` | 6.0 | 6.0 | |
| 5 | `escreva(...)` | 6.0 | 6.0 | `6.0 6.0` |

O 9.0 **sumiu**! No passo 3, ele foi substituído por 6.0, e não há mais nenhuma gaveta que se lembre dele. A Bia resolveu com uma **variável auxiliar**, que guarda uma cópia antes de o valor ser perdido. É como trocar o conteúdo de dois copos: você precisa de um terceiro copo vazio.

```portugol
programa
{
	funcao inicio()
	{
		real nota1 = 9.0
		real nota2 = 6.0
		real aux

		aux = nota1     // guarda o 9.0 num lugar seguro
		nota1 = nota2   // agora pode sobrescrever nota1
		nota2 = aux     // e recuperar o 9.0
		escreva(nota1, " ", nota2, "\n")
	}
}
```

| Passo | Comando | nota1 | nota2 | aux | Saída na tela |
| --- | --- | --- | --- | --- | --- |
| 1 | `real nota1 = 9.0` | 9.0 | | | |
| 2 | `real nota2 = 6.0` | 9.0 | 6.0 | | |
| 3 | `real aux` | 9.0 | 6.0 | (sem valor) | |
| 4 | `aux = nota1` | 9.0 | 6.0 | 9.0 | |
| 5 | `nota1 = nota2` | 6.0 | 6.0 | 9.0 | |
| 6 | `nota2 = aux` | 6.0 | 9.0 | 9.0 | |
| 7 | `escreva(...)` | 6.0 | 9.0 | 9.0 | `6.0 9.0` |

Agora sim: as notas foram trocadas. A **troca com auxiliar** é uma das técnicas mais usadas da programação. Ela volta nos problemas de olimpíada deste capítulo e, mais tarde, na ordenação de vetores.

---

## Erros comuns

O programa do Caio da situação-problema tinha três erros. Eles e mais alguns:

**1. Nome de variável com espaço.**
`nome da aluna = "Beatriz"`. O Portugol Studio lê `nome`, depois `da`, depois `aluna`, e não entende nada.
**Como corrigir:** junte as palavras em camelCase: `nomeDaAluna`.

**2. Usar a variável sem declará-la.**
Mesmo com o nome certo, `nomeDaAluna = "Beatriz"` sozinho é erro: a gaveta não foi criada.
**Como corrigir:** declare antes, com o tipo: `cadeia nomeDaAluna = "Beatriz"`.

**3. Usar uma variável que ainda não recebeu valor.**
`inteiro total` seguido de `escreva(total)`. O Portugol Studio não executa e avisa: "A variável \"total\" não foi inicializada".
**Como corrigir:** dê um valor à variável (na declaração ou numa atribuição) antes de usá-la.

**4. Vírgula no lugar do ponto decimal.**
`nota1 = 6,5`. Para o Portugol Studio, a vírgula separa coisas: ele entende "6" e depois um "5" sobrando.
**Como corrigir:** `nota1 = 6.5`.

**5. Colocar aspas no nome da variável.**
`escreva("nome")` mostra a palavra `nome`, e não `Beatriz`.
**Como corrigir:** variável vai **sem** aspas: `escreva(nome)`. Texto fixo vai **com** aspas.

**6. Tipo errado para o valor.**
`inteiro altura = 1.65`, `caracter turma = "1A"`, `cadeia idade = 15`. O primeiro é o mais traiçoeiro: o programa roda, só com um aviso, e a altura vira `1`.
**Como corrigir:** altura tem vírgula, então é `real`; `"1A"` tem dois caracteres, então é `cadeia`; idade é número, então é `inteiro` (e sem aspas).

**7. Esquecer os espaços entre os itens do escreva.**
`escreva("Idade:", idade, "anos")` mostra `Idade:15anos`.
**Como corrigir:** coloque os espaços dentro das aspas: `escreva("Idade: ", idade, " anos")`.

**8. Trocar dois valores sem auxiliar.**
É o erro do Teste 2: `a = b` seguido de `b = a` deixa as duas variáveis com o mesmo valor.
**Como corrigir:** use uma terceira variável: `aux = a`, `a = b`, `b = aux`.

**9. Tentar mudar uma constante.**
`MEDIA_MINIMA = 6.0` mais abaixo no código dá erro.
**Como corrigir:** se o valor precisa mudar durante o programa, ele é uma variável, e não uma constante. Se ele mudou só porque a regra da escola mudou, altere o valor **na declaração** da constante.

**10. Escrever acento em nome de variável.**
`real média`.
**Como corrigir:** `real media`. Acento só dentro das aspas.

---

## Para pensar

Sem executar, descubra o que este programa mostra. Faça o teste de mesa no caderno.

```portugol
programa
{
	funcao inicio()
	{
		inteiro x = 1, y = 2, z = 3
		x = y
		y = z
		z = x
		escreva(x, y, z)
	}
}
```

Duas perguntas para guiar: no comando `z = x`, quanto vale `x`, 1 ou 2? E o `escreva` coloca espaços entre os números? (Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Para cada dado, escolha o tipo mais adequado (`inteiro`, `real`, `caracter`, `cadeia` ou `logico`) e justifique:

a) quantidade de alunos da turma
b) preço de um salgado
c) nome da escola
d) a resposta para "o aluno é bolsista?"
e) número de telefone com DDD
f) tamanho de uma camiseta (P, M ou G)
g) temperatura da cidade
h) CEP

**2.** Quais destes nomes de variável são **válidos** no Portugol Studio? Para os inválidos, explique o problema e sugira um nome válido.

a) `notaFinal` b) `2nota` c) `nota final` d) `média` e) `nota_2` f) `real` g) `totalDeGols` h) `preço-lanche`

**3.** Encontre o erro em cada declaração e corrija:

a) `inteiro idade = 15.0`
b) `cadeia turma = 1A`
c) `real altura = 1,72`
d) `caracter conceito = "B"`
e) `logico aprovado = "falso"`

**4.** Explique a diferença entre `escreva(turma)` e `escreva("turma")`. O que cada um mostra se `turma` guarda `"1A"`?

### Aplicação

**5.** Faça um programa que declare variáveis para o seu **nome**, sua **idade**, sua **altura** e a resposta para "gosta de jogos?", atribua valores a elas e mostre tudo numa ficha, uma informação por linha.

**6.** A cantina quer um programa com as informações de um produto. Declare variáveis para o nome (`"Coxinha"`), o preço (`5.50`), o código do produto (`17`) e se ele está disponível (`verdadeiro`), e mostre:

```text
Produto: Coxinha (código 17)
Preço: R$ 5.5
Disponível: verdadeiro
```

**7.** Faça um programa com duas constantes, `NOME_ESCOLA` e `ANO_LETIVO`, e mostre a frase `Bem-vindo à <nome da escola>! Ano letivo de <ano>.` usando as constantes.

**8.** Adapte o Exemplo 3.2 para mostrar também quantos anos faltam para você completar 18 anos. Use uma terceira variável, `faltam`, e uma subtração.

**9.** Faça o teste de mesa do programa abaixo e escreva a saída.

```portugol
programa
{
	funcao inicio()
	{
		cadeia jogador = "Caio"
		inteiro gols = 2
		jogador = "Bia"
		gols = gols + 3
		escreva(jogador, " marcou ", gols, " gols\n")
	}
}
```

### Desafio

**10.** O Caio diz que **constantes não servem para nada**, porque "é só escrever o número direto no código". Escreva um pequeno programa que mostre a média para aprovação em três frases diferentes e use-o para explicar ao Caio duas vantagens de usar `const`.

**11.** Três amigos, Ana, Bia e Caio, estão numa fila, guardados nas variáveis `primeiro`, `segundo` e `terceiro`. Escreva um programa que **inverta** a fila (o primeiro vira o terceiro e vice-versa; o segundo fica onde está) usando uma variável auxiliar. Faça o teste de mesa.

**12.** É possível trocar os valores de duas variáveis **inteiras** sem usar auxiliar, só com somas e subtrações. Faça o teste de mesa com `a = 5` e `b = 3` e diga se a troca funciona:

```text
a = a + b
b = a - b
a = a - b
```

**13.** O programa abaixo deveria mostrar `Bia tem 15 anos e média 8.0`, mas tem **quatro** erros. Encontre-os e corrija.

```portugol erro
programa
{
	funcao inicio()
	{
		cadeia nome = Bia
		inteiro idade = "15"
		real média = 8,0
		escreva(nome, "tem", idade, "anos e média", media)
	}
}
```

---

## Problemas estilo olimpíada

Como você ainda não sabe ler dados do teclado (isso fica para o capítulo 5), os problemas deste capítulo usam **valores fixos no código**: o enunciado diz quais valores as variáveis começam guardando, e o seu programa deve funcionar **para qualquer valor** que estivesse ali. Para conferir, troque os valores iniciais pelos de cada exemplo e execute de novo.

### Problema 1 – Troca de lugares

No ensaio da apresentação de fim de ano, a professora Helena guardou a posição de dois alunos em duas variáveis: `esquerda` e `direita`. Na última hora, ela pediu que eles trocassem de lugar.

- **Tarefa:** escrever um programa que troque os valores das variáveis `esquerda` e `direita` e depois mostre os dois nomes.
- **Entrada:** não há leitura. O programa começa com `cadeia esquerda` e `cadeia direita` já com os nomes do exemplo.
- **Saída:** uma linha com o novo valor de `esquerda`, um espaço e o novo valor de `direita`, terminada com quebra de linha.
- **Restrições:** os nomes têm de 1 a 20 letras, sem espaço; o programa precisa usar **atribuições** para trocar os valores (não vale só inverter a ordem no `escreva`).

| Exemplo | Entrada (valores iniciais) | Saída |
| --- | --- | --- |
| 1 | `esquerda = "Bia"`, `direita = "Caio"` | `Caio Bia` |
| 2 | `esquerda = "Ana"`, `direita = "Ana"` | `Ana Ana` |
| 3 | `esquerda = "Davi"`, `direita = "Eva"` | `Eva Davi` |

> **Dica:** o exemplo 2 parece bobo, mas é um "caso de borda": a troca precisa funcionar mesmo quando os dois valores são iguais.

### Problema 2 – Rodízio das cadeiras

Na aula de Educação Física, três alunos estão sentados em três cadeiras, guardados nas variáveis `c1`, `c2` e `c3`. Ao apito, cada um vai para a cadeira **da esquerda**: quem estava na `c2` vai para a `c1`, quem estava na `c3` vai para a `c2`, e quem estava na `c1` dá a volta e vai para a `c3`.

- **Tarefa:** fazer o rodízio nas variáveis e mostrar quem ficou em cada cadeira.
- **Entrada:** não há leitura. O programa começa com `cadeia c1`, `cadeia c2` e `cadeia c3` com os nomes do exemplo.
- **Saída:** uma linha com os valores de `c1`, `c2` e `c3` depois do rodízio, separados por um espaço, terminada com quebra de linha.
- **Restrições:** os nomes têm de 1 a 20 letras, sem espaço; use **no máximo uma** variável auxiliar.

| Exemplo | Entrada (valores iniciais) | Saída |
| --- | --- | --- |
| 1 | `c1 = "Ana"`, `c2 = "Bia"`, `c3 = "Caio"` | `Bia Caio Ana` |
| 2 | `c1 = "X"`, `c2 = "Y"`, `c3 = "Z"` | `Y Z X` |

> **Dica:** qual valor seria perdido primeiro? Guarde só ele na auxiliar.

---

## Resumo do capítulo

- Uma **variável** é uma gaveta da memória com **nome**, **tipo** e **valor**. Ela guarda só o último valor recebido.
- Os tipos básicos são `inteiro`, `real` (ponto decimal), `caracter` (aspas simples, um caractere), `cadeia` (aspas duplas, texto) e `logico` (`verdadeiro` ou `falso`).
- **Declarar** é criar a gaveta: tipo seguido do nome. Variáveis do mesmo tipo podem ser declaradas juntas, separadas por vírgula.
- Nomes começam com letra, não têm espaço nem acento, não podem ser palavras da linguagem e devem dizer o que guardam. Use **camelCase** para nomes compostos.
- **Atribuição** (`=`, lido "recebe") calcula o lado direito e guarda o resultado na variável da esquerda. Atribuir uma variável a outra **copia** o valor.
- **Constantes** (`const`) têm valor fixo, definido na declaração, e por convenção são escritas em MAIÚSCULAS.
- No `escreva`, variáveis vão **sem aspas** e podem ser misturadas com textos, separadas por vírgula. Os espaços entre os itens precisam estar dentro das aspas.
- Para **trocar** os valores de duas variáveis, use uma **variável auxiliar**.
- No teste de mesa, uma coluna por variável e uma linha por comando mostram a memória mudando passo a passo.

---

## Gabarito comentado

**Para pensar.** A saída é **`232`**, tudo junto.

| Passo | Comando | x | y | z | Saída na tela |
| --- | --- | --- | --- | --- | --- |
| 1 | `inteiro x = 1, y = 2, z = 3` | 1 | 2 | 3 | |
| 2 | `x = y` | 2 | 2 | 3 | |
| 3 | `y = z` | 2 | 3 | 3 | |
| 4 | `z = x` | 2 | 3 | 2 | |
| 5 | `escreva(x, y, z)` | 2 | 3 | 2 | `232` |

No passo 4, `x` já vale 2 (recebeu o valor de `y` no passo 2), então `z` recebe 2, e não 1. O valor 1 se perdeu no passo 2. E como o `escreva` não coloca espaço entre os itens, os três números saem grudados.

**1.** a) `inteiro`: não existe meio aluno. b) `real`: preço tem centavos. c) `cadeia`: é texto. d) `logico`: sim ou não. e) `cadeia`: ninguém faz conta com telefone, e ele pode ter parênteses e hífen. f) `caracter`: um único caractere. g) `real`: pode ser 27.5 graus, ou negativa. h) `cadeia`: não se faz conta com CEP, e ele tem hífen e pode começar com zero.

**2.** Válidos: a) `notaFinal`, e) `nota_2` e g) `totalDeGols`. Inválidos: b) começa com número, use `nota2`; c) tem espaço, use `notaFinal`; d) tem acento, use `media`; f) `real` é palavra da linguagem, use `valorReal`; h) tem `ç` e hífen, use `precoLanche`.

**3.** a) `15.0` é um valor real: o Portugol Studio mostra um aviso de que o valor será truncado. Aqui o resultado até seria 15, mas o certo é escrever o valor no tipo da variável: `inteiro idade = 15`. b) faltam aspas: `cadeia turma = "1A"`. c) vírgula decimal: `real altura = 1.72`. d) aspas duplas: `caracter conceito = 'B'`. e) com aspas vira texto: `logico aprovado = falso`.

**4.** `escreva(turma)` mostra o **conteúdo** da variável: `1A`. `escreva("turma")` mostra o **texto** `turma`, porque está entre aspas.

**5.** Resposta possível:

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome = "Beatriz"
		inteiro idade = 15
		real altura = 1.62
		logico gostaDeJogos = verdadeiro

		escreva("Nome: ", nome, "\n")
		escreva("Idade: ", idade, "\n")
		escreva("Altura: ", altura, "\n")
		escreva("Gosta de jogos? ", gostaDeJogos, "\n")
	}
}
```

**6.**

```portugol
programa
{
	funcao inicio()
	{
		cadeia nomeProduto = "Coxinha"
		real preco = 5.50
		inteiro codigo = 17
		logico disponivel = verdadeiro

		escreva("Produto: ", nomeProduto, " (código ", codigo, ")\n")
		escreva("Preço: R$ ", preco, "\n")
		escreva("Disponível: ", disponivel, "\n")
	}
}
```

Comentário: o preço aparece como `5.5`, e não `5.50`, porque o zero no fim não muda o valor do número. Mostrar sempre duas casas decimais é possível com a biblioteca `Matematica`, que você vai conhecer no capítulo 14.

**7.**

```portugol
programa
{
	funcao inicio()
	{
		const cadeia NOME_ESCOLA = "Escola Técnica Estadual"
		const inteiro ANO_LETIVO = 2026

		escreva("Bem-vindo à ", NOME_ESCOLA, "! Ano letivo de ", ANO_LETIVO, ".\n")
	}
}
```

**8.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro anoAtual = 2026
		inteiro anoNascimento = 2011
		inteiro idade
		inteiro faltam

		idade = anoAtual - anoNascimento
		faltam = 18 - idade

		escreva("Você faz ", idade, " anos em ", anoAtual, ".\n")
		escreva("Faltam ", faltam, " anos para você completar 18.\n")
	}
}
```

Saída com os valores acima: `Você faz 15 anos em 2026.` e `Faltam 3 anos para você completar 18.` Comentário: o programa não trata quem já tem 18 anos ou mais (a conta daria zero ou negativo). Isso exige uma decisão, assunto do capítulo 6.

**9.** Saída: `Bia marcou 5 gols`.

| Passo | Comando | jogador | gols | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | `cadeia jogador = "Caio"` | Caio | | |
| 2 | `inteiro gols = 2` | Caio | 2 | |
| 3 | `jogador = "Bia"` | Bia | 2 | |
| 4 | `gols = gols + 3` | Bia | 5 | |
| 5 | `escreva(...)` | Bia | 5 | `Bia marcou 5 gols` |

**10.** Resposta possível:

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 7.0

		escreva("A média para aprovação é ", MEDIA_MINIMA, ".\n")
		escreva("Quem tirar menos de ", MEDIA_MINIMA, " vai para a recuperação.\n")
		escreva("Na recuperação, a meta continua sendo ", MEDIA_MINIMA, ".\n")
	}
}
```

Vantagens: (1) se a escola mudar a média para 6.0, basta trocar **uma** linha, em vez de procurar o `7.0` em três lugares (e correr o risco de esquecer um); (2) o nome `MEDIA_MINIMA` explica o que o número significa, o que um `7.0` solto não faz. Uma terceira: o Portugol Studio impede que o valor seja alterado por engano.

**11.**

```portugol
programa
{
	funcao inicio()
	{
		cadeia primeiro = "Ana", segundo = "Bia", terceiro = "Caio"
		cadeia aux

		aux = primeiro
		primeiro = terceiro
		terceiro = aux

		escreva(primeiro, " ", segundo, " ", terceiro, "\n")
	}
}
```

| Passo | Comando | primeiro | segundo | terceiro | aux | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | declarações | Ana | Bia | Caio | | |
| 2 | `aux = primeiro` | Ana | Bia | Caio | Ana | |
| 3 | `primeiro = terceiro` | Caio | Bia | Caio | Ana | |
| 4 | `terceiro = aux` | Caio | Bia | Ana | Ana | |
| 5 | `escreva(...)` | Caio | Bia | Ana | Ana | `Caio Bia Ana` |

**12.** Funciona.

| Passo | Comando | a | b |
| --- | --- | --- | --- |
| 0 | (valores iniciais) | 5 | 3 |
| 1 | `a = a + b` | 8 | 3 |
| 2 | `b = a - b` | 8 | 5 |
| 3 | `a = a - b` | 3 | 5 |

No fim, `a = 3` e `b = 5`: trocados. O truque é que, no passo 1, `a` guarda a **soma** dos dois, e a partir da soma dá para recuperar cada um. É o mesmo truque do "Para pensar" do capítulo 1. Na prática, a troca com auxiliar é mais usada: é mais fácil de ler e funciona com qualquer tipo, inclusive `cadeia`.

**13.** Os quatro erros: (1) `Bia` sem aspas; (2) `"15"` com aspas numa variável `inteiro`; (3) `média` com acento e `8,0` com vírgula (o nome depois é usado sem acento, como `media`, o que também não bate com a declaração); (4) faltam os espaços dentro das aspas do `escreva`, e a saída ficaria `Biatem15anos e média8.0`. Programa corrigido:

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome = "Bia"
		inteiro idade = 15
		real media = 8.0
		escreva(nome, " tem ", idade, " anos e média ", media, "\n")
	}
}
```

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		// valores do exemplo 1; troque para testar os outros
		cadeia esquerda = "Bia"
		cadeia direita = "Caio"
		cadeia aux

		aux = esquerda
		esquerda = direita
		direita = aux

		escreva(esquerda, " ", direita, "\n")
	}
}
```

Teste de mesa com o exemplo 1:

| Passo | Comando | esquerda | direita | aux | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | declarações | Bia | Caio | | |
| 2 | `aux = esquerda` | Bia | Caio | Bia | |
| 3 | `esquerda = direita` | Caio | Caio | Bia | |
| 4 | `direita = aux` | Caio | Bia | Bia | |
| 5 | `escreva(...)` | Caio | Bia | Bia | `Caio Bia` |

Com o exemplo 2 (`"Ana"` e `"Ana"`), cada passo copia `Ana` para algum lugar, e a saída é `Ana Ana`, como esperado. Comentário: a restrição "não vale só inverter a ordem no `escreva`" existe porque, num programa maior, as variáveis trocadas vão ser usadas depois, e não apenas mostradas.

**Problema 2.** O valor que se perderia primeiro é o de `c1` (ele vai ser sobrescrito pelo de `c2`). Ele vai para a auxiliar:

```portugol
programa
{
	funcao inicio()
	{
		// valores do exemplo 1
		cadeia c1 = "Ana", c2 = "Bia", c3 = "Caio"
		cadeia aux

		aux = c1     // guarda quem vai dar a volta
		c1 = c2
		c2 = c3
		c3 = aux

		escreva(c1, " ", c2, " ", c3, "\n")
	}
}
```

| Passo | Comando | c1 | c2 | c3 | aux | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | declarações | Ana | Bia | Caio | | |
| 2 | `aux = c1` | Ana | Bia | Caio | Ana | |
| 3 | `c1 = c2` | Bia | Bia | Caio | Ana | |
| 4 | `c2 = c3` | Bia | Caio | Caio | Ana | |
| 5 | `c3 = aux` | Bia | Caio | Ana | Ana | |
| 6 | `escreva(...)` | Bia | Caio | Ana | Ana | `Bia Caio Ana` |

Comentário: a **ordem** das atribuições importa. Se você fizesse `c2 = c3` antes de `c1 = c2`, o valor original de `c2` (`Bia`) se perderia e seria preciso uma segunda auxiliar. Com o exemplo 2, a saída é `Y Z X`.
