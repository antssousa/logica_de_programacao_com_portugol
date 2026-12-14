# Capítulo 3 – Variáveis, tipos e constantes

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Explicar o que é uma variável e diferenciar declaração, inicialização e atribuição.
2. Escolher o tipo adequado (`inteiro`, `real`, `caracter`, `cadeia` ou `logico`) para cada dado de um problema e comparar a tipagem do Portugol com a de outras linguagens.
3. Declarar variáveis e constantes com nomes válidos, seguindo um padrão de nomenclatura.
4. Mostrar o valor de variáveis no console, misturando-as com texto no `escreva`.
5. Acompanhar, num teste de mesa, como o valor de cada variável muda a cada atribuição.

---

## Situação-problema: a ficha da Bia

O cabeçalho do boletim do capítulo 2 ficou bonito, mas a professora Helena apontou um problema:

> — Bia, o seu programa só serve para a Turma 1A, no 1º bimestre. Se eu quiser o boletim de outra turma, vou ter que caçar cada texto no meio do código e trocar. E ainda falta o principal: as notas.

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

O Portugol Studio se recusou a executar o programa. Neste capítulo você vai descobrir por que nenhuma dessas três linhas está certa e como guardar, de forma correta, os dados da ficha da Bia: nome, turma e três notas.

---

## 3.1 Memória como um armário de gavetas

Quando um programa roda, ele usa a memória do computador para guardar os dados com que está trabalhando. Para acompanhar o que acontece com esses dados, podemos imaginar a memória como um armário cheio de gavetas:

- cada gaveta tem uma etiqueta com um nome, como `nome` ou `nota1`;
- cada gaveta aceita um tipo de valor: a gaveta de uma nota guarda números, a de um nome guarda texto;
- cada gaveta guarda um valor por vez. Quando um valor novo é colocado, ele substitui o anterior.

Podemos imaginar uma variável dessa forma: uma gaveta identificada por um nome, associada a um tipo e capaz de armazenar um valor. A analogia vale para os tipos básicos deste capítulo e serve para acompanhar o estado do programa, isto é, o valor de cada variável a cada momento. Ela não descreve como a memória funciona por dentro, e nem precisa.

![Figura 3.1 – Variáveis como gavetas: cada uma tem nome (etiqueta), tipo e um valor dentro.](figuras/cap03-armario-gavetas.svg)

O nome "variável" vem do fato de que o valor pode variar durante a execução: `nota1` pode começar com `6.5` e, mais adiante, receber `7.0`.

Uma variável pode existir antes de receber o primeiro valor. Nesse intervalo, dizemos que ela está não inicializada: o programa sabe o nome e o tipo, mas ainda não há um valor que possa ser usado. Isso é diferente de guardar `0`, `falso` ou `""` (a cadeia vazia), que são valores como quaisquer outros. A Figura 3.2 mostra essa sequência: primeiro a variável é criada sem valor, depois recebe `6.5`, depois `7.0`.

![Figura 3.2 – A cada atribuição, o valor novo substitui o anterior na variável.](figuras/cap03-atribuicao.svg)

> **Atenção:** a variável guarda só o último valor. Você já viu isso no "Para pensar" do capítulo 1: depois de `a <- a + b`, o valor antigo de `a` foi substituído. Ele só continua disponível se tiver sido copiado antes para outra variável.

---

## 3.2 Os cinco tipos do Portugol

Cada variável tem um tipo, que diz que espécie de valor ela pode guardar. O Portugol Studio tem cinco tipos básicos:

| Tipo | O que guarda | Exemplos de valores | Usado para |
| --- | --- | --- | --- |
| `inteiro` | Números inteiros: positivos, negativos ou zero | `15`, `0`, `-3`, `2026` | Idade, quantidade de alunos, ano, gols |
| `real` | Números que podem ter parte fracionária | `6.5`, `8.0`, `-0.75`, `1.80` | Notas, preços, altura, temperatura |
| `caracter` | Um único caractere, entre aspas simples | `'A'`, `'M'`, `'7'`, `'?'` | Turno (`'M'`, `'T'`, `'N'`), tamanho de camiseta, conceito |
| `cadeia` | Uma sequência de caracteres, entre aspas duplas; pode ser vazia | `"Beatriz"`, `"1A"`, `""` | Nome, turma, endereço, e-mail |
| `logico` | Um dos dois valores lógicos | `verdadeiro`, `falso` | "Está matriculada?", "Pagou a cantina?" |

Repare que `8.0` também é um `real`: o tipo diz que o número pode ter parte fracionária, e não que ela precisa ser diferente de zero.

Três detalhes confundem no começo.

- **O separador decimal é o ponto.** No código do Portugol Studio, escreve-se `6.5`, e não `6,5`. A vírgula tem outro papel: separa itens, como no `escreva("a", "b")`.
- **`'A'` e `"A"` são diferentes.** Com aspas simples é um `caracter`; com aspas duplas é uma `cadeia` que, por acaso, tem uma letra só.
- **`"15"` não é um número.** Entre aspas, `15` é um texto formado pelos caracteres `1` e `5`. Para fazer contas com ele, seria preciso convertê-lo em número, com a biblioteca `Tipos` do capítulo 14.

Os dois tipos numéricos também têm limites. No Portugol Studio, um `inteiro` vai até 2147483647; e um `real` guarda os números com precisão limitada, por isso algumas contas podem sair com uma diferença mínima nas últimas casas decimais. Os programas deste livro ficam longe desses limites.

### Como escolher o tipo

Escolha o tipo pelo significado do dado. Se ele representa uma condição com duas respostas, use `logico`. Se representa um único símbolo, `caracter` pode ser apropriado. Se representa um texto ou um identificador, use `cadeia`. Para quantidades sem parte fracionária, use `inteiro`; para medidas e valores que podem ter parte fracionária, use `real`.

Telefone e CEP são exemplos de identificadores: apesar de conterem dígitos, não representam quantidades, ninguém faz conta com eles, e podem começar com zero. Por isso, normalmente são guardados como `cadeia`.

> **Dica:** a escolha depende do problema. Num programa da cantina, o preço pode ser `real`, e isso basta para os exemplos deste livro. Sistemas de bancos e lojas de verdade tomam outros cuidados com dinheiro, mas esse assunto fica para mais tarde.

---

## 3.3 Declarando variáveis e escolhendo nomes

Antes de usar uma variável, você precisa criá-la. Isso se chama declarar a variável: escrever o tipo e, depois, o nome.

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

Os dois programas fazem a mesma coisa: declaram cinco variáveis, todas ainda não inicializadas. Não aparece nada na tela, porque não há nenhum `escreva`. Também é possível declarar a variável já com um valor, como em `real nota1 = 6.5`. Isso se chama inicializar na declaração, e a seção 3.4 mostra os detalhes.

### Regras para os nomes

O nome de uma variável é um identificador. As regras do Portugol Studio são:

| Regra | Válido | Inválido |
| --- | --- | --- |
| Começa com letra ou com `_` | `nota1`, `_total` | `1nota` |
| Depois, só letras, dígitos e `_` | `nota_final`, `aluno2` | `nota-final`, `nota.final` |
| Sem espaço | `nomeAluno` | `nome aluno` |
| Sem acento nem `ç` | `media`, `opcao` | `média`, `opção` |
| Não pode ser palavra da linguagem | `valor` | `inteiro`, `real`, `programa`, `funcao`, `se` |

O Portugol Studio também diferencia maiúsculas de minúsculas: `nota`, `Nota` e `NOTA` seriam três variáveis diferentes.

> **Atenção:** declare cada variável uma vez só. Declarar `real nota1` duas vezes na mesma função é erro: o Portugol Studio avisa que o símbolo "já foi declarado" e indica a linha da primeira declaração.

### Padrões de nomenclatura

O Caio aprendeu as regras e reescreveu o programa da situação-problema, já com valores. Agora ele roda, mas a professora Helena franziu a testa ao ler as declarações:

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
| Maiúsculas com `_` | Tudo em maiúscula, com `_` entre as palavras | `MEDIA_MINIMA` | Constantes, numa convenção comum em várias linguagens (seção 3.5) |

Neste livro, os códigos em Portugol seguem duas regras: variáveis em camelCase (`nota1`, `anoNascimento`, `precoDaCoxinha`) e constantes em maiúsculas com `_` (`MEDIA_MINIMA`). As funções, que chegam no capítulo 15, também usam camelCase, e os capítulos de JavaScript mantêm o mesmo padrão.

Esses padrões são combinados por comunidades e equipes, e não impostos pela linguagem: o Portugol Studio aceita qualquer nome válido. Seguir um padrão só vale a pena porque facilita a leitura por outras pessoas e por você mesmo, semanas depois. E evita um erro difícil de enxergar: se aparecem `notaFinal` e `notafinal` no mesmo programa, são duas variáveis diferentes.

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

## 3.4 Atribuição: colocando valores nas variáveis

Para guardar um valor numa variável, usamos a atribuição, com o sinal `=`:

```text
nomeDaVariavel = valor
```

No Portugol Studio, o sinal `=` representa uma atribuição. Leia-o como "recebe": `nota1 = 6.5` se lê "nota1 recebe 6.5". É o mesmo papel da seta `<-` do pseudocódigo do capítulo 1. Primeiro, o programa avalia a expressão do lado direito; depois, guarda o resultado na variável do lado esquerdo.

> **Atenção:** o `=` da atribuição não é o "igual" da matemática. Na matemática, `x = x + 1` é impossível. No Portugol Studio, significa somar 1 ao valor atual de `x` e guardar o resultado novamente em `x`. Para comparar se dois valores são iguais, o Portugol usa outro sinal, o `==`, que você vai usar a partir do capítulo 6.

### Declaração, inicialização e atribuição

Três operações aparecem o tempo todo nos programas, e vale a pena separá-las desde já:

| Operação | Exemplo | O que acontece |
| --- | --- | --- |
| Declaração | `inteiro idade` | Cria a variável e define o tipo. Ela ainda não tem valor. |
| Declaração com inicialização | `inteiro idade = 15` | Cria a variável e já dá o valor inicial. |
| Atribuição | `idade = 16` | Guarda um valor numa variável que já existe. |
| Uso do valor | `escreva(idade)` | Consulta o valor guardado, sem mudá-lo. |

As duas primeiras linhas são formas alternativas de criar a mesma variável; num programa, você escolhe uma delas. A primeira atribuição de uma variável declarada sem valor também a inicializa. A ordem importa: uma variável só pode ser usada depois de declarada e de receber um valor.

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

As duas variáveis são declaradas sem valor e inicializadas nas duas atribuições seguintes.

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

O lado direito também pode ser outra variável. Para os tipos básicos estudados aqui, atribuir o valor de uma variável a outra faz com que ambas tenham o mesmo valor naquele momento. Atribuições posteriores a uma delas não alteram automaticamente a outra.

```portugol
programa {
	funcao inicio() {
		real notaProva = 7.5
		real notaRecuperacao

		// copia 7.5 para notaRecuperacao
		notaRecuperacao = notaProva
		// muda só notaProva
		notaProva = 4.0
	}
}
```

Um teste de mesa mostra o estado das duas variáveis depois de cada comando. Nesta tabela, uma célula vazia indica que a variável ainda não foi declarada, e `NI`, que ela foi declarada, mas não inicializada:

| Comando | `notaProva` | `notaRecuperacao` |
| --- | --- | --- |
| `real notaProva = 7.5` | 7.5 | |
| `real notaRecuperacao` | 7.5 | NI |
| `notaRecuperacao = notaProva` | 7.5 | 7.5 |
| `notaProva = 4.0` | 4.0 | 7.5 |

No fim, `notaProva` vale `4.0` e `notaRecuperacao` continua valendo `7.5`. A cópia aconteceu na terceira linha, e mudar uma variável depois disso não muda a outra.

### Tipos combinando

O valor precisa combinar com o tipo da variável. Quando não combina, o Portugol Studio faz uma de três coisas: aceita, aceita com um aviso (porque converte o valor) ou mostra um erro e não executa o programa. Os resultados abaixo são os do Portugol Studio 2.7.5:

| Declaração | Resultado | Por quê |
| --- | --- | --- |
| `inteiro idade = 15` | Aceita | Valor inteiro em variável `inteiro`. |
| `real nota = 8` | Aceita, com aviso | O inteiro `8` é convertido para `real`, e a variável guarda `8.0`. Nada se perde. |
| `inteiro idade = 15.0` | Aceita, com aviso | `15.0` é um valor `real`. O Portugol Studio avisa que o valor será truncado; aqui o resultado é `15`, mas o certo é escrever `15`. |
| `inteiro idade = 15.5` | Aceita, com aviso | O valor é truncado: a variável guarda `15`. A parte fracionária é descartada, sem arredondar. |
| `inteiro idade = "15"` | Erro | Com aspas, `"15"` é uma `cadeia`. |
| `cadeia turma = 1A` | Erro | Faltam as aspas: `"1A"`. |
| `caracter turno = "M"` | Erro | Aspas duplas formam uma `cadeia`; para `caracter`, use `'M'`. |
| `logico pagou = "verdadeiro"` | Erro | Com aspas é texto. O valor lógico é `verdadeiro`, sem aspas. |

Um aviso não impede a execução, mas merece atenção. Os dois avisos da tabela aparecem assim na aba Mensagens, com a crase errada do próprio Portugol Studio:

> O valor da expressão á direita da atribuição será automaticamente convertido de "inteiro" para "real"
>
> O valor da expressão á direita da atribuição será truncado

O segundo é o mais traiçoeiro: o programa roda, e uma informação pode sumir sem que ninguém perceba. Evite atribuir um `real` a uma variável `inteiro`. E repare que a conversão muda o valor, não o tipo: depois de `inteiro idade = 15.5`, a variável `idade` continua sendo `inteiro` e guarda `15`.

Já os erros aparecem com uma mensagem como esta, e o programa não começa a executar:

> Tipos incompatíveis! Não é possível atribuir uma expressão do tipo "cadeia" à uma expressão do tipo "inteiro".

---

## 3.5 Constantes com const

Alguns valores nunca mudam durante o programa. Na escola da Bia, a média para aprovação é sempre 7.0, e cada bimestre tem sempre 3 provas. Para esses casos existem as constantes: variáveis trancadas com cadeado, cujo valor é definido uma vez e não pode mais ser alterado.

Declara-se uma constante com a palavra `const` antes do tipo, e o valor é obrigatório na declaração:

```portugol
programa {
	funcao inicio() {
		const real MEDIA_MINIMA = 7.0
		const inteiro QUANTIDADE_PROVAS = 3

		escreva("Para ser aprovado, é preciso média ")
		escreva(MEDIA_MINIMA, "\n")
		escreva("O bimestre tem ", QUANTIDADE_PROVAS)
		escreva(" provas\n")
	}
}
```

```saida
Para ser aprovado, é preciso média 7.0
O bimestre tem 3 provas
```

Por convenção, nomes de constantes são escritos em maiúsculas, com as palavras separadas por `_`. Assim, só de olhar, você sabe que aquele valor não deve mudar. Mas quem impede a mudança é a palavra `const`, e não as maiúsculas. Este programa roda sem reclamar e mostra `20`:

```portugol
programa {
	funcao inicio() {
		inteiro TOTAL = 10
		TOTAL = 20
		escreva(TOTAL)
	}
}
```

Sem `const`, `TOTAL` é uma variável comum, só que com um nome que engana quem lê. Não é um modelo a seguir: no padrão do livro, uma variável vai em camelCase.

Vantagens de usar constantes:

- **Clareza:** `MEDIA_MINIMA` diz o que o número significa; um `7.0` solto no código, não.
- **Manutenção:** se a escola mudar a média para 6.0, você troca uma linha, e não cada `7.0` espalhado pelo programa.
- **Segurança:** se, por engano, o código tentar fazer `MEDIA_MINIMA = 5.0`, o Portugol Studio mostra um erro em vez de aceitar: "MEDIA_MINIMA" é uma constante, e portanto, não pode ter seu valor alterado após a inicialização.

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

A diferença é toda das aspas: `nome` (sem aspas) é a variável, e o `escreva` mostra o valor guardado nela; `"nome"` (com aspas) é o texto n-o-m-e.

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
		escreva("Nome:        ", nome, "\n")
		escreva("Turma:       ", turma)
		escreva(" (turno ", turno, ")\n")
		escreva("Idade:       ", idade, " anos\n")
		escreva("Matriculada: ", matriculada, "\n")
		escreva("Notas:       ", nota1, " | ")
		escreva(nota2, " | ", nota3, "\n")
	}
}
```

```saida
===== FICHA DA ALUNA =====
Nome:        Beatriz Souza
Turma:       1A (turno M)
Idade:       15 anos
Matriculada: verdadeiro
Notas:       6.5 | 8.0 | 9.5
```

O programa tem duas partes: primeiro guarda os dados, depois mostra a ficha. A primeira parte começa pelos dados da aluna:

```portugol trecho
		cadeia nome = "Beatriz Souza"
		cadeia turma = "1A"
		caracter turno = 'M'
		inteiro idade = 15
		logico matriculada = verdadeiro
```

Cada dado recebeu o tipo que combina com o seu significado. O nome e a turma são do tipo `cadeia`: a turma tem um dígito, mas ninguém faz conta com ela. O turno é um único símbolo, então é `caracter`, com aspas simples. A idade em anos completos é `inteiro`. E a situação da matrícula tem só duas respostas possíveis, por isso é `logico`, com `verdadeiro` sem aspas. Todas as variáveis são declaradas e inicializadas na mesma linha.

As notas podem ter parte fracionária, então são do tipo `real`, escritas com ponto:

```portugol trecho
		real nota1 = 6.5
		real nota2 = 8.0
		real nota3 = 9.5
```

A segunda parte mostra os valores. Veja as linhas da turma e da matrícula:

```portugol trecho
		escreva("Turma:       ", turma)
		escreva(" (turno ", turno, ")\n")
		escreva("Idade:       ", idade, " anos\n")
		escreva("Matriculada: ", matriculada, "\n")
```

Os itens alternam textos fixos e variáveis. O `escreva` não coloca espaço sozinho entre os itens, por isso os espaços estão dentro das aspas: em `" (turno "`, há um espaço antes do parêntese e outro depois da palavra. Os rótulos têm todos a mesma largura, 13 caracteres contando os espaços, e é por isso que os valores começam na mesma coluna. A linha da turma foi dividida em dois `escreva` só para caber na página; como nenhum dos dois tem `\n` no meio, a saída fica numa linha só. A variável `logico` aparece na tela como `verdadeiro`, e o `real` `8.0` aparece com o `.0`.

> **Antes de seguir:**
>
> 1. O que apareceria na tela se a linha da turma fosse `escreva("Turma:", turma, "(turno", turno, ")\n")`?
> 2. Se a declaração da segunda nota fosse `real nota2 = 8`, o que mudaria na saída? E na aba Mensagens?

### Usando variáveis em contas simples

O lado direito de uma atribuição também pode ser uma conta. Você vai estudar todos os operadores no capítulo 4, mas a subtração da matemática já resolve um problema clássico:

**Exemplo 3.2 – Idade pelo ano de nascimento**

```portugol
programa {
	funcao inicio() {
		inteiro anoAtual = 2026
		inteiro anoNascimento = 2011
		// declarada sem valor: vai receber o resultado
		inteiro idade

		// o lado direito é calculado primeiro: 15
		idade = anoAtual - anoNascimento

		// um comando longo pode continuar na linha
		// de baixo, depois de uma vírgula
		escreva(
			"Quem nasceu em ", anoNascimento,
			" faz ", idade, " anos em ",
			anoAtual, ".\n"
		)
	}
}
```

```saida
Quem nasceu em 2011 faz 15 anos em 2026.
```

A variável `idade` é declarada sem valor, porque o valor dela ainda vai ser calculado. Na atribuição, o Portugol Studio calcula primeiro `anoAtual - anoNascimento` (2026 − 2011 = 15) e só então guarda o resultado em `idade`. O `escreva` mostra textos e três variáveis na mesma frase. Ele foi escrito em várias linhas para caber na página: o Portugol Studio aceita a quebra depois de uma vírgula ou do parêntese, e a saída continua numa linha só.

> **Antes de seguir:**
>
> 1. O que acontece se a linha `idade = anoAtual - anoNascimento` for apagada?
> 2. O que o programa mostra se `anoNascimento` começar valendo 2015?

> **Dica:** "faz 15 anos em 2026" está certo, mas a pessoa pode ainda não ter feito aniversário. Para saber a idade exata, o programa precisaria do mês e do dia. Perceber esse tipo de detalhe é abstração (capítulo 1): decidir o que importa para o problema.

---

## 3.7 Tipagem em outras linguagens

Esta seção é um aprofundamento. Ela não é necessária para os próximos capítulos de Portugol, e você vai voltar a essas ideias no capítulo 16, quando começar a programar em JavaScript.

O primo do Caio, aquele que faz faculdade e programa em Python (capítulo 1), viu a ficha da Bia e estranhou:

> — Para que escrever `inteiro`, `real`, `cadeia`? Em Python eu escrevo `idade = 15` e pronto.

A professora Helena aproveitou a deixa:

> — Cada linguagem trata os tipos de um jeito. Duas perguntas ajudam a comparar: quando os tipos são conferidos? E o que a linguagem faz quando você combina valores de tipos diferentes?

### Estática ou dinâmica

Em uma linguagem com tipagem estática, os tipos das variáveis e das expressões são analisados antes da execução. No Portugol Studio, uma variável declarada como `inteiro` mantém esse tipo. A linguagem pode permitir certas conversões de valores de outros tipos, como você viu na seção 3.4, mas o tipo declarado não muda, e muitas incompatibilidades são detectadas antes de o programa executar. Java e C também têm tipagem estática.

```portugol erro
programa {
	funcao inicio() {
		inteiro idade = 15
		idade = "quinze"
	}
}
```

O Portugol Studio nem começa a executar: a variável é `inteiro`, e `"quinze"` é uma `cadeia`.

Em linguagens com tipagem dinâmica, como Python e JavaScript, o tipo está associado ao valor, e uma mesma variável pode passar a guardar valores de tipos diferentes durante a execução. Em Python, o programa equivalente roda sem reclamar:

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

A função `type()` mostra o tipo do valor guardado naquele momento: primeiro `int` (inteiro), depois `str` (texto).

Escrever o tipo na declaração não é o que define a tipagem estática: algumas linguagens estáticas descobrem o tipo sozinhas, sem que ele seja escrito. O que importa é quando a conferência acontece. Nenhuma das duas formas é melhor em tudo. A tipagem estática funciona como uma rede de proteção, porque muitos erros aparecem antes de o programa rodar. A dinâmica deixa o código mais curto e flexível, mas alguns erros só aparecem durante a execução, às vezes bem longe da linha que os causou.

### Conversões implícitas: forte ou fraca

As linguagens também diferem nas regras para combinar valores de tipos distintos. Algumas operações exigem tipos compatíveis; outras fazem conversões implícitas, isto é, convertem um dos valores sem que o programa peça. O exemplo clássico é somar o texto `"5"` com o número `1`. Em Python:

```python
print("5" + 1)
```

A execução para, e a mensagem de erro termina assim:

```saida
TypeError: can only concatenate str (not "int") to str
```

No Python, o `+` entre um texto e um número não tem regra de conversão: o resultado é um erro de tipo. Isso não quer dizer que o Python nunca converta nada: `5 + 1.5` dá `6.5`, porque ele converte o inteiro para somar com o número fracionário. No JavaScript, as regras são outras:

```javascript
console.log("5" + 1)
console.log("5" - 1)
```

```saida
51
4
```

No primeiro caso, o JavaScript converteu o `1` em texto e juntou os dois: o resultado é a cadeia `"51"`. No segundo, como o `-` só trabalha com números, ele converteu o `"5"` em número, e o resultado é o número `4`.

Por causa dessas regras, Python costuma ser descrito como uma linguagem de tipagem forte, e JavaScript, como uma linguagem de tipagem fraca. Esses termos não têm uma definição única, e duas pessoas podem classificar a mesma linguagem de jeitos diferentes. Eles também não significam que uma linguagem nunca faz conversões implícitas, ou que sempre as faz. E essa classificação é independente da outra: Python e JavaScript são as duas dinâmicas. O próprio Portugol, que recusa tantas combinações, junta texto e número com `+`, como você vai ver no capítulo 4.

| Linguagem | Quando confere os tipos | Exemplo do que acontece |
| --- | --- | --- |
| Portugol | Antes de executar (estática) | `inteiro idade = "quinze"` é erro antes de rodar. |
| Java e C | Antes de executar (estática) | O tipo da variável fica fixo, como no Portugol. |
| Python | Durante a execução (dinâmica) | `"5" + 1` é erro de tipo durante a execução. |
| JavaScript | Durante a execução (dinâmica) | `"5" + 1` dá `"51"`, sem aviso. |

> — Então foi por isso que a senhora começou pelo Portugol? — perguntou a Bia.

> — Foi. Ele reclama cedo, e quem está aprendendo precisa que alguém reclame cedo.

---

## Testes de mesa

Agora há variáveis, e o teste de mesa volta a ser como o do capítulo 1: uma coluna para cada variável e uma linha para cada comando, com o estado de todas as variáveis depois daquele comando. A legenda é a mesma da seção 3.4: uma célula vazia indica que a variável ainda não foi declarada, e `NI`, que ela foi declarada, mas não inicializada. Quando uma variável recebe um valor novo, a tabela mostra só o novo valor.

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
| 2 | `inteiro b` | 4 | NI | |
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

O 9.0 se perdeu: no passo 3, ele foi substituído por 6.0, e nenhuma outra variável tinha uma cópia dele. A Bia resolveu com uma variável auxiliar, que guarda uma cópia antes de o valor ser substituído. É como trocar o conteúdo de dois copos: você precisa de um terceiro copo.

![Figura 3.3 – A troca com um terceiro copo. Cada seta é uma cópia do valor, e a ordem dos três passos é o que salva o 9.0.](figuras/cap03-troca-copos.svg)

Na figura, como nos programas, cada seta copia um valor: a variável de origem continua com o que tinha até receber outro valor.

```portugol
programa {
	funcao inicio() {
		real nota1 = 9.0
		real nota2 = 6.0
		real aux

		aux = nota1     // guarda uma cópia do 9.0
		nota1 = nota2   // agora pode substituir nota1
		nota2 = aux     // e recuperar o 9.0
		escreva(nota1, " ", nota2, "\n")
	}
}
```

| Passo | Comando | nota1 | nota2 | aux | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `real nota1 = 9.0` | 9.0 | | | |
| 2 | `real nota2 = 6.0` | 9.0 | 6.0 | | |
| 3 | `real aux` | 9.0 | 6.0 | NI | |
| 4 | `aux = nota1` | 9.0 | 6.0 | 9.0 | |
| 5 | `nota1 = nota2` | 6.0 | 6.0 | 9.0 | |
| 6 | `nota2 = aux` | 6.0 | 9.0 | 9.0 | |
| 7 | `escreva(...)` | 6.0 | 9.0 | 9.0 | `6.0 9.0` |

Agora sim: as notas foram trocadas. A troca com auxiliar é uma das técnicas mais usadas da programação. Ela volta nos problemas do Treino olímpico deste capítulo e, mais tarde, na ordenação de vetores.

---

## Erros comuns

Os erros deste capítulo são de três espécies. Alguns impedem a execução: o Portugol Studio mostra uma mensagem na aba Mensagens e nem começa. Outros geram só um aviso: o programa roda, mas algo pode ter mudado sem você perceber. E há os que o Portugol Studio não vê, porque o programa está correto para ele: a saída é que sai diferente do esperado.

Comece pelo programa do Caio da situação-problema. Com as três linhas, o Portugol Studio mostra uma única mensagem, sobre a vírgula da linha 4, e para ali. Corrigida essa linha, aparecem as mensagens da linha 3. Veja esse caso isolado:

```portugol erro numerado
programa {
	funcao inicio() {
		nome da aluna = "Beatriz"
	}
}
```

Ao executar, o Portugol Studio mostra cinco mensagens, todas da linha 3. Entre elas:

```saida
A variável "nome" não foi declarada neste escopo.
A variável "da" não foi declarada neste escopo.
A variável "aluna" não foi declarada neste escopo.
```

As outras duas dizem que uma expressão "não faz sentido se estiver sozinha no código". As mensagens parecem estranhas, mas contam o que aconteceu. O espaço separa as palavras, então o Portugol Studio leu três nomes soltos, `nome`, `da` e `aluna`, e não encontrou nenhuma variável com esses nomes. A expressão "neste escopo" quer dizer "neste trecho do programa": o nome precisa ter sido declarado num lugar que esse trecho enxerga. O capítulo 15 explica o escopo em detalhes. A correção junta as palavras e declara a variável com o tipo:

```portugol
programa {
	funcao inicio() {
		cadeia nomeDaAluna = "Beatriz"
	}
}
```

### Erros que impedem a execução

**1. Nome de variável com espaço.**
`nome da aluna = "Beatriz"`. É o caso que você acabou de ver.
**Como corrigir:** junte as palavras em camelCase: `nomeDaAluna`.

**2. Usar a variável sem declará-la.**
Mesmo com o nome certo, `nomeDaAluna = "Beatriz"` sozinho é erro: a variável não foi criada. A mensagem é a mesma do caso anterior: `A variável "nomeDaAluna" não foi declarada neste escopo.`
**Como corrigir:** declare antes, com o tipo: `cadeia nomeDaAluna = "Beatriz"`.

**3. Usar uma variável que ainda não recebeu valor.**
`inteiro total` seguido de `escreva(total)`. O Portugol Studio não executa, e a mensagem começa assim: `A variável "total" não foi inicializada. Você deve inicializar a variável antes de poder utilizá-la no programa.`
**Como corrigir:** dê um valor à variável (na declaração ou numa atribuição) antes de usá-la.

**4. Vírgula no lugar do ponto decimal.**
`nota1 = 6,5`. Para o Portugol Studio, a vírgula separa itens, e um `5` solto depois dela não faz sentido.
**Como corrigir:** `nota1 = 6.5`.

**5. Tipo errado para o valor.**
`caracter turma = "1A"`, `cadeia idade = 15`, `inteiro idade = "15"`. A mensagem começa com `Tipos incompatíveis!`.
**Como corrigir:** `"1A"` tem dois caracteres, então é `cadeia`; idade é número, então é `inteiro`, sem aspas.

**6. Tentar mudar uma constante.**
`MEDIA_MINIMA = 6.0` mais abaixo no código dá erro.
**Como corrigir:** se o valor precisa mudar durante o programa, ele é uma variável, e não uma constante. Se ele mudou só porque a regra da escola mudou, altere o valor na declaração da constante.

**7. Escrever acento em nome de variável.**
`real média`.
**Como corrigir:** `real media`. Não use acentos nem `ç` em identificadores. Textos entre aspas e comentários podem ter acentos à vontade.

**8. Escrever o mesmo nome de dois jeitos.**
`real notaFinal = 8.0` e, mais abaixo, `escreva(notafinal)`. Para o Portugol Studio, são nomes diferentes, e ele avisa: `A variável "notafinal" não foi declarada neste escopo.`
**Como corrigir:** siga um padrão só (neste livro, camelCase) e copie o nome exatamente como foi declarado.

### Avisos

**9. Guardar um real numa variável inteiro.**
`inteiro altura = 1.65`. O programa roda, só com o aviso de que o valor será truncado, e a altura vira `1`.
**Como corrigir:** altura pode ter parte fracionária, então é `real`.

### Erros na saída ou na lógica

**10. Colocar aspas no nome da variável.**
`escreva("nome")` mostra a palavra `nome`, e não `Beatriz`.
**Como corrigir:** variável vai sem aspas: `escreva(nome)`. Texto fixo vai com aspas.

**11. Esquecer os espaços entre os itens do escreva.**
`escreva("Idade:", idade, "anos")` mostra `Idade:15anos`.
**Como corrigir:** coloque os espaços dentro das aspas: `escreva("Idade: ", idade, " anos")`.

**12. Trocar dois valores com duas atribuições.**
É o erro do Teste 2. Estas duas linhas deixam as duas variáveis com o mesmo valor:

```text
a = b
b = a
```

**Como corrigir:** use uma terceira variável e três atribuições, nesta ordem:

```text
aux = a
a = b
b = aux
```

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

Nos exercícios deste capítulo, os valores das variáveis são escritos no próprio código: a leitura pelo teclado só aparece no capítulo 5.

### Fixação

**Exercício 3.1** Para cada dado, escolha o tipo mais adequado (`inteiro`, `real`, `caracter`, `cadeia` ou `logico`) e justifique pelo significado do dado:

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

i) `_contador`

**Exercício 3.3** Analise cada declaração. Diga se ela é válida, se pode produzir um aviso ou uma conversão indesejada, ou se contém um erro que impede a execução. Quando necessário, reescreva a declaração com o tipo e a forma de escrever o valor mais adequados ao dado.

a) `inteiro idade = 15.0`

b) `cadeia turma = 1A`

c) `real altura = 1,72`

d) `caracter conceito = "B"`

e) `logico aprovado = "falso"`

f) `real media = 7`

**Exercício 3.4** Explique a diferença entre `escreva(turma)` e `escreva("turma")`. O que cada um mostra se `turma` guarda `"1A"`?

### Aplicação

**Exercício 3.5** Faça um programa que declare variáveis para o seu nome, sua idade, sua altura e a resposta para "gosta de jogos?", atribua valores a elas no próprio código e mostre tudo numa ficha, uma informação por linha.

**Exercício 3.6** A cantina quer um programa com as informações de um produto. Declare variáveis para o nome (`"Coxinha"`), o preço (`5.50`), o código do produto (`17`) e se ele está disponível (`verdadeiro`), e mostre:

```saida
Produto: Coxinha (código 17)
Preço: R$ 5.5
Disponível: verdadeiro
```

O preço aparece como `5.5`: para o Portugol Studio, `5.50` e `5.5` são o mesmo número, e ele não mostra o zero do fim. Mostrar sempre duas casas decimais não é exigido neste capítulo.

**Exercício 3.7** Faça um programa com duas constantes, `NOME_ESCOLA` e `ANO_LETIVO`, e mostre uma frase neste modelo:

```text
Bem-vindo à <nome da escola>! Ano letivo de <ano>.
```

Os trechos entre `< >` não são impressos: eles marcam o lugar dos valores das constantes. Escolha você o nome da escola e o ano.

**Exercício 3.8** Adapte o Exemplo 3.2 para uma pessoa que completará menos de 18 anos no ano atual. Acrescente uma variável chamada `faltam` e, usando uma subtração, mostre quantos anos faltam para o ano em que ela completará 18 anos. Use apenas o ano de nascimento e o ano atual, como no exemplo original.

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

Esta técnica funciona para os valores apresentados. A soma intermediária, porém, pode ultrapassar o limite de um `inteiro`, e o que acontece nesse caso depende da linguagem e do ambiente. Em programas comuns, prefira a troca com auxiliar, que é mais clara.

**Exercício 3.13** O programa abaixo deveria exibir `Bia tem 15 anos e média 8.0`, mas contém problemas de sintaxe, de tipos e de formatação da saída. Identifique e corrija todos eles, mantendo os dados apresentados.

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
		escreva(P, ": restam ", x, " unidades")
		escreva(" (mínimo ", minimo, ")\n")
	}
}
```

**Exercício 3.15** Este exercício é sobre a seção 3.7, de aprofundamento. Sem executar, indique o que acontece em cada situação no Python e no JavaScript. Nos itens a e b, explique as diferenças nas regras de conversão implícita de tipos. No item c, explique a relação do comportamento com a tipagem dinâmica. Ao final, relacione os dois primeiros itens ao uso informal dos termos tipagem forte e tipagem fraca.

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

> **Dica:** o exemplo 2 pode parecer trivial, mas é um "caso de borda": a troca precisa funcionar mesmo quando os dois valores são iguais.

### Problema 2 – Rodízio das cadeiras

Na aula de Educação Física, três alunos estão sentados em três cadeiras, guardados nas variáveis `c1`, `c2` e `c3`. Ao apito, cada um vai para a cadeira da esquerda: quem estava na `c2` vai para a `c1`, quem estava na `c3` vai para a `c2`, e quem estava na `c1` dá a volta e vai para a `c3`.

- **Tarefa:** fazer o rodízio nas variáveis e mostrar quem ficou em cada cadeira.
- **Entrada:** não há leitura. O programa começa com `cadeia c1`, `cadeia c2` e `cadeia c3` com os nomes do exemplo.
- **Saída:** uma linha com os valores de `c1`, `c2` e `c3` depois do rodízio, separados por um espaço, terminada com quebra de linha.
- **Restrições:** os nomes têm de 1 a 20 letras, sem espaço; use no máximo uma variável auxiliar; o rodízio precisa mudar os valores das variáveis (não vale só mudar a ordem no `escreva`).

| Exemplo | Entrada (valores iniciais) | Saída |
| --- | --- | --- |
| 1 | `c1 = "Ana"`, `c2 = "Bia"`, `c3 = "Caio"` | `Bia Caio Ana` |
| 2 | `c1 = "X"`, `c2 = "Y"`, `c3 = "Z"` | `Y Z X` |
| 3 | `c1 = "Ana"`, `c2 = "Bia"`, `c3 = "Ana"` | `Bia Ana Ana` |

> **Dica:** qual valor seria perdido primeiro? Guarde só ele na auxiliar.

---

## Resumo do capítulo

- Uma variável tem um nome e, no Portugol Studio, um tipo; o valor dela pode mudar durante a execução. Ela guarda só o último valor recebido. A analogia da gaveta ajuda a acompanhar esse estado.
- Os tipos básicos são `inteiro`, `real` (pode ter parte fracionária; escreve-se com ponto), `caracter` (um caractere, entre aspas simples), `cadeia` (sequência de caracteres, entre aspas duplas) e `logico` (`verdadeiro` ou `falso`). O tipo se escolhe pelo significado do dado: telefone e CEP, por exemplo, são `cadeia`.
- Declarar é criar a variável (tipo seguido do nome); inicializar é dar o primeiro valor, na declaração ou numa atribuição; atribuir é guardar um valor numa variável que já existe. Uma variável não inicializada não pode ser usada, e isso é diferente de valer `0`, `falso` ou `""`.
- Identificadores começam com letra ou `_`, seguidos de letras, dígitos ou `_`; não têm espaço nem acento e não podem ser palavras da linguagem. Maiúsculas e minúsculas fazem diferença.
- Neste livro, variáveis usam camelCase e constantes usam maiúsculas com `_`. Essa é uma convenção de nomenclatura: quem impede a mudança de uma constante é a palavra `const`.
- A atribuição (`=`, lida "recebe") calcula o lado direito e guarda o resultado na variável da esquerda. Para os tipos básicos, atribuir uma variável a outra copia o valor naquele momento.
- Quando o valor não combina com o tipo, o Portugol Studio aceita com aviso (como `real nota = 8` ou `inteiro idade = 15.5`, que é truncado para `15`) ou mostra um erro e não executa (como `inteiro idade = "15"`).
- No `escreva`, variáveis vão sem aspas e podem ser misturadas com textos, separadas por vírgula. O `escreva` não coloca espaços entre os itens.
- No teste de mesa, uma coluna por variável e uma linha por comando mostram o estado do programa passo a passo. Variável não declarada e variável não inicializada são situações diferentes.
- Para trocar os valores de duas variáveis, a técnica recomendada é a variável auxiliar.
- Na tipagem estática (Portugol, Java, C), os tipos são conferidos antes da execução e o tipo da variável não muda; na dinâmica (Python, JavaScript), o tipo está no valor. As regras de conversão implícita são outra questão: forte e fraca são termos informais para descrevê-las.
