# Apêndice A – Referência rápida da sintaxe do Portugol Studio

Este apêndice é para consulta. Ele não ensina nada novo: reúne, em tabelas curtas, tudo o que você aprendeu nos capítulos 2 a 15. Quando bater a dúvida "como era mesmo o `para`?" ou "o `escolha` usa dois-pontos?", abra aqui antes de abrir o capítulo inteiro.

Todo programa deste apêndice foi executado no núcleo oficial do Portugol Studio, como os dos capítulos.

> **Dica:** os gabaritos comentados dos exercícios ficaram no fim de cada capítulo, logo depois dos problemas. Por isso este livro não tem um apêndice só de gabaritos.

---

## A.1 Estrutura de todo programa (capítulo 2)

```portugol
programa
{
	funcao inicio()
	{
		escreva("Olá, Turma 1A!\n")
	}
}
```

| Parte | Regra |
| --- | --- |
| `programa { ... }` | Envolve o programa inteiro. Toda `{` precisa de uma `}`. |
| `funcao inicio()` | É por ela que a execução começa. |
| `escreva(...)` | Mostra valores na tela. Separe vários valores com vírgula. |
| `"\n"` | Quebra de linha dentro de uma cadeia. `"\t"` é tabulação. |
| `//` e `/* ... */` | Comentário de uma linha e de várias linhas. |
| Ponto e vírgula | **Não existe** no Portugol Studio. Um `;` no fim da linha é erro (veja o Apêndice C). |

---

## A.2 Tipos, variáveis e constantes (capítulo 3)

| Tipo | Guarda | Exemplos de valor |
| --- | --- | --- |
| `inteiro` | números sem casas decimais | `15`, `-3`, `0` |
| `real` | números com casas decimais (use **ponto**) | `7.5`, `-0.25`, `10.0` |
| `cadeia` | textos, entre aspas duplas | `"Bia"`, `"1A"`, `""` |
| `caracter` | um único símbolo, entre aspas simples | `'A'`, `'7'`, `'?'` |
| `logico` | verdadeiro ou falso | `verdadeiro`, `falso` |

```portugol
programa
{
	funcao inicio()
	{
		const real MEDIA_MINIMA = 6.0
		inteiro faltas = 3
		real nota1 = 7.5, nota2 = 8.0
		cadeia nome = "Bia"
		caracter turma = 'A'
		logico aprovada

		aprovada = (nota1 + nota2) / 2 >= MEDIA_MINIMA
		escreva(nome, " (1", turma, "): ", aprovada, ", faltas = ", faltas, "\n")
	}
}
```

Saída: `Bia (1A): verdadeiro, faltas = 3`.

| Regra | Detalhe |
| --- | --- |
| Nome de variável | Começa com letra ou `_`, sem espaço e sem acento. `Idade` e `idade` são nomes **diferentes**. |
| Usar antes de dar valor | Erro de compilação ("não foi inicializada"). |
| `inteiro n = 15.5` | Só gera um **aviso**: o valor é truncado para `15`. |
| `const` | Recebe o valor na declaração e não muda mais. Não aceita expressão, só um valor direto. Por costume, o nome vai em MAIÚSCULAS. |

---

## A.3 Operadores (capítulos 4, 6 e 7)

| Grupo | Operadores | Observação |
| --- | --- | --- |
| Aritméticos | `+  -  *  /  %` | `/` entre dois `inteiro` dá resultado inteiro: `7 / 2` é `3`. `%` (resto) só aceita `inteiro`. |
| Incremento | `++  --` | `x++` é o mesmo que `x = x + 1`. |
| Atribuição composta | `+=  -=  *=  /=` | `total += nota` é o mesmo que `total = total + nota`. |
| Concatenação | `+` com cadeia | `"Turma " + 1 + "A"` dá `"Turma 1A"`. |
| Relacionais | `==  !=  <  <=  >  >=` | Comparação é `==` (dois sinais). Um só `=` é atribuição. |
| Lógicos | `e  ou  nao` | Escritos por extenso, sem acento. |

**Precedência**, da mais forte para a mais fraca: parênteses; `nao`; `*  /  %`; `+  -`; relacionais; `e`; `ou`. Na dúvida, use parênteses.

```portugol
programa
{
	funcao inicio()
	{
		escreva(7 / 2, " ", 7 % 2, " ", 7.0 / 2, "\n")
		escreva(2 + 3 * 4, " ", (2 + 3) * 4, "\n")
		escreva(nao (5 > 3 e 2 > 4), "\n")
	}
}
```

Saída:

```text
3 1 3.5
14 20
verdadeiro
```

---

## A.4 Entrada de dados (capítulo 5)

```portugol
programa
{
	funcao inicio()
	{
		cadeia nome
		inteiro idade

		escreva("Nome: ")
		leia(nome)
		escreva("Idade: ")
		leia(idade)
		escreva(nome, " tem ", idade, " anos\n")
	}
}
```

| Regra | Detalhe |
| --- | --- |
| `leia(variavel)` | Espera o usuário digitar e guarda na variável. O tipo da variável decide o que é aceito. |
| Vários valores | `leia(a, b, c)` lê três valores em sequência. |
| Mensagem antes | Use um `escreva` antes do `leia` para dizer o que digitar. Em olimpíada, **não** (veja o Apêndice D). |

---

## A.5 Decisões (capítulos 6, 7 e 8)

```portugol
programa
{
	funcao inicio()
	{
		real media = 5.0
		inteiro bimestre = 2

		se (media >= 6.0)
		{
			escreva("Aprovado\n")
		}
		senao se (media >= 4.0)
		{
			escreva("Recuperação\n")
		}
		senao
		{
			escreva("Reprovado\n")
		}

		escolha (bimestre)
		{
			caso 1:
				escreva("Março a abril\n")
				pare
			caso 2:
				escreva("Maio a junho\n")
				pare
			caso contrario:
				escreva("Segundo semestre\n")
		}
	}
}
```

Saída: `Recuperação` e `Maio a junho`.

| Estrutura | Regra |
| --- | --- |
| `se (condição) { }` | A condição fica entre parênteses e precisa dar `logico`. |
| `senao se` | Testa outra condição só se as anteriores foram falsas. |
| `escolha (x)` | Funciona com `inteiro` e `caracter`. Cada `caso` termina com `:`. |
| `pare` | Sem ele, a execução "cai" no caso seguinte. |
| `caso contrario:` | Vale quando nenhum caso bateu. Fica por último. |

---

## A.6 Repetições (capítulos 9, 10 e 11)

```portugol
programa
{
	funcao inicio()
	{
		inteiro i, n

		i = 1
		enquanto (i <= 3)
		{
			escreva(i, " ")
			i++
		}
		escreva("| ")

		n = 0
		faca
		{
			escreva(n, " ")
			n = n + 2
		}
		enquanto (n < 6)
		escreva("| ")

		para (inteiro k = 3; k >= 1; k--)
		{
			escreva(k, " ")
		}
		escreva("\n")
	}
}
```

Saída: `1 2 3 | 0 2 4 | 3 2 1`.

| Estrutura | Testa a condição | Use quando |
| --- | --- | --- |
| `enquanto (c) { }` | antes de cada volta (pode não rodar nenhuma vez) | não se sabe quantas voltas serão |
| `faca { } enquanto (c)` | depois de cada volta (roda pelo menos uma vez) | validar uma entrada, menus |
| `para (início; condição; passo) { }` | antes de cada volta | o número de voltas é conhecido |

> **Atenção:** uma variável declarada dentro do `para`, como `inteiro k`, só existe dentro dele. Usá-la depois do laço é erro de compilação.

---

## A.7 Vetores e matrizes (capítulos 12 e 13)

```portugol
programa
{
	inclua biblioteca Util --> u

	funcao inicio()
	{
		real notas[4] = {8.0, 9.5, 5.0, 8.7}
		inteiro m[2][3] = {{1, 2, 3}, {4, 5, 6}}
		real soma = 0.0

		para (inteiro i = 0; i < u.numero_elementos(notas); i++)
		{
			soma = soma + notas[i]
		}
		escreva("Soma: ", soma, "\n")

		para (inteiro l = 0; l < u.numero_linhas(m); l++)
		{
			para (inteiro c = 0; c < u.numero_colunas(m); c++)
			{
				escreva(m[l][c], " ")
			}
			escreva("\n")
		}
	}
}
```

Saída:

```text
Soma: 31.2
1 2 3 
4 5 6 
```

| Regra | Detalhe |
| --- | --- |
| Declaração | `tipo nome[tamanho]` e `tipo nome[linhas][colunas]`. |
| Índices | Começam em **0**. Num vetor de 4 posições, o último índice é 3. |
| Fora dos limites | Erro **de execução**: o programa compila e para no meio. |
| Tamanho | `u.numero_elementos(v)`, `u.numero_linhas(m)`, `u.numero_colunas(m)` (biblioteca `Util`). |

---

## A.8 Funções (capítulo 15)

```portugol
programa
{
	funcao inicio()
	{
		inteiro biscoitos = 10

		escreva(media(7.0, 8.0), "\n")
		mostrar("Turma 1A")
		comer(biscoitos)
		escreva(biscoitos, "\n")
	}

	funcao real media(real a, real b)
	{
		retorne (a + b) / 2
	}

	funcao mostrar(cadeia texto)
	{
		escreva("== ", texto, " ==\n")
	}

	funcao comer(inteiro &quantidade)
	{
		quantidade = quantidade - 1
	}
}
```

Saída:

```text
7.5
== Turma 1A ==
9
```

| Forma | Significado |
| --- | --- |
| `funcao tipo nome(parâmetros)` | Devolve um valor com `retorne`. Todo caminho da função precisa chegar a um `retorne`. |
| `funcao nome(parâmetros)` | Não devolve valor (é o mesmo que escrever `funcao vazio nome(...)`). |
| `tipo nome` no parâmetro | Passagem **por valor**: a função recebe uma cópia. |
| `tipo &nome` no parâmetro | Passagem **por referência**: mudar o parâmetro muda a variável de quem chamou. |
| Vetor como parâmetro | `funcao real soma(real v[])`: os colchetes ficam vazios. |

---

## A.9 Bibliotecas (capítulo 14)

Inclua a biblioteca logo depois de `programa {` e chame as funções pelo apelido:

```portugol
programa
{
	inclua biblioteca Matematica --> mat
	inclua biblioteca Texto --> tx
	inclua biblioteca Tipos --> tp

	funcao inicio()
	{
		escreva(mat.arredondar(6.625, 1), " ", mat.potencia(2.0, 10.0), "\n")
		escreva(tx.caixa_alta("maria clara"), " ", tx.numero_caracteres("Bia"), "\n")
		escreva(tp.cadeia_para_inteiro("42", 10) + 1, "\n")
	}
}
```

Saída:

```text
6.6 1024.0
MARIA CLARA 3
43
```

| Biblioteca | Funções usadas no livro |
| --- | --- |
| `Matematica` | `potencia(b, e)`, `raiz(r, i)`, `arredondar(x, casas)`, `valor_absoluto(x)`, `maior_numero(a, b)`, `menor_numero(a, b)`, constante `PI` |
| `Texto` | `numero_caracteres(c)`, `caixa_alta(c)`, `caixa_baixa(c)`, `obter_caracter(c, i)`, `extrair_subtexto(c, ini, fim)`, `posicao_texto(busca, c, ini)`, `substituir(c, de, para)` |
| `Util` | `sorteia(min, max)`, `aguarde(ms)`, `numero_elementos(v)`, `numero_linhas(m)`, `numero_colunas(m)` |
| `Tipos` | `cadeia_para_inteiro(c, base)`, `cadeia_para_real(c)`, `cadeia_e_inteiro(c, base)`, `inteiro_para_cadeia(n, base)`, `caracter_para_inteiro(ch)` |

A lista completa de funções está na Ajuda do Portugol Studio, seção "Bibliotecas".

---

## A.10 Palavras reservadas

Estas palavras têm significado especial e não podem ser nomes de variáveis ou funções:

`programa`, `funcao`, `inicio` (por convenção), `retorne`, `inteiro`, `real`, `cadeia`, `caracter`, `logico`, `vazio`, `const`, `verdadeiro`, `falso`, `se`, `senao`, `escolha`, `caso`, `contrario`, `pare`, `enquanto`, `faca`, `para`, `e`, `ou`, `nao`, `inclua`, `biblioteca`, `escreva`, `leia`, `limpa`.
