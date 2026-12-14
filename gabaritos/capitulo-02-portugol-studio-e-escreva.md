# Gabarito comentado – Capítulo 2 – Conhecendo o Portugol Studio e o comando escreva

**Para pensar.** A saída é:

```text
A

BC
E
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("A\n")` | `A`<br>`▌` | Linha 2, início |
| 2 | `escreva("\nB")` | `A`<br>(linha em branco)<br>`B▌` | Linha 3, depois de `B` |
| 3 | `escreva("C\n")` | `A`<br>(linha em branco)<br>`BC`<br>`▌` | Linha 4, início |
| 4 | `// escreva("D\n")` | (nada muda: é comentário) | Linha 4, início |
| 5 | `escreva("E")` | `A`<br>(linha em branco)<br>`BC`<br>`E▌` | Linha 4, depois de `E` |

O detalhe que engana: no passo 2, o `\n` vem antes do `B`. Como o cursor já estava no começo da linha 2, esse `\n` deixa a linha 2 em branco. E como `"\nB"` não termina com `\n`, o `C` aparece colado no `B`.

**Exercício 2.1**

```portugol
programa {
	funcao inicio() {
		escreva("Oi")
	}
}
```

As lacunas são `programa`, `funcao`, `inicio` e a chave `}` que fecha o programa.

**Exercício 2.2** `\n` leva o cursor para o começo da linha de baixo, por exemplo `escreva("Linha 1\nLinha 2")`. `\t` leva o cursor até a próxima coluna de tabulação e serve para alinhar valores, por exemplo `escreva("Nome:\tBia")`. Nenhum dos dois aparece na tela como texto.

**Exercício 2.3**

a) Aparece: `Bom dia!`.
b) Não aparece: começa com `//`, é comentário.
c) Não aparece: está entre `/*` e `*/`.
d) Aparece, e mostra `// isso não é comentário`: o `//` está dentro das aspas, então faz parte da cadeia. Dentro de uma cadeia, `//` e `/*` são só texto.

**Exercício 2.4**

a) Correta.
b) Errada: `Escreva` com maiúscula; corrigindo, `escreva("Olá, turma!")`.
c) Errada: falta fechar as aspas antes do parêntese; corrigindo, `escreva("Olá, turma!")`.
d) Errada: faltam as aspas; corrigindo, `escreva("Olá, turma!")`.
e) Correta, e ainda pula de linha no fim.

**Exercício 2.5** Resposta possível:

```portugol
programa {
	funcao inicio() {
		escreva("Beatriz Souza\n")
		escreva("Turma 1A\n")
		escreva("Escola Técnica Estadual\n")
	}
}
```

Comentário: sem os `\n`, as três informações sairiam grudadas numa linha só.

**Exercício 2.6**

```portugol
programa {
	funcao inicio() {
		escreva("CARDÁPIO DA CANTINA\n")
		escreva("Coxinha\t\tR$ 5,00\n")
		escreva("Suco\t\tR$ 4,00\n")
		escreva("Pão de queijo\tR$ 3,50\n")
	}
}
```

Comentário: `Coxinha` e `Suco` são curtos, e um `\t` só os levaria para uma coluna antes da de `Pão de queijo`. Por isso eles usam dois `\t`. Se no seu console a tabulação tiver outro tamanho, ajuste a quantidade de `\t` até alinhar. Repare também que o preço é escrito com vírgula: dentro das aspas é só texto, e não um número.

**Exercício 2.7**

```portugol
programa {
	funcao inicio() {
		escreva("Segunda: Matemática\nTerça: Português\nQuarta: Lógica de Programação\n")
	}
}
```

**Exercício 2.8** Resposta possível:

```portugol
programa {
	/*
	 * Mostra os dados de identificação de um aluno.
	 * Autora: Bia, turma 1A
	 */
	funcao inicio() {
		// nome completo do aluno
		escreva("Beatriz Souza\n")
		// turma
		escreva("Turma 1A\n")
		// escola
		escreva("Escola Técnica Estadual\n")
	}
}
```

**Exercício 2.9** Resposta possível:

```portugol
programa {
	funcao inicio() {
		escreva("SEGUNDA-FEIRA - TURMA 1A\n\n")
		escreva("07:00\tMatemática\n")
		escreva("07:50\tPortuguês\n")
		escreva("08:40\tLógica de Programação\n")
		escreva("09:30\tIntervalo\n")
		escreva("09:50\tFísica\n")
	}
}
```

Comentário: os horários têm todos o mesmo tamanho (5 caracteres), então um único `\t` alinha a segunda coluna.

**Exercício 2.10**

```portugol
programa {
	funcao inicio() {
		escreva("+--------------------------+\n")
		escreva("| CARTEIRINHA ESTUDANTIL   |\n")
		escreva("| Nome:  Bia               |\n")
		escreva("| Turma: 1A                |\n")
		escreva("+--------------------------+\n")
	}
}
```

Comentário: aqui não se usa `\t`, porque ele poderia desalinhar a borda da direita. Todas as linhas têm 28 caracteres; conte para conferir.

**Exercício 2.11** Os três erros:

| Linha | Erro | Correção |
| --- | --- | --- |
| 3 | `início` com acento | `funcao inicio()` |
| 6 | Parêntese dentro das aspas: a cadeia não fecha | `escreva("1A 3 x 2 1B\n")` |
| 7 | `Escreva` com maiúscula | `escreva("Fim de jogo\n")` |

Programa corrigido:

```portugol
programa {
	funcao inicio() {
		escreva("Placar do interclasse\n")
		escreva("1A 3 x 2 1B\n")
		escreva("Fim de jogo\n")
	}
}
```

Comentário: o Portugol Studio provavelmente vai mostrar só um destes erros de cada vez. Corrija, execute e repita.

**Exercício 2.12** Aparecem 5 linhas, sendo duas em branco:

```text

Bia     Caio

Helena
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("\n")` | (linha em branco)<br>`▌` | Linha 2, início |
| 2 | `escreva("Bia")` | (linha em branco)<br>`Bia▌` | Linha 2, depois de `Bia` |
| 3 | `escreva("\tCaio\n\n")` | (linha em branco)<br>`Bia     Caio`<br>(linha em branco)<br>`▌` | Linha 4, início |
| 4 | `escreva("Helena\n")` | (linha em branco)<br>`Bia     Caio`<br>(linha em branco)<br>`Helena`<br>`▌` | Linha 5, início |

As linhas são: 1 (em branco), 2 (`Bia` e `Caio`), 3 (em branco), 4 (`Helena`) e a linha 5, vazia, onde o cursor parou.

**Exercício 2.13** Resposta possível:

```portugol
programa {
	funcao inicio() {
		escreva("     /\\", "\n")
		escreva("    /  \\", "\n")
		escreva("   /    \\", "\n")
		escreva("  +------+\n")
		escreva("  | +--+ |\n")
		escreva("  | |  | |\n")
		escreva("  +-+--+-+\n")
	}
}
```

Saída:

```text
     /\
    /  \
   /    \
  +------+
  | +--+ |
  | |  | |
  +-+--+-+
```

Comentário: para mostrar uma barra invertida, escreve-se duas dentro das aspas (`\\`). Repare que a quebra de linha foi para um item separado do `escreva` (`"     /\\", "\n"`). Há um motivo: no Portugol Studio, uma `\\` encostada num `\n` dentro da mesma cadeia (`"/\\\n"`) é mal interpretada, e o console mostra os caracteres `\n` em vez de pular de linha. Separar os dois itens com vírgula resolve. Confira o desenho com um teste de mesa, linha por linha.

### Treino olímpico

**Problema 1.**

```portugol
programa {
	funcao inicio() {
		escreva("+--------------------+\n")
		escreva("|  INTERCLASSE 2026  |\n")
		escreva("+--------------------+\n")
		escreva("|  1A   3  x  2   1B |\n")
		escreva("+--------------------+\n")
	}
}
```

Teste de mesa (só a última linha do console de cada passo é mostrada):

| Passo | Comando | Linha mostrada | Caracteres na linha | Cursor |
| --- | --- | --- | --- | --- |
| 1 | `escreva("+----...----+\n")` | `+--------------------+` | 22 | Linha 2, início |
| 2 | `escreva("\|  INTERCLASSE 2026  \|\n")` | `\|  INTERCLASSE 2026  \|` | 22 | Linha 3, início |
| 3 | `escreva("+----...----+\n")` | `+--------------------+` | 22 | Linha 4, início |
| 4 | `escreva("\|  1A   3  x  2   1B \|\n")` | `\|  1A   3  x  2   1B \|` | 22 | Linha 5, início |
| 5 | `escreva("+----...----+\n")` | `+--------------------+` | 22 | Linha 6, início |

Comentário: a coluna "Caracteres na linha" é a conferência que um juiz automático faria. Se alguma linha tiver 21 ou 23 caracteres, a resposta seria considerada errada, mesmo que "pareça" igual.

**Problema 2.** Uma solução com 3 comandos:

```portugol
programa {
	funcao inicio() {
		// borda e alças da taça
		escreva(".-[========]-.\n( |        | )\n '|   1A   |'\n")
		// fundo da taça e haste
		escreva("   |      |\n    '.__.'\n      ||\n")
		// pé e base
		escreva("     _||_\n    [____]\n  [________]\n")
	}
}
```

| Passo | Comando | Linhas acrescentadas ao console | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva(".-[========]-.\n( \|        \| )\n '\|   1A   \|'\n")` | `.-[========]-.`<br>`( \|        \| )`<br>` '\|   1A   \|'` | Linha 4, início |
| 2 | `escreva("   \|      \|\n    '.__.'\n      \|\|\n")` | `   \|      \|`<br>`    '.__.'`<br>`      \|\|` | Linha 7, início |
| 3 | `escreva("     _\|\|_\n    [____]\n  [________]\n")` | `     _\|\|_`<br>`    [____]`<br>`  [________]` | Linha 10, início |

Comentário: cada `escreva` mostra três linhas, porque cada cadeia tem três `\n`. Os comentários não contam como comandos. O desenho é simétrico: cada linha tem os mesmos espaços à esquerda e à direita do centro, e o `1A` ocupa as duas colunas do meio. Daria até para fazer com um único `escreva`, mas separar em partes deixa o código mais fácil de conferir.
