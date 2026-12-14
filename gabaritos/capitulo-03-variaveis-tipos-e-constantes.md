# Gabarito comentado – Capítulo 3 – Variáveis, tipos e constantes

**Antes de seguir (Exemplo 3.1).**

1. A linha mostraria `Turma:1A(turnoM)`, tudo grudado, porque o `escreva` não coloca espaço entre os itens.
2. Nada muda na saída: a variável guarda `8.0` e a ficha continua mostrando `8.0`. Na aba Mensagens aparece o aviso de que o valor será convertido de "inteiro" para "real".

**Antes de seguir (Exemplo 3.2).**

1. O programa deixa de executar. O `escreva` usa `idade`, que foi declarada mas nunca recebeu valor, e o Portugol Studio mostra o erro `A variável "idade" não foi inicializada`.
2. `Quem nasceu em 2015 faz 11 anos em 2026.`

**Para pensar.** A saída é `232`, tudo junto.

| Passo | Comando | x | y | z | Saída na tela |
| --- | --- | --- | --- | --- | --- |
| 1 | `inteiro x = 1, y = 2, z = 3` | 1 | 2 | 3 | |
| 2 | `x = y` | 2 | 2 | 3 | |
| 3 | `y = z` | 2 | 3 | 3 | |
| 4 | `z = x` | 2 | 3 | 2 | |
| 5 | `escreva(x, y, z)` | 2 | 3 | 2 | `232` |

No passo 4, `x` já vale 2 (recebeu o valor de `y` no passo 2), então `z` recebe 2, e não 1. O valor 1 se perdeu no passo 2. E como o `escreva` não coloca espaço entre os itens, os três números saem grudados.

**Exercício 3.1**

a) `inteiro`: não existe meio aluno.
b) `real`: preço tem centavos.
c) `cadeia`: é texto.
d) `logico`: sim ou não.
e) `cadeia`: é um identificador, e não uma quantidade. Ninguém faz conta com telefone, e ele pode ter parênteses, hífen e zeros à esquerda.
f) `caracter`: um único caractere.
g) `real`: pode ser 27.5 graus, ou negativa.
h) `cadeia`: também é um identificador. Não se faz conta com CEP, e ele tem hífen e pode começar com zero.

Outras respostas podem ser aceitas se a justificativa for coerente com o problema. Por exemplo, um programa que só registra temperaturas inteiras de um termômetro sem casas decimais poderia usar `inteiro` no item g.

**Exercício 3.2**

a) `notaFinal`: válido.
b) inválido, começa com número; use `nota2`.
c) inválido, tem espaço; use `notaFinal`.
d) inválido, tem acento; use `media`.
e) `nota_2`: válido.
f) inválido, `real` é palavra da linguagem; use `valorReal`.
g) `totalDeGols`: válido.
h) inválido, tem `ç` e hífen; use `precoLanche`.
i) `_contador`: válido, porque um identificador pode começar com `_`. No padrão do livro, porém, o nome seria `contador`.

**Exercício 3.3**

a) aceita, com aviso. `15.0` é um valor `real`, e o Portugol Studio avisa que o valor será truncado. Aqui o resultado é 15 e nada se perde, mas o certo é escrever o valor no tipo da variável: `inteiro idade = 15`.
b) erro que impede a execução: faltam aspas. `cadeia turma = "1A"`.
c) erro que impede a execução: vírgula decimal. `real altura = 1.72`.
d) erro que impede a execução: aspas duplas formam uma `cadeia`. `caracter conceito = 'B'`.
e) erro que impede a execução: com aspas vira texto. `logico aprovado = falso`.
f) aceita, com aviso de conversão de "inteiro" para "real". A variável guarda `7.0` e nada se perde. Para não ter aviso, escreva `real media = 7.0`.

Comportamentos conferidos no Portugol Studio 2.7.5.

**Exercício 3.4** `escreva(turma)` mostra o conteúdo da variável: `1A`. `escreva("turma")` mostra o texto `turma`, porque está entre aspas.

**Exercício 3.5** Resposta possível:

```portugol
programa {
	funcao inicio() {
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

**Exercício 3.6**

```portugol
programa {
	funcao inicio() {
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

Comentário: o preço aparece como `5.5`, e não `5.50`, porque o zero no fim não muda o valor do número. A formatação com duas casas decimais não é exigida neste capítulo.

**Exercício 3.7**

```portugol
programa {
	funcao inicio() {
		const cadeia NOME_ESCOLA = "Escola Técnica Estadual"
		const inteiro ANO_LETIVO = 2026

		escreva("Bem-vindo à ", NOME_ESCOLA)
		escreva("! Ano letivo de ", ANO_LETIVO, ".\n")
	}
}
```

**Exercício 3.8**

```portugol
programa {
	funcao inicio() {
		inteiro anoAtual = 2026
		inteiro anoNascimento = 2011
		inteiro idade
		inteiro faltam

		idade = anoAtual - anoNascimento
		faltam = 18 - idade

		escreva("Quem nasceu em ", anoNascimento, " faz ")
		escreva(idade, " anos em ", anoAtual, ".\n")
		escreva("Faltam ", faltam, " anos para o ano em que")
		escreva(" essa pessoa completa 18.\n")
	}
}
```

```saida
Quem nasceu em 2011 faz 15 anos em 2026.
Faltam 3 anos para o ano em que essa pessoa completa 18.
```

Comentário: o enunciado pede uma pessoa que completará menos de 18 anos no ano atual, porque, para quem já passou dos 18, a subtração daria zero ou um número negativo. Tratar esses casos exige uma decisão, assunto do capítulo 6. Outra conta correta é `faltam = (anoNascimento + 18) - anoAtual`.

**Exercício 3.9** Saída: `Bia marcou 5 gols`.

| Passo | Comando | jogador | gols | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | `cadeia jogador = "Caio"` | Caio | | |
| 2 | `inteiro gols = 2` | Caio | 2 | |
| 3 | `jogador = "Bia"` | Bia | 2 | |
| 4 | `gols = gols + 3` | Bia | 5 | |
| 5 | `escreva(...)` | Bia | 5 | `Bia marcou 5 gols` |

**Exercício 3.10** Resposta possível:

```portugol
programa {
	funcao inicio() {
		const real MEDIA_MINIMA = 7.0

		escreva("A média para aprovação é ", MEDIA_MINIMA, ".\n")
		escreva("Quem tirar menos de ", MEDIA_MINIMA, " vai para a recuperação.\n")
		escreva("Na recuperação, a meta continua sendo ", MEDIA_MINIMA, ".\n")
	}
}
```

Vantagens: (1) se a escola mudar a média para 6.0, basta trocar uma linha, em vez de procurar o `7.0` em três lugares (e correr o risco de esquecer um); (2) o nome `MEDIA_MINIMA` explica o que o número significa, o que um `7.0` solto não faz. Uma terceira: o Portugol Studio impede que o valor seja alterado por engano.

**Exercício 3.11**

```portugol
programa {
	funcao inicio() {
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

**Exercício 3.12** Funciona.

| Passo | Comando | a | b |
| --- | --- | --- | --- |
| 0 | (valores iniciais) | 5 | 3 |
| 1 | `a = a + b` | 8 | 3 |
| 2 | `b = a - b` | 8 | 5 |
| 3 | `a = a - b` | 3 | 5 |

No fim, `a = 3` e `b = 5`: trocados. O truque é que, no passo 1, `a` guarda a soma dos dois, e a partir da soma dá para recuperar cada um. É o mesmo truque do "Para pensar" do capítulo 1. Na prática, a troca com auxiliar é mais usada: é mais fácil de ler e funciona com qualquer tipo, inclusive `cadeia`.

Para o professor: no Portugol Studio 2.7.5, `2147483647 + 1` dá `-2147483648` (o valor "dá a volta"). Mesmo assim, a troca por somas costuma dar certo nesse ambiente, porque a subtração "dá a volta" de novo. Em outras linguagens o comportamento muda. Não é preciso discutir isso com o aluno; basta a ressalva do enunciado.

**Exercício 3.13** Os problemas são:

1. `Bia` sem aspas: o Portugol Studio procura uma variável chamada `Bia`. Correção: `"Bia"`.
2. `"15"` com aspas numa variável `inteiro`: tipos incompatíveis. Correção: `15`.
3. `média` com acento: identificador inválido. Correção: `media`.
4. `8,0` com vírgula: o separador decimal é o ponto. Correção: `8.0`.
5. O `escreva` usa `media`, sem acento, que não é o nome declarado. Some quando o item 3 é corrigido.
6. Faltam os espaços dentro das aspas do `escreva`: a saída ficaria `Biatem15anos e média8.0`.

Quem contar o item 5 junto com o 3 chega a cinco problemas; as duas contagens estão certas. No Portugol Studio 2.7.5, a primeira execução só mostra os erros da linha 5 (o acento e a vírgula); os outros aparecem depois que eles são corrigidos. Programa corrigido:

```portugol
programa {
	funcao inicio() {
		cadeia nome = "Bia"
		inteiro idade = 15
		real media = 8.0
		escreva(nome, " tem ", idade)
		escreva(" anos e média ", media, "\n")
	}
}
```

**Exercício 3.14** Resposta possível:

```portugol
programa {
	funcao inicio() {
		const inteiro ESTOQUE_MINIMO = 10
		cadeia produto = "Coxinha"
		inteiro estoqueInicial = 40
		inteiro vendidas = 25
		inteiro restantes
		restantes = estoqueInicial - vendidas
		escreva(produto, ": restam ", restantes, " unidades")
		escreva(" (mínimo ", ESTOQUE_MINIMO, ")\n")
	}
}
```

Saída, igual à do original: `Coxinha: restam 15 unidades (mínimo 10)`.

| Nome antigo | Nome novo | Motivo |
| --- | --- | --- |
| `minimo` | `ESTOQUE_MINIMO` | É uma constante, então vai em maiúsculas com `_`. E "mínimo de quê?": o nome novo responde. |
| `P` | `produto` | Uma letra só não diz nada, e a maiúscula foge do padrão. |
| `q1` | `estoqueInicial` | Abreviação que só o autor entende. |
| `Vendidas` | `vendidas` | Variável começa com minúscula no camelCase. |
| `x` | `restantes` | Diz o que a conta calcula. |

Outros nomes servem, desde que digam o que guardam e sigam o mesmo padrão. Confira que a constante foi renomeada em todos os lugares em que aparece e que o cálculo e os valores ficaram iguais.

**Exercício 3.15**

| Caso | Python | JavaScript |
| --- | --- | --- |
| a) `"10" + 5` | Erro de tipo (`TypeError`): não junta texto com número. | `"105"`: transforma o 5 em texto e junta. |
| b) `"10" - 5` | Erro de tipo (`TypeError`). | `5`: como `-` só vale para números, transforma o `"10"` em número. |
| c) `3`, depois `"três"` | Funciona: a variável passa a guardar um texto. | Funciona do mesmo jeito (com `let`). |

Os casos a e b mostram regras de conversão implícita diferentes: o Python não converte texto em número nem número em texto nessas operações e para com um erro de tipo; o JavaScript converte um dos valores por conta própria, e o resultado depende do operador (`+` junta textos, `-` faz conta). O caso c é outra questão: mostra que as duas linguagens têm tipagem dinâmica, em que o tipo está no valor e a mesma variável pode guardar valores de tipos diferentes. Relacionando: por causa de a e b, o Python costuma ser chamado de linguagem de tipagem forte e o JavaScript, de tipagem fraca, termos informais e sem definição única. No Portugol, o caso c seria erro de compilação, porque a tipagem é estática.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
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
programa {
	funcao inicio() {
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

Comentário: a ordem das atribuições importa. Se você fizesse `c2 = c3` antes de `c1 = c2`, o valor original de `c2` (`Bia`) se perderia e seria preciso uma segunda auxiliar. Com o exemplo 2, a saída é `Y Z X`. Com o exemplo 3 (`Ana`, `Bia`, `Ana`), a auxiliar guarda `Ana`, e a saída é `Bia Ana Ana`: o programa não precisa saber que há nomes repetidos.
