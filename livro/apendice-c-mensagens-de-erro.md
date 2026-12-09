# Apêndice C – Mensagens de erro mais comuns do Portugol Studio

Toda pessoa que programa vê mensagens de erro todos os dias. A diferença entre quem trava e quem segue em frente é saber **ler** a mensagem: ela diz o que o Portugol Studio não entendeu e em que linha ele percebeu o problema.

Este apêndice reúne as mensagens que mais aparecem para quem está começando. Cada uma vem com um programa curto que a provoca, o texto exato que o Portugol Studio mostra e a correção. Todas as mensagens foram copiadas da execução real no núcleo oficial do Portugol Studio.

> **Dica:** a linha que aparece na mensagem é onde o Portugol Studio **percebeu** o erro, que nem sempre é onde o erro **está**. Se a linha indicada parece certa, olhe a linha de cima.

Há dois tipos de erro:

| Tipo | Quando aparece | O que acontece |
| --- | --- | --- |
| **Erro de compilação** | antes de o programa começar | O programa nem roda. A mensagem aparece na aba de mensagens, com linha e coluna. |
| **Erro de execução** | no meio da execução | O programa começa, mostra o que já tinha mostrado e para na linha do problema. |

Há ainda os **avisos**: o programa roda, mas o Portugol Studio desconfia de algo.

---

## C.1 Erros de compilação

### "O escopo do programa não foi fechado corretamente"

```portugol erro
programa
{
	funcao inicio()
	{
		escreva("Olá")
	}
```

> O escopo do programa não foi fechado corretamente. Insira o caracter '}' para corrigir o problema

**Causa:** faltou uma `}`. Cada `{` precisa de uma `}`.
**Correção:** feche o bloco que ficou aberto. Com a indentação em ordem (capítulo 2), fica fácil ver qual é.

### "A variável ... não foi declarada neste escopo"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro idade
		idade = 15
		escreva(Idade)
	}
}
```

> A variável "Idade" não foi declarada neste escopo.

**Causa:** o nome foi digitado diferente da declaração. `idade` e `Idade` são nomes diferentes. O mesmo erro aparece quando você usa uma variável fora do bloco onde ela foi criada, como o `i` de um `para` depois do laço.
**Correção:** confira letra por letra, inclusive maiúsculas, e veja se a variável foi declarada num bloco que ainda está valendo.

### "A variável ... não foi inicializada"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro n
		escreva(n)
	}
}
```

> A variável "n" não foi inicializada. Você deve inicializar a variável antes de poder utilizá-la no programa. [...] Você também pode usar a função "leia" para ler um valor digitado pelo usuário. Exemplo: leia(n)

**Causa:** a variável foi usada antes de receber um valor.
**Correção:** dê um valor inicial (`inteiro n = 0`) ou leia o valor com `leia(n)`. Contadores e acumuladores quase sempre começam em zero (capítulo 9).

### "Tipos incompatíveis!"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro n = "dez"
	}
}
```

> Tipos incompatíveis! Não é possível atribuir uma expressão do tipo "cadeia" à uma expressão do tipo "inteiro".

A mesma mensagem, com outras palavras no fim, aparece em vários casos:

| Código | Mensagem |
| --- | --- |
| `inteiro n = "dez"` | Não é possível **atribuir** uma expressão do tipo "cadeia" à uma expressão do tipo "inteiro". |
| `escreva(x % 2)` com `real x` | Não é possível obter o **módulo** entre uma expressão do tipo "real" e uma expressão do tipo "inteiro". |
| `se (s == 3)` com `cadeia s` | Não é possível **comparar a igualdade** entre uma expressão do tipo "cadeia" e uma expressão do tipo "inteiro". |
| `se (ok e 3)` com `logico ok` | Não é possível executar a **operação lógica E** entre uma expressão do tipo "lógico" e uma expressão do tipo "inteiro". |

**Causa:** os dois lados da operação não combinam.
**Correção:** use o tipo certo na declaração, converta com a biblioteca `Tipos` (capítulo 14) ou, no caso do `%`, trabalhe com `inteiro`.

### "A expressão não foi finalizada corretamente. Insira o caracter ')'"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro n = 5
		se (n = 5)
		{
			escreva("cinco")
		}
	}
}
```

> A expressão não foi finalizada corretamente. Insira o caracter ')' para corrigir o problema.

**Causa:** aqui o parêntese **não** está faltando. O erro é o `=` sozinho: dentro do `se`, comparação é `==` (capítulo 6). O Portugol Studio leu `n`, não esperava um `=` ali e sugeriu fechar o parêntese. A mesma mensagem aparece quando o `)` realmente falta, como em `se (n > 2`.
**Correção:** troque `=` por `==` ou feche o parêntese.

> **Atenção:** este é o melhor exemplo de que a mensagem diz **onde** o Portugol Studio se perdeu, e não necessariamente **o que** você errou. Leia a linha inteira com calma.

### "A expressão ';' não era esperada neste local"

```portugol erro
programa
{
	funcao inicio()
	{
		escreva("oi");
	}
}
```

> A expressão ';' não era esperada neste local, remova a expressão para corrigir o problema

**Causa:** o Portugol Studio não usa ponto e vírgula. É um erro comum de quem já viu JavaScript, C ou Java, ou de quem está voltando do capítulo 16.
**Correção:** apague o `;`.

### Aspas sem fechar

```portugol erro
programa
{
	funcao inicio()
	{
		escreva("Olá)
	}
}
```

> A expressão ''"Olá)\n\t}\n}'' não era esperada neste local, remova a expressão para corrigir o problema
>
> A expressão não foi iniciada corretamente. Insira o caracter '(' para corrigir o problema.

**Causa:** a cadeia abriu aspas e não fechou. O Portugol Studio engoliu todo o resto do programa como se fosse texto: repare que a "expressão" da primeira mensagem vai do `"Olá)` até a última `}`, com as quebras de linha (`\n`) e tabulações (`\t`) no meio. A segunda mensagem é consequência da primeira.
**Correção:** feche as aspas: `escreva("Olá")`. Quando a mensagem mostra um pedaço enorme do seu código entre aspas, desconfie de aspas abertas.

### "O token 'senao' não faz sentido neste local"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro n = 3
		senao
		{
			escreva("x")
		}
	}
}
```

> O token 'senao' não faz sentido neste local. O comando 'senao' deve ser utilizado com o comando 'se' [...]

**Causa:** um `senao` sem `se` logo antes. Costuma acontecer quando sobra uma `}` a mais, ou quando há um comando entre a `}` do `se` e o `senao`.
**Correção:** o `senao` vem **imediatamente** depois da `}` do bloco do `se`.

### "O caracter ':' é necessário após o caso"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro x = 2
		escolha (x)
		{
			caso 1:
				escreva("um")
				pare
			caso contrario
				escreva("outro")
		}
	}
}
```

> O caracter ':' é necessário após o caso.

**Causa:** faltaram os dois-pontos depois de `caso contrario` (ou depois do valor de um `caso`).
**Correção:** `caso contrario:`.

### "... é uma constante, e portanto, não pode ter seu valor alterado"

```portugol erro
programa
{
	funcao inicio()
	{
		const inteiro MAX = 10
		MAX = 20
	}
}
```

> "MAX" é uma constante, e portanto, não pode ter seu valor alterado após a inicialização

**Causa e correção:** se o valor precisa mudar, ele não é constante. Declare como variável.

### "O símbolo ... já foi declarado"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro n = 3
		inteiro n = 4
	}
}
```

> O símbolo "n" já foi declarado como uma variável na linha: 5, coluna: 10.

**Causa:** duas variáveis com o mesmo nome no mesmo bloco.
**Correção:** para mudar o valor, use só `n = 4`, sem repetir o tipo.

### "A função ... não foi declarada no programa"

```portugol erro
programa
{
	funcao inicio()
	{
		escreva(triplo(2))
	}
}
```

> A função "triplo" não foi declarada no programa

**Causa:** a função não existe ou o nome está diferente (maiúsculas contam).
**Correção:** declare a função (capítulo 15) ou corrija o nome.

### "A função ... espera 2 parâmetros, mas foi passado apenas 1"

```portugol erro
programa
{
	funcao inicio()
	{
		escreva(soma(1))
	}

	funcao inteiro soma(inteiro a, inteiro b)
	{
		retorne a + b
	}
}
```

> A função "soma" espera 2 parâmetros, mas foi passado apenas 1 parâmetro.

**Correção:** passe um valor para cada parâmetro, na mesma ordem da declaração.

### "A função ... possui situações que não retornam nenhum valor"

```portugol erro
programa
{
	funcao inicio()
	{
		escreva(dobro(3))
	}

	funcao inteiro dobro(inteiro x)
	{
		escreva(x * 2)
	}
}
```

> A função "dobro" possui situações que não retornam nenhum valor. Verifique se todos os desvios condicionais, laços de repetição e casos do comando "escolha" possuem o comando "retorne". [...]

**Causa:** a função promete devolver um `inteiro`, mas não tem `retorne` (ou só tem dentro de um `se`). Mostrar com `escreva` não é o mesmo que devolver.
**Correção:** `retorne x * 2`, e confira se todo caminho da função chega a um `retorne`.

### "A biblioteca ... não foi incluída no programa"

```portugol erro
programa
{
	funcao inicio()
	{
		escreva(Texto.numero_caracteres("abc"))
	}
}
```

> A biblioteca 'Texto' não foi incluída no programa

**Correção:** acrescente `inclua biblioteca Texto --> tx` logo depois de `programa {` e chame `tx.numero_caracteres(...)`.

---

## C.2 Erros de execução

Estes programas **compilam**: o erro só aparece quando a linha problemática é executada.

### "Você tentou acessar um índice de vetor ou matriz inválido"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro v[3] = {1, 2, 3}
		escreva(v[3])
	}
}
```

> Você tentou acessar um índice de vetor ou matriz inválido. No caso dos vetores, o índice deve ser menor que o número de elementos que o vetor possui. Por exemplo, se foi declarado um vetor com 5 elementos (inteiro vetor[5]), o maior índice possível é 4. [...]

**Causa:** índice negativo ou maior que o último. Num vetor de 3 posições, os índices válidos são 0, 1 e 2. Quase sempre o culpado é um `<=` no lugar de `<` no `para` (capítulo 12).
**Correção:** `para (inteiro i = 0; i < 3; i++)`. Faça um teste de mesa com a última volta do laço.

### "Foi efetuada uma divisão por zero"

```portugol erro
programa
{
	funcao inicio()
	{
		inteiro a = 10, b = 0
		escreva(a / b)
	}
}
```

> Foi efetuada uma divisão por zero.

**Causa:** o divisor valeu zero. Acontece muito ao calcular a média de uma lista vazia, quando o usuário digita o valor de parada logo de cara (capítulo 9).
**Correção:** teste antes de dividir: `se (quantidade > 0) { ... }`.

---

## C.3 Avisos

### "O valor da expressão á direita da atribuição será truncado"

```portugol
programa
{
	funcao inicio()
	{
		real media = 7.5
		inteiro n = media
		escreva(n)
	}
}
```

> O valor da expressão á direita da atribuição será truncado

O programa roda e mostra `7`: a parte decimal foi jogada fora, sem arredondar (capítulo 3). Se você quer arredondar, use `mat.arredondar` (capítulo 14). Se quer guardar a casa decimal, a variável precisa ser `real`.

> **Dica:** não ignore avisos. Eles não impedem o programa de rodar, mas quase sempre apontam um resultado diferente do que você esperava.

---

## C.4 Roteiro para qualquer erro

1. **Leia a mensagem inteira**, devagar. Ela costuma dizer o nome da variável ou da função envolvida.
2. **Vá até a linha indicada** e olhe também a linha de cima.
3. **Confira os pares**: parênteses, chaves e aspas.
4. **Confira os nomes**, letra por letra, maiúsculas incluídas.
5. Se o erro é de execução, **faça um teste de mesa** até a linha que parou. O valor que causou o problema vai aparecer na tabela.
6. Se nada disso resolver, **comente** pedaços do código (`//`) até o erro sumir. O último pedaço comentado é onde ele está.
