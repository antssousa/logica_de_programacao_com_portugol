# Capítulo 3 – Variáveis, tipos e constantes

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Explicar o que é uma variável usando a analogia das gavetas da memória.
2. Escolher o tipo adequado (`inteiro`, `real`, `caracter`, `cadeia` ou `logico`) para cada dado de um problema e comparar a tipagem do Portugol com a de outras linguagens.
3. Declarar variáveis e constantes com nomes válidos, seguindo um padrão de nomenclatura, e atribuir valores a elas.
4. Mostrar o valor de variáveis no console, misturando-as com texto no `escreva`.
5. Acompanhar, num teste de mesa, como o valor de cada variável muda a cada atribuição.

---

## Situação-problema: a ficha da Bia

O cabeçalho do boletim do capítulo 2 ficou bonito, mas a professora Helena apontou um problema:

> — Bia, o seu programa só serve para a turma 1A, no 1º bimestre. Se eu quiser o boletim de outra turma, vou ter que caçar cada texto no meio do código e trocar. E ainda falta o principal: as notas.

A Bia pensou um pouco:

> — Então o programa precisa guardar as informações em algum lugar: o nome, a turma, as três notas. E aí o `escreva` mostra o que estiver guardado.

> — Exatamente. Esse "lugar" se chama variável.

O Caio, que estava ouvindo, resolveu adiantar o serviço e escreveu:

```portugol erro
programa {
	funcao inicio() {
		nome da aluna = "Beatriz"
		nota 1 = 6,5
		escreva(nome da aluna)
	}
}
```

O Portugol Studio encheu a tela de erros. Neste capítulo você vai descobrir por que nenhuma dessas três linhas funciona e como guardar, de forma correta, os dados da ficha da Bia: nome, turma e três notas.

---

## 3.1 Memória como um armário de gavetas

Quando um programa roda, ele usa a memória do computador para guardar os dados com que está trabalhando. Imagine a memória como um armário cheio de gavetas:

- cada gaveta tem uma etiqueta com um nome, como `nome` ou `nota1`;
- cada gaveta só aceita um tipo de coisa: uma gaveta de meias não guarda livros;
- cada gaveta guarda um valor por vez. Se você colocar algo novo, o que estava lá antes é jogado fora.

Uma variável é exatamente isso: uma gaveta da memória, com nome, tipo e valor.

![Figura 3.1 – Variáveis como gavetas: cada uma tem nome (etiqueta), tipo e um valor dentro.](figuras/cap03-armario-gavetas.svg)

O nome "variável" vem do fato de que o valor pode variar durante a execução: a gaveta `nota1` pode começar com `6.5` e, mais adiante, receber `7.0`.

![Figura 3.2 – A cada atribuição, o valor novo entra e o antigo é descartado.](figuras/cap03-atribuicao.svg)

> **Atenção:** a gaveta guarda só o último valor. Você já viu isso no "Para pensar" do capítulo 1: depois de `a <- a + b`, o valor antigo de `a` não existe mais.

---

## 3.2 Os cinco tipos do Portugol

Cada variável tem um tipo, que diz que espécie de valor ela pode guardar. O Portugol Studio tem cinco tipos básicos:

| Tipo | O que guarda | Exemplos de valores | Usado para |
| --- | --- | --- | --- |
| `inteiro` | Números sem parte decimal, positivos ou negativos | `15`, `0`, `-3`, `2026` | Idade, quantidade de alunos, ano, gols |
| `real` | Números com parte decimal | `6.5`, `8.0`, `-0.75`, `1.80` | Notas, preços, altura, temperatura |
| `caracter` | Um único caractere, entre aspas simples | `'A'`, `'M'`, `'7'`, `'?'` | Turno (`'M'`, `'T'`, `'N'`), tamanho de camiseta, conceito (`'A'`) |
| `cadeia` | Um texto de qualquer tamanho, entre aspas duplas | `"Beatriz"`, `"1A"`, `""` | Nome, turma, endereço, e-mail |
| `logico` | Só dois valores possíveis: `verdadeiro` ou `falso` | `verdadeiro`, `falso` | "Está matriculada?", "Pagou a cantina?" |

Três detalhes que confundem no começo:

- **O separador decimal é o ponto**, e não a vírgula: `6.5`, e não `6,5`. A vírgula, na programação, serve para separar coisas (como no `escreva("a", "b")`).
- **`'A'` e `"A"` são diferentes:** com aspas simples é um `caracter`; com aspas duplas é uma `cadeia` que, por acaso, tem uma letra só.
- **`"15"` não é número:** entre aspas, `15` é um texto formado pelos caracteres `1` e `5`. Você não consegue fazer contas com ele.

> **Dica:** para escolher o tipo, faça duas perguntas. "Vou fazer conta com isso?" Se não, provavelmente é `cadeia` (o número de telefone, por exemplo, é `cadeia`!). "Pode ter vírgula?" Se sim, é `real`; se nunca, é `inteiro`.

---

## 3.3 Declarando variáveis e escolhendo nomes

Antes de usar uma gaveta, você precisa criá-la. Isso se chama declarar a variável: escrever o tipo e, depois, o nome.

```portugol
programa {
	funcao inicio() {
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
programa {
	funcao inicio() {
		cadeia nome, turma
		real nota1, nota2, nota3
	}
}
```

Os dois programas fazem a mesma coisa: criam cinco gavetas vazias. Ainda não aparece nada na tela, porque não há nenhum `escreva`.

### Regras para os nomes

O nome de uma variável é um identificador. As regras do Portugol Studio são:

| Regra | Válido | Inválido |
| --- | --- | --- |
| Começa com letra (ou `_`) | `nota1`, `_total` | `1nota` |
| Depois, só letras, números e `_` | `nota_final`, `aluno2` | `nota-final`, `nota.final` |
| Sem espaço | `nomeAluno` | `nome aluno` |
| Sem acento nem `ç` | `media`, `opcao` | `média`, `opção` |
| Não pode ser palavra da linguagem | `valor` | `inteiro`, `real`, `programa`, `funcao`, `se` |

Além das regras, há boas práticas:

- **Nomes que dizem o que guardam.** `nota1` é melhor que `n1`; `anoNascimento` é muito melhor que `x`.
- **Um padrão só para os nomes compostos**, como você vai ver a seguir.
- O Portugol Studio diferencia maiúsculas de minúsculas: `nota`, `Nota` e `NOTA` seriam três variáveis diferentes. Escolha um jeito e mantenha.

> **Atenção:** declare cada variável uma vez só. Declarar `real nota1` duas vezes na mesma função é erro: seria como pregar duas etiquetas iguais em gavetas diferentes.

### Padrões de nomenclatura

O Caio aprendeu as regras e reescreveu o programa da situação-problema. Agora ele roda, mas a professora Helena franziu a testa ao ler as declarações:

```portugol
programa {
	funcao inicio() {
		cadeia nomedaaluna = "Beatriz"
		real Nota1 = 6.5
		real nota_2 = 8.0
		real n3 = 9.5
		real x = 7.0
	}
}
```

> — Todos os nomes são válidos, Caio. Mas cada um foi escrito de um jeito, e eu não sei o que é esse `x`. Daqui a uma semana, nem você vai saber.

Como o nome não pode ter espaço, quem programa precisa de outro jeito de mostrar onde cada palavra começa. Com o tempo, surgiram alguns padrões, cada um com um apelido:

| Padrão | Como se escreve | Exemplo | Onde é comum |
| --- | --- | --- | --- |
| camelCase | Primeira palavra em minúscula, as outras começando com maiúscula, como as corcovas de um camelo | `anoNascimento` | Variáveis e funções em JavaScript e Java |
| snake_case | Tudo em minúscula, com `_` entre as palavras, como uma cobra rastejando | `ano_nascimento` | Variáveis e funções em Python |
| PascalCase | Todas as palavras começando com maiúscula | `AnoNascimento` | Nomes de bibliotecas do Portugol, como `Matematica` (capítulo 14), e de classes em várias linguagens |
| Maiúsculas com `_` | Tudo em maiúscula, com `_` entre as palavras | `MEDIA_MINIMA` | Constantes, em quase todas as linguagens (seção 3.5) |

Neste livro, os códigos em Portugol seguem duas regras: variáveis em camelCase (`nota1`, `anoNascimento`, `precoDaCoxinha`) e constantes em maiúsculas com `_` (`MEDIA_MINIMA`). As funções, que chegam no capítulo 15, também usam camelCase. Nos capítulos de JavaScript, o padrão continua o mesmo, porque é a convenção da própria comunidade JavaScript.

Por que vale a pena seguir um padrão, se o Portugol Studio aceita qualquer nome válido?

- **Leitura.** Um programa é lido muito mais vezes do que é escrito. Com um padrão só, o olho reconhece os nomes sem esforço, e o próprio jeito de escrever já informa algo: tudo em maiúscula quer dizer "este valor não muda".
- **Trabalho em equipe.** Num projeto com várias pessoas, a equipe combina um padrão antes de começar. Se cada um escreve de um jeito, aparecem `notaFinal`, `notafinal` e `nota_final` no mesmo programa, e, como o Portugol diferencia maiúsculas de minúsculas, os dois primeiros já são variáveis diferentes. É um erro difícil de enxergar.
- **Convenções de cada linguagem.** Cada linguagem tem o seu costume. Em Python, a comunidade usa snake_case; em JavaScript e Java, camelCase. Quem segue o costume da linguagem escreve código que qualquer programador daquela linguagem lê sem estranhar.

Veja alguns nomes ruins e uma versão melhor de cada um. Todos os nomes ruins da tabela são válidos: o problema é a leitura, e não o Portugol Studio.

| Nome ruim | O que há de errado | Nome melhor |
| --- | --- | --- |
| `x`, `aaa`, `coisa` | Não dizem o que guardam | `idade`, `totalDeAlunos` |
| `n3` | Abreviação que só o autor entende | `nota3` |
| `nomedaaluna` | Palavras grudadas, difíceis de separar | `nomeDaAluna` |
| `Nota1` | Fora do padrão do livro: maiúscula inicial fica para bibliotecas | `nota1` |
| `nota_2` ao lado de `nota1` | Dois padrões no mesmo programa | `nota2` |
| `mediaMinima`, para um valor fixo | Constante escrita como variável | `MEDIA_MINIMA` |
| `quantidadeDeAlunosDaTurma` | Longo demais: cansa de ler e de digitar | `totalAlunos` |

> **Dica:** um bom teste é ler o nome em voz alta para um colega. Se ele entende o que a variável guarda sem ver o resto do código, o nome está bom.

---

## 3.4 Atribuição: colocando valores nas gavetas

Para guardar um valor numa variável, usamos a atribuição, com o sinal `=`:

```text
nomeDaVariavel = valor
```

Leia o `=` como "recebe": `nota1 = 6.5` se lê "nota1 recebe 6.5". É o mesmo que a seta `<-` do pseudocódigo do capítulo 1.

> **Atenção:** o `=` da programação não é o "igual" da matemática. Na matemática, `x = x + 1` é impossível. Na programação, significa "calcule `x + 1` e guarde o resultado em `x`". O lado direito é calculado primeiro; o resultado vai para a variável do lado esquerdo.

### Atribuindo um valor fixo

```portugol
programa {
	funcao inicio() {
		cadeia nome
		real nota1

		nome = "Beatriz"
		nota1 = 6.5
	}
}
```

### Declarando e atribuindo de uma vez

É muito comum declarar a variável já com um valor inicial:

```portugol
programa {
	funcao inicio() {
		cadeia nome = "Beatriz", turma = "1A"
		real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5
	}
}
```

### Atribuindo o valor de outra variável

O lado direito também pode ser outra variável. Nesse caso, o valor é copiado: as duas gavetas passam a ter o mesmo conteúdo, e cada uma continua independente.

```portugol
programa {
	funcao inicio() {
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
| `inteiro idade = 15.5` | Não como você espera | Um número com parte decimal não cabe inteiro numa gaveta `inteiro`. O Portugol Studio mostra um aviso ("o valor será truncado") e guarda só `15`: a parte decimal é cortada, sem arredondar. |
| `cadeia turma = 1A` | Não | Faltam as aspas: `"1A"`. |
| `caracter turno = "M"` | Não | Aspas duplas formam uma `cadeia`; para `caracter` use `'M'`. |
| `logico pagou = "verdadeiro"` | Não | Com aspas é texto. O valor lógico é `verdadeiro`, sem aspas. |

---

## 3.5 Constantes com const

Alguns valores nunca mudam durante o programa. Na escola da Bia, a média para aprovação é sempre 7.0, e cada bimestre tem sempre 3 provas. Para esses casos existem as constantes: gavetas trancadas com cadeado, cujo valor é definido uma vez e não pode mais ser alterado.

Declara-se uma constante com a palavra `const` antes do tipo, e o valor é obrigatório na declaração:

```portugol
programa {
	funcao inicio() {
		const real MEDIA_MINIMA = 7.0
		const inteiro QUANTIDADE_PROVAS = 3

		escreva("Para ser aprovado, é preciso média ", MEDIA_MINIMA, "\n")
		escreva("O bimestre tem ", QUANTIDADE_PROVAS, " provas\n")
	}
}
```

```saida
Para ser aprovado, é preciso média 7.0
O bimestre tem 3 provas
```

Por convenção, nomes de constantes são escritos em maiúsculas, com as palavras separadas por `_`. Assim, só de olhar, você sabe que aquele valor não muda.

Vantagens de usar constantes:

- **Clareza:** `MEDIA_MINIMA` diz o que o número significa; um `7.0` solto no código, não.
- **Manutenção:** se a escola mudar a média para 6.0, você troca uma linha, e não cada `7.0` espalhado pelo programa.
- **Segurança:** se, por engano, o código tentar fazer `MEDIA_MINIMA = 5.0`, o Portugol Studio mostra um erro em vez de aceitar.

> **Curiosidade:** as constantes também podem ser declaradas fora da função `inicio`, logo depois de `programa {`. Assim, elas valem para o programa inteiro. Você vai usar isso quando o programa tiver várias funções, no capítulo 15.

---

## 3.6 Mostrando variáveis com escreva

Para mostrar o valor de uma variável, escreva o nome dela no `escreva`, sem aspas:

```portugol
programa {
	funcao inicio() {
		cadeia nome = "Beatriz"
		escreva(nome)
		escreva("\n")
		escreva("nome")
	}
}
```

```saida
Beatriz
nome
```

A diferença é toda das aspas: `nome` (sem aspas) é a gaveta, e o `escreva` mostra o que está dentro dela; `"nome"` (com aspas) é o texto n-o-m-e.

Como você viu no capítulo 2, o `escreva` aceita vários itens separados por vírgula. Agora eles podem misturar textos e variáveis:

**Exemplo 3.1 – Ficha da aluna**

```portugol
programa {
	funcao inicio() {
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

```saida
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
| `escreva("Nome:       ", nome, "\n")` | Três itens: o rótulo (texto fixo), o valor de `nome` e a quebra de linha. |
| `escreva("Turma:      ", turma, " (turno ", turno, ")\n")` | Cinco itens, alternando texto e variáveis. Repare nos espaços dentro das aspas: o `escreva` não coloca espaço sozinho entre os itens. |
| `escreva("Matriculada: ", matriculada, "\n")` | Uma variável `logico` aparece como `verdadeiro` ou `falso`. |
| `escreva("Notas:      ", nota1, ...)` | `8.0` aparece com `.0`: o Portugol Studio sempre mostra um `real` com parte decimal. |

### Usando variáveis em contas simples

O lado direito de uma atribuição também pode ser uma conta. Você vai estudar todos os operadores no capítulo 4, mas a subtração da matemática já resolve um problema clássico:

**Exemplo 3.2 – Idade pelo ano de nascimento**

```portugol
programa {
	funcao inicio() {
		inteiro anoAtual = 2026
		inteiro anoNascimento = 2011
		inteiro idade

		idade = anoAtual - anoNascimento

		escreva("Quem nasceu em ", anoNascimento, " faz ", idade, " anos em ", anoAtual, ".\n")
	}
}
```

```saida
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

> **Dica:** "faz 15 anos em 2026" está certo, mas a pessoa pode ainda não ter feito aniversário. Para saber a idade exata, o programa precisaria do mês e do dia. Perceber esse tipo de detalhe é abstração (capítulo 1): decidir o que importa para o problema.

---

## 3.7 Tipagem em outras linguagens

O primo do Caio, aquele que faz faculdade e programa em Python (capítulo 1), viu a ficha da Bia e estranhou:

> — Para que escrever `inteiro`, `real`, `cadeia`? Em Python eu escrevo `idade = 15` e pronto.

A professora Helena aproveitou a deixa:

> — Cada linguagem trata os tipos de um jeito. Duas perguntas ajudam a comparar: quando o tipo é conferido? E o que a linguagem faz quando você mistura tipos diferentes numa conta?

Esta seção é só um primeiro contato com essas ideias. Você vai voltar a elas no capítulo 16, quando começar a programar em JavaScript.

### Estática ou dinâmica

Na tipagem estática, o tipo pertence à variável: ele é definido na declaração e não muda mais. A gaveta `inteiro` aceita só inteiros, do começo ao fim do programa, e o erro de tipo aparece antes de o programa rodar. O Portugol é assim, e também linguagens muito usadas no mercado, como Java e C.

```portugol erro
programa {
	funcao inicio() {
		inteiro idade = 15
		idade = "quinze"
	}
}
```

O Portugol Studio nem começa a executar: a gaveta é de `inteiro`, e `"quinze"` é uma `cadeia`.

Na tipagem dinâmica, o tipo pertence ao valor, e não à variável. A mesma variável pode guardar um número agora e um texto depois, e não se escreve o tipo na declaração. Python e JavaScript são assim. Em Python, o mesmo programa roda sem reclamar:

```python
idade = 15
print(type(idade))
idade = "quinze"
print(type(idade))
```

```saida
<class 'int'>
<class 'str'>
```

O comando `type` mostra o tipo do valor guardado naquele momento: primeiro `int` (inteiro), depois `str` (texto).

Nenhuma das duas é melhor em tudo. A tipagem estática funciona como uma rede de proteção: muitos erros aparecem antes de o programa rodar. A dinâmica deixa o código mais curto e flexível, mas alguns erros só aparecem durante a execução, às vezes bem longe da linha que os causou.

### Forte ou fraca

A segunda pergunta é sobre misturar tipos. Na tipagem chamada forte, a linguagem se recusa a fazer uma conta com tipos que não combinam. Na tipagem chamada fraca, ela converte um dos valores por conta própria e segue em frente.

O exemplo clássico é somar o texto `"5"` com o número `1`. Em Python:

```python
print("5" + 1)
```

A execução para, e a mensagem de erro termina assim:

```saida
TypeError: can only concatenate str (not "int") to str
```

O Python para o programa com um erro de tipo: ele não sabe se você queria juntar textos ou somar números, então prefere não adivinhar. Por isso costuma ser chamado de linguagem de tipagem forte. Já o JavaScript adivinha:

```javascript
console.log("5" + 1)
console.log("5" - 1)
```

```saida
51
4
```

No primeiro caso, o JavaScript transformou o `1` em texto e juntou os dois: `"51"`. No segundo, como `-` só faz sentido com números, ele transformou o `"5"` em número: `4`. Esse comportamento é o motivo de o JavaScript ser chamado de linguagem de tipagem fraca.

> **Atenção:** os termos forte e fraca são usados de forma pouco rigorosa. Não existe uma definição única, e duas pessoas podem classificar a mesma linguagem de jeitos diferentes. O próprio Portugol, que reclama de tantas misturas, junta texto e número com `+`, como você vai ver no capítulo 4. Estática e dinâmica, por outro lado, têm um sentido bem mais preciso.

| Linguagem | Estática ou dinâmica? | Exemplo do que acontece |
| --- | --- | --- |
| Portugol | Estática | `inteiro idade = "quinze"` é erro antes de rodar. |
| Java e C | Estática | O tipo é escrito na declaração, como no Portugol. |
| Python | Dinâmica (costuma ser chamada de forte) | `"5" + 1` é erro de tipo durante a execução. |
| JavaScript | Dinâmica (costuma ser chamada de fraca) | `"5" + 1` dá `"51"`, sem aviso. |

> — Então foi por isso que a senhora começou pelo Portugol? — perguntou a Bia.

> — Foi. Ele reclama cedo, e quem está aprendendo precisa que alguém reclame cedo.

---

## Testes de mesa

Agora há variáveis, e o teste de mesa volta a ser como o do capítulo 1: uma coluna para cada variável e uma linha para cada comando. Uma célula vazia significa que a variável ainda não recebeu valor; quando uma variável recebe um valor novo, o antigo é riscado da memória (na tabela, ele simplesmente é trocado).

### Teste 1 – Sequência de atribuições

```portugol
programa {
	funcao inicio() {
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

- **Passo 4:** `a` mudou para 10, mas `b` continuou 4. O passo 3 copiou o valor; ele não "amarrou" uma variável à outra.
- **Passo 5:** o lado direito (`b + a`) usa os valores daquele momento: 4 + 10 = 14.

### Teste 2 – Trocando o valor de duas variáveis

A professora Helena digitou as notas trocadas: `nota1` ficou com a nota da segunda prova e `nota2` com a da primeira. O Caio tentou corrigir assim:

```portugol
programa {
	funcao inicio() {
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

O 9.0 sumiu! No passo 3, ele foi substituído por 6.0, e não há mais nenhuma gaveta que se lembre dele. A Bia resolveu com uma variável auxiliar, que guarda uma cópia antes de o valor ser perdido. É como trocar o conteúdo de dois copos: você precisa de um terceiro copo vazio.

![Figura 3.3 – A troca com um terceiro copo: a ordem dos três passos é o que salva o 9.0.](figuras/cap03-troca-copos.svg)

```portugol
programa {
	funcao inicio() {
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

Agora sim: as notas foram trocadas. A troca com auxiliar é uma das técnicas mais usadas da programação. Ela volta nos problemas de olimpíada deste capítulo e, mais tarde, na ordenação de vetores.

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
**Como corrigir:** variável vai sem aspas: `escreva(nome)`. Texto fixo vai com aspas.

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
**Como corrigir:** se o valor precisa mudar durante o programa, ele é uma variável, e não uma constante. Se ele mudou só porque a regra da escola mudou, altere o valor na declaração da constante.

**10. Escrever acento em nome de variável.**
`real média`.
**Como corrigir:** `real media`. Acento só dentro das aspas.

**11. Escrever o mesmo nome de dois jeitos.**
`real notaFinal = 8.0` e, mais abaixo, `escreva(notafinal)`. Para o Portugol Studio, são nomes diferentes, e ele avisa: "A variável \"notafinal\" não foi declarada neste escopo".
**Como corrigir:** siga um padrão só (neste livro, camelCase) e copie o nome exatamente como foi declarado.

---

## Para pensar

Sem executar, descubra o que este programa mostra. Faça o teste de mesa no caderno.

```portugol
programa {
	funcao inicio() {
		inteiro x = 1, y = 2, z = 3
		x = y
		y = z
		z = x
		escreva(x, y, z)
	}
}
```

Duas perguntas para guiar: no comando `z = x`, quanto vale `x`, 1 ou 2? E o `escreva` coloca espaços entre os números?

---

## Exercícios sugeridos

### Fixação

**Exercício 3.1** Para cada dado, escolha o tipo mais adequado (`inteiro`, `real`, `caracter`, `cadeia` ou `logico`) e justifique:

a) quantidade de alunos da turma
b) preço de um salgado
c) nome da escola
d) a resposta para "o aluno é bolsista?"
e) número de telefone com DDD
f) tamanho de uma camiseta (P, M ou G)
g) temperatura da cidade
h) CEP

**Exercício 3.2** Quais destes nomes de variável são válidos no Portugol Studio? Para os inválidos, explique o problema e sugira um nome válido.

a) `notaFinal`
b) `2nota`
c) `nota final`
d) `média`
e) `nota_2`
f) `real`
g) `totalDeGols`
h) `preço-lanche`

**Exercício 3.3** Encontre o erro em cada declaração e corrija:

a) `inteiro idade = 15.0`
b) `cadeia turma = 1A`
c) `real altura = 1,72`
d) `caracter conceito = "B"`
e) `logico aprovado = "falso"`

**Exercício 3.4** Explique a diferença entre `escreva(turma)` e `escreva("turma")`. O que cada um mostra se `turma` guarda `"1A"`?

### Aplicação

**Exercício 3.5** Faça um programa que declare variáveis para o seu nome, sua idade, sua altura e a resposta para "gosta de jogos?", atribua valores a elas e mostre tudo numa ficha, uma informação por linha.

**Exercício 3.6** A cantina quer um programa com as informações de um produto. Declare variáveis para o nome (`"Coxinha"`), o preço (`5.50`), o código do produto (`17`) e se ele está disponível (`verdadeiro`), e mostre:

```saida
Produto: Coxinha (código 17)
Preço: R$ 5.5
Disponível: verdadeiro
```

**Exercício 3.7** Faça um programa com duas constantes, `NOME_ESCOLA` e `ANO_LETIVO`, e mostre a frase `Bem-vindo à <nome da escola>! Ano letivo de <ano>.` usando as constantes.

**Exercício 3.8** Adapte o Exemplo 3.2 para mostrar também quantos anos faltam para você completar 18 anos. Use uma terceira variável, `faltam`, e uma subtração.

**Exercício 3.9** Faça o teste de mesa do programa abaixo e escreva a saída.

```portugol
programa {
	funcao inicio() {
		cadeia jogador = "Caio"
		inteiro gols = 2
		jogador = "Bia"
		gols = gols + 3
		escreva(jogador, " marcou ", gols, " gols\n")
	}
}
```

### Desafio

**Exercício 3.10** O Caio diz que constantes não servem para nada, porque "é só escrever o número direto no código". Escreva um pequeno programa que mostre a média para aprovação em três frases diferentes e use-o para explicar ao Caio duas vantagens de usar `const`.

**Exercício 3.11** Três amigos, Ana, Bia e Caio, estão numa fila, guardados nas variáveis `primeiro`, `segundo` e `terceiro`. Escreva um programa que inverta a fila (o primeiro vira o terceiro e vice-versa; o segundo fica onde está) usando uma variável auxiliar. Faça o teste de mesa.

**Exercício 3.12** É possível trocar os valores de duas variáveis inteiras sem usar auxiliar, só com somas e subtrações. Faça o teste de mesa com `a = 5` e `b = 3` e diga se a troca funciona:

```text
a = a + b
b = a - b
a = a - b
```

**Exercício 3.13** O programa abaixo deveria mostrar `Bia tem 15 anos e média 8.0`, mas tem quatro erros. Encontre-os e corrija.

```portugol erro
programa {
	funcao inicio() {
		cadeia nome = Bia
		inteiro idade = "15"
		real média = 8,0
		escreva(nome, "tem", idade, "anos e média", media)
	}
}
```

**Exercício 3.14** O programa abaixo funciona, mas os nomes não ajudam ninguém a entendê-lo. Reescreva-o seguindo o padrão de nomenclatura do livro (camelCase para variáveis, maiúsculas com `_` para constantes), sem mudar o que ele mostra na tela. Depois, explique cada troca de nome.

```portugol
programa {
	funcao inicio() {
		const inteiro minimo = 10
		cadeia P = "Coxinha"
		inteiro q1 = 40
		inteiro Vendidas = 25
		inteiro x
		x = q1 - Vendidas
		escreva(P, ": restam ", x, " unidades (mínimo ", minimo, ")\n")
	}
}
```

**Exercício 3.15** Sem executar, diga o que acontece em cada caso, em Python e em JavaScript. Depois, use as respostas para explicar a diferença entre tipagem forte e fraca.

a) `"10" + 5`
b) `"10" - 5`
c) guardar `3` numa variável e, na linha seguinte, guardar `"três"` na mesma variável

---

## Treino olímpico

Como você ainda não sabe ler dados do teclado (isso fica para o capítulo 5), os problemas deste capítulo usam valores fixos no código: o enunciado diz quais valores as variáveis começam guardando, e o seu programa deve funcionar para qualquer valor que estivesse ali. Para conferir, troque os valores iniciais pelos de cada exemplo e execute de novo.

### Problema 1 – Troca de lugares

No ensaio da apresentação de fim de ano, a professora Helena guardou a posição de dois alunos em duas variáveis: `esquerda` e `direita`. Na última hora, ela pediu que eles trocassem de lugar.

- **Tarefa:** escrever um programa que troque os valores das variáveis `esquerda` e `direita` e depois mostre os dois nomes.
- **Entrada:** não há leitura. O programa começa com `cadeia esquerda` e `cadeia direita` já com os nomes do exemplo.
- **Saída:** uma linha com o novo valor de `esquerda`, um espaço e o novo valor de `direita`, terminada com quebra de linha.
- **Restrições:** os nomes têm de 1 a 20 letras, sem espaço; o programa precisa usar atribuições para trocar os valores (não vale só inverter a ordem no `escreva`).

| Exemplo | Entrada (valores iniciais) | Saída |
| --- | --- | --- |
| 1 | `esquerda = "Bia"`, `direita = "Caio"` | `Caio Bia` |
| 2 | `esquerda = "Ana"`, `direita = "Ana"` | `Ana Ana` |
| 3 | `esquerda = "Davi"`, `direita = "Eva"` | `Eva Davi` |

> **Dica:** o exemplo 2 parece bobo, mas é um "caso de borda": a troca precisa funcionar mesmo quando os dois valores são iguais.

### Problema 2 – Rodízio das cadeiras

Na aula de Educação Física, três alunos estão sentados em três cadeiras, guardados nas variáveis `c1`, `c2` e `c3`. Ao apito, cada um vai para a cadeira da esquerda: quem estava na `c2` vai para a `c1`, quem estava na `c3` vai para a `c2`, e quem estava na `c1` dá a volta e vai para a `c3`.

- **Tarefa:** fazer o rodízio nas variáveis e mostrar quem ficou em cada cadeira.
- **Entrada:** não há leitura. O programa começa com `cadeia c1`, `cadeia c2` e `cadeia c3` com os nomes do exemplo.
- **Saída:** uma linha com os valores de `c1`, `c2` e `c3` depois do rodízio, separados por um espaço, terminada com quebra de linha.
- **Restrições:** os nomes têm de 1 a 20 letras, sem espaço; use no máximo uma variável auxiliar.

| Exemplo | Entrada (valores iniciais) | Saída |
| --- | --- | --- |
| 1 | `c1 = "Ana"`, `c2 = "Bia"`, `c3 = "Caio"` | `Bia Caio Ana` |
| 2 | `c1 = "X"`, `c2 = "Y"`, `c3 = "Z"` | `Y Z X` |

> **Dica:** qual valor seria perdido primeiro? Guarde só ele na auxiliar.

---

## Resumo do capítulo

- Uma variável é uma gaveta da memória com nome, tipo e valor. Ela guarda só o último valor recebido.
- Os tipos básicos são `inteiro`, `real` (ponto decimal), `caracter` (aspas simples, um caractere), `cadeia` (aspas duplas, texto) e `logico` (`verdadeiro` ou `falso`).
- **Declarar** é criar a gaveta: tipo seguido do nome. Variáveis do mesmo tipo podem ser declaradas juntas, separadas por vírgula.
- Nomes começam com letra, não têm espaço nem acento, não podem ser palavras da linguagem e devem dizer o que guardam.
- Os padrões de nomenclatura mais comuns são camelCase, snake_case, PascalCase e maiúsculas com `_`. Neste livro, variáveis usam camelCase e constantes usam maiúsculas com `_`. Seguir um padrão só facilita a leitura e o trabalho em equipe.
- **Atribuição** (`=`, lido "recebe") calcula o lado direito e guarda o resultado na variável da esquerda. Atribuir uma variável a outra copia o valor.
- **Constantes** (`const`) têm valor fixo, definido na declaração, e por convenção são escritas em MAIÚSCULAS.
- No `escreva`, variáveis vão sem aspas e podem ser misturadas com textos, separadas por vírgula. Os espaços entre os itens precisam estar dentro das aspas.
- Para trocar os valores de duas variáveis, use uma variável auxiliar.
- Na tipagem estática (Portugol, Java, C), o tipo pertence à variável e é conferido antes de rodar; na dinâmica (Python, JavaScript), pertence ao valor e pode mudar. Forte e fraca dizem se a linguagem recusa ou converte misturas como `"5" + 1`, mas são termos pouco rigorosos.
- No teste de mesa, uma coluna por variável e uma linha por comando mostram a memória mudando passo a passo.
