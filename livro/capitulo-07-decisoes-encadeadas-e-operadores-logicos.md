# Capítulo 7 – Decisões encadeadas, aninhadas e operadores lógicos

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Escrever** decisões com mais de dois caminhos usando `senao se`.
2. **Colocar** um `se` dentro de outro (aninhamento) e reconhecer quando isso deixa o código confuso.
3. **Combinar** condições com os operadores lógicos `e`, `ou` e `nao`.
4. **Montar** a tabela-verdade de uma condição composta e usá-la para testar um programa.
5. **Simplificar** decisões trocando aninhamentos por condições compostas, sem mudar o resultado.

---

## Situação-problema: aprovado, recuperação ou reprovado

O boletim do capítulo 6 só conhece dois resultados: aprovado ou reprovado. Na reunião do conselho de classe, a professora Helena trouxe as regras completas da escola:

> — Quem tem **frequência menor que 75%** está reprovado por falta, não importa a nota. Para quem tem frequência suficiente, vale a média: **7 ou mais**, aprovado; **de 5 até menos de 7**, recuperação; **menos de 5**, reprovado.

O Caio tentou resolver com o que já sabia:

```portugol
programa
{
	funcao inicio()
	{
		real media = 6.0
		real frequencia = 90.0

		se (media >= 7)
		{
			escreva("Aprovado\n")
		}
		senao
		{
			escreva("Reprovado\n")
		}
		se (media >= 5)
		{
			escreva("Recuperação\n")
		}
		se (frequencia < 75)
		{
			escreva("Reprovado por falta\n")
		}
	}
}
```

Com média 6.0 e frequência 90%, o programa mostra `Reprovado` e `Recuperação`, as duas coisas. Com média 8.0, mostraria `Aprovado` e `Recuperação`. E um aluno com média 9.0 e frequência 50% seria, ao mesmo tempo, `Aprovado`, `Recuperação` e `Reprovado por falta`.

> — Cada `se` faz a sua pergunta sozinho — explicou a Bia. — A gente precisa que eles conversem: se a primeira pergunta já decidiu, as outras nem deveriam ser feitas.

Este capítulo traz três ferramentas para isso: o `senao se`, o `se` dentro de `se` e os operadores lógicos.

---

## 7.1 senao se: várias faixas de resultado

Quando há **mais de dois caminhos** e só um deles pode acontecer, encadeamos as perguntas com `senao se`:

```text
se (condição 1)
{
	caminho 1
}
senao se (condição 2)
{
	caminho 2
}
senao
{
	caminho de quando nenhuma condição foi verdadeira
}
```

O programa testa as condições **de cima para baixo**. Na **primeira** que for verdadeira, executa aquele bloco e **pula todo o resto** da cadeia. O `senao` final é opcional: ele pega quem não se encaixou em nenhuma condição.

```mermaid
flowchart TD
    A{media >= 7?} -- verdadeiro --> B[Aprovado]
    A -- falso --> C{media >= 5?}
    C -- verdadeiro --> D[Recuperação]
    C -- falso --> E[Reprovado]
    B --> F[Fim]
    D --> F
    E --> F
```

**Exemplo 7.1 – Três faixas de média**

```portugol
programa
{
	funcao inicio()
	{
		real media

		escreva("Média: ")
		leia(media)

		se (media >= 7)
		{
			escreva("Aprovado\n")
		}
		senao se (media >= 5)
		{
			escreva("Recuperação\n")
		}
		senao
		{
			escreva("Reprovado\n")
		}
	}
}
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `se (media >= 7)` | Primeira pergunta. Se for verdadeira, mostra `Aprovado` e **acabou**: as outras perguntas nem são feitas. |
| `senao se (media >= 5)` | Só é testada se a primeira deu falso. Ou seja, quando o programa chega aqui, **já sabe** que a média é menor que 7. Por isso não precisa escrever "média maior ou igual a 5 **e** menor que 7". |
| `senao` | Quem chegou aqui respondeu "não" às duas perguntas: média menor que 5. |

> **Dica:** a **ordem** das condições importa. Se você trocar e perguntar primeiro `media >= 5`, um aluno com média 9 responde "sim" a essa pergunta e recebe `Recuperação`, porque a cadeia para na primeira verdadeira. Em faixas de valores, comece pela faixa mais alta (com `>=`) ou pela mais baixa (com `<`), e siga em ordem.

---

## 7.2 se dentro de se (aninhamento)

Às vezes a segunda pergunta só faz sentido **depois** da primeira. A frequência é assim: só vale olhar a média de quem tem frequência suficiente. Podemos colocar uma decisão inteira **dentro** do bloco de outra. Isso se chama **aninhamento**.

**Exemplo 7.2 – Situação final, versão aninhada**

```portugol
programa
{
	funcao inicio()
	{
		const real FREQUENCIA_MINIMA = 75.0
		real media, frequencia

		escreva("Média: ")
		leia(media)
		escreva("Frequência (%): ")
		leia(frequencia)

		se (frequencia < FREQUENCIA_MINIMA)
		{
			escreva("Reprovado por falta\n")
		}
		senao
		{
			se (media >= 7)
			{
				escreva("Aprovado\n")
			}
			senao se (media >= 5)
			{
				escreva("Recuperação\n")
			}
			senao
			{
				escreva("Reprovado por nota\n")
			}
		}
	}
}
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `se (frequencia < FREQUENCIA_MINIMA)` | A pergunta de fora: frequência é a regra mais forte, então vem primeiro. |
| `escreva("Reprovado por falta\n")` | Quem faltou demais para aqui. A média nem é olhada. |
| `senao {` | Abre o bloco de quem tem frequência suficiente. |
| A cadeia `se` / `senao se` / `senao` de dentro | É o Exemplo 7.1 inteiro, colocado dentro do `senao`. Repare no **recuo duplo**: ele mostra que essas decisões só acontecem dentro do `senao`. |
| `}` final | Fecha o `senao` de fora. Cada `{` tem o seu `}`. |

O aninhamento funciona, mas cobra um preço: cada nível empurra o código para a direita e aumenta a quantidade de chaves para conferir. Com três ou quatro níveis, o programa vira uma escada difícil de ler. Nas próximas seções, você vai ver como os operadores lógicos ajudam a "achatar" essa escada.

> **Atenção:** no aninhamento, cada `senao` pertence ao `se` do **mesmo bloco** (o mais próximo, dentro das mesmas chaves). Com chaves e indentação corretas, isso fica visível. Sem chaves, é uma armadilha.

---

## 7.3 Operadores lógicos: e, ou, nao

Os operadores lógicos **combinam** condições, formando uma **condição composta**. O resultado continua sendo `verdadeiro` ou `falso`.

| Operador | Significado | A condição composta é verdadeira quando... | Exemplo |
| --- | --- | --- | --- |
| `e` | as duas coisas | **as duas** condições são verdadeiras | `media >= 5 e media < 7` |
| `ou` | pelo menos uma | **pelo menos uma** das condições é verdadeira | `turno == 'M' ou turno == 'T'` |
| `nao` | o contrário | a condição é **falsa** | `nao (media >= 7)` |

**Exemplo 7.3 – Situação final, versão com operadores lógicos**

```portugol
programa
{
	funcao inicio()
	{
		const real FREQUENCIA_MINIMA = 75.0
		real media, frequencia

		escreva("Média: ")
		leia(media)
		escreva("Frequência (%): ")
		leia(frequencia)

		se (frequencia < FREQUENCIA_MINIMA)
		{
			escreva("Reprovado por falta\n")
		}
		senao se (media >= 7)
		{
			escreva("Aprovado\n")
		}
		senao se (media >= 5 e media < 7)
		{
			escreva("Recuperação\n")
		}
		senao
		{
			escreva("Reprovado por nota\n")
		}
	}
}
```

Agora não há mais escada: é uma única cadeia de quatro caminhos. O `senao se (media >= 5 e media < 7)` lê-se em voz alta como "a média está entre 5 (inclusive) e 7 (exclusive)?".

> **Curiosidade:** nesta cadeia, o `e media < 7` é **redundante**: quem chega a esse `senao se` já tem média menor que 7. Deixamos a condição completa aqui porque ela deixa a faixa explícita para quem lê. No exercício 10, você vai decidir quando vale a pena simplificar.

Os três exemplos (7.1 a 7.3) mostram que o mesmo problema tem várias soluções corretas. A melhor é a que **outra pessoa** consegue ler e conferir mais depressa.

### Regras de escrita

- Os operadores se escrevem **em minúsculas** e por extenso: `e`, `ou`, `nao` (sem til). `&&`, `||`, `!` e `E` maiúsculo não existem no Portugol Studio.
- **Cada lado** do `e` e do `ou` tem que ser uma condição completa. `media >= 5 e < 7` não funciona; o certo é `media >= 5 e media < 7`.
- A comparação dupla da matemática, `5 <= media < 7`, **também não funciona**: o computador calcula `5 <= media` (que dá `verdadeiro` ou `falso`) e depois tenta comparar esse valor lógico com 7. O Portugol Studio recusa com "Tipos incompatíveis".
- O `nao` tem **prioridade alta**: em `nao media >= 7`, ele tentaria negar `media` (um número) antes da comparação, e dá erro. Use sempre parênteses: `nao (media >= 7)`.

### Prioridade entre os operadores

Quando uma expressão mistura vários operadores, a ordem é:

| Prioridade | Operadores |
| --- | --- |
| 1ª (primeiro) | parênteses `( )` |
| 2ª | `nao` |
| 3ª | aritméticos: `*`, `/`, `%`, depois `+`, `-` |
| 4ª | relacionais: `>`, `<`, `>=`, `<=`, `==`, `!=` |
| 5ª | `e` |
| 6ª (por último) | `ou` |

Exemplo: `verdadeiro ou falso e falso` vale `verdadeiro`, porque o `e` é calculado antes: `verdadeiro ou (falso e falso)` = `verdadeiro ou falso` = `verdadeiro`.

> **Dica:** ninguém precisa decorar a tabela inteira. Quando misturar `e` com `ou`, **coloque parênteses** para deixar claro o que você quer. Parênteses a mais nunca deixam o programa errado; a falta deles, às vezes, sim.

---

## 7.4 Tabela-verdade sem medo

A **tabela-verdade** lista todas as combinações possíveis de `verdadeiro` (V) e `falso` (F) das condições e mostra o resultado da expressão em cada uma. Com duas condições, A e B, há quatro combinações:

| A | B | A e B | A ou B | nao A |
| --- | --- | --- | --- | --- |
| V | V | V | V | F |
| V | F | F | V | F |
| F | V | F | V | V |
| F | F | F | F | V |

Um jeito de lembrar:

- **`e` é exigente:** só dá V se **todas** forem V. Basta um F para estragar.
- **`ou` é tolerante:** só dá F se **todas** forem F. Basta um V para salvar.
- **`nao` é do contra:** inverte o valor.

**Exemplo 7.4 – Meia-entrada no cinema**

O cinema dá meia-entrada para quem tem **menos de 18 anos** **ou** para quem é **estudante**. Mas na terça, dia de promoção, ninguém paga meia (todo mundo já paga o preço promocional).

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade
		caracter estudante, terca

		escreva("Idade: ")
		leia(idade)
		escreva("É estudante? (S/N) ")
		leia(estudante)
		escreva("Hoje é terça? (S/N) ")
		leia(terca)

		se ((idade < 18 ou estudante == 'S') e terca == 'N')
		{
			escreva("Paga meia-entrada\n")
		}
		senao
		{
			escreva("Paga o preço do dia\n")
		}
	}
}
```

Os parênteses internos são essenciais. Sem eles, o `e` seria calculado primeiro, e a condição viraria `idade < 18 ou (estudante == 'S' e terca == 'N')`: um menor de idade ganharia meia até na terça.

### Curto-circuito

O Portugol Studio avalia `e` e `ou` da esquerda para a direita e **para assim que sabe a resposta**:

- Em `A e B`, se A é falso, o resultado já é falso, e B **nem é calculado**.
- Em `A ou B`, se A é verdadeiro, o resultado já é verdadeiro, e B **nem é calculado**.

Isso permite proteger uma conta perigosa:

```portugol
programa
{
	funcao inicio()
	{
		inteiro alunos = 0
		inteiro pizzas = 3

		se (alunos != 0 e pizzas * 8 / alunos >= 2)
		{
			escreva("Cada aluno come pelo menos 2 fatias\n")
		}
		senao
		{
			escreva("Não dá para calcular ou não há fatias suficientes\n")
		}
	}
}
```

Com `alunos = 0`, a primeira condição é falsa, e a divisão por zero nunca acontece. Se você inverter a ordem (`pizzas * 8 / alunos >= 2 e alunos != 0`), o programa para com erro de divisão por zero.

---

## 7.5 Simplificando condições com operadores lógicos

Compare as duas formas de dizer "a média está entre 5 e 7":

```portugol
programa
{
	funcao inicio()
	{
		real media = 6.0

		// versão aninhada
		se (media >= 5)
		{
			se (media < 7)
			{
				escreva("Recuperação (aninhado)\n")
			}
		}

		// versão com e
		se (media >= 5 e media < 7)
		{
			escreva("Recuperação (com e)\n")
		}
	}
}
```

As duas fazem a mesma coisa. **Um `se` dentro de outro `se`, sem `senao`, equivale a um único `se` com `e`.** A segunda versão é mais curta e mais fácil de ler.

Outras simplificações úteis:

| Em vez de... | Prefira... | Por quê |
| --- | --- | --- |
| `nao (media >= 7)` | `media < 7` | O contrário de `>=` é `<`. |
| `nao (turno == 'N')` | `turno != 'N'` | O contrário de `==` é `!=`. |
| `aprovado == verdadeiro` | `aprovado` | Uma variável `logico` já é uma condição. |
| `aprovado == falso` | `nao aprovado` | Lê-se como em português. |
| dois `se` seguidos com o mesmo bloco | um `se` com `ou` | Evita repetir código. |

E uma regra que vale guardar, conhecida como **lei de De Morgan**:

- `nao (A e B)` é o mesmo que `nao A ou nao B`.
- `nao (A ou B)` é o mesmo que `nao A e nao B`.

Exemplo: "não é verdade que (a média é pelo menos 7 **e** a frequência é pelo menos 75)" é o mesmo que "a média é menor que 7 **ou** a frequência é menor que 75". Ou seja: para não ser aprovado, basta falhar em **uma** das exigências.

> **Curiosidade:** Augustus De Morgan foi um matemático inglês do século XIX. As leis que levam o nome dele são usadas até hoje no projeto de circuitos eletrônicos: o processador do seu celular é feito de bilhões de pequenas portas `e`, `ou` e `nao`.

---

## Testes de mesa

### Teste 1 – Tabela-verdade da condição de aprovação

Considere a condição `media >= 7 e frequencia >= 75`. Chamando de A a primeira parte e de B a segunda, eis a tabela-verdade com um aluno de exemplo em cada linha:

| Passo | Aluno | media | frequencia | A: media >= 7 | B: frequencia >= 75 | A e B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Bia | 8.5 | 95 | V | V | **V** |
| 2 | Davi | 9.0 | 60 | V | F | F |
| 3 | Eva | 6.0 | 80 | F | V | F |
| 4 | Caio | 4.0 | 70 | F | F | F |

Só a Bia passa na condição. Repare que a tabela-verdade virou um **plano de testes**: um aluno para cada combinação de V e F. Se o programa acerta as quatro linhas, a condição está bem escrita.

### Teste 2 – Quatro alunos passando pelo Exemplo 7.3

| Passo | Aluno | Entrada (média, freq.) | frequencia < 75? | media >= 7? | media >= 5 e media < 7? | Caminho | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Bia | 8.5, 95 | F | V | (não testa) | 2º bloco | `Aprovado` |
| 2 | Davi | 9.0, 60 | V | (não testa) | (não testa) | 1º bloco | `Reprovado por falta` |
| 3 | Eva | 6.0, 80 | F | F | V | 3º bloco | `Recuperação` |
| 4 | Caio | 4.0, 80 | F | F | F | `senao` | `Reprovado por nota` |

A coluna "(não testa)" é a parte mais importante: ela mostra que o `senao se` **para na primeira condição verdadeira**. O Davi tem média 9.0, mas a pergunta sobre a média nunca chega a ser feita para ele.

### Teste 3 – A ordem errada

O Caio montou a cadeia com as faixas fora de ordem:

```portugol
programa
{
	funcao inicio()
	{
		real media = 9.0

		se (media >= 5)
		{
			escreva("Recuperação\n")
		}
		senao se (media >= 7)
		{
			escreva("Aprovado\n")
		}
		senao
		{
			escreva("Reprovado\n")
		}
	}
}
```

| Passo | media | media >= 5? | media >= 7? | Saída |
| --- | --- | --- | --- | --- |
| 1 | 9.0 | V | (não testa) | `Recuperação` |

Com a ordem errada, a condição `media >= 7` **nunca** é testada com valor verdadeiro: todo mundo com média 7 ou mais já parou na primeira. O bloco `Aprovado` virou **código morto**. A correção é perguntar primeiro `media >= 7`.

---

## Erros comuns

**1. Faixas em ordem errada no senao se.**
Como no Teste 3, um caso mais geral vem antes do mais específico e "rouba" os valores dele.
**Como corrigir:** em faixas, siga uma ordem (da maior para a menor, ou o contrário) e faça um teste de mesa com um valor de cada faixa.

**2. Usar vários se soltos quando só um caminho deveria acontecer.**
É o erro da situação-problema: cada `se` decide sozinho, e o aluno aparece como `Aprovado` e `Recuperação` ao mesmo tempo.
**Como corrigir:** use `senao se` para que a cadeia pare na primeira condição verdadeira.

**3. Escrever a comparação dupla da matemática.**
`se (5 <= media < 7)`. O Portugol Studio mostra "Tipos incompatíveis".
**Como corrigir:** `se (media >= 5 e media < 7)`.

**4. Deixar um lado do e ou do ou incompleto.**
`se (turno == 'M' ou 'T')`. O lado direito, `'T'`, não é uma condição.
**Como corrigir:** `se (turno == 'M' ou turno == 'T')`.

**5. Confundir e com ou.**
"Meia-entrada para menores de 18 e estudantes": em português, esse "e" quer dizer "os dois grupos", ou seja, quem é menor **ou** é estudante. Escrever `idade < 18 e estudante == 'S'` daria meia só para quem é as duas coisas.
**Como corrigir:** pergunte-se: "uma pessoa precisa cumprir **as duas** condições, ou basta **uma**?". As duas: `e`. Basta uma: `ou`.

**6. Esquecer os parênteses ao misturar e com ou.**
`idade < 18 ou estudante == 'S' e terca == 'N'` é calculado como `idade < 18 ou (estudante == 'S' e terca == 'N')`.
**Como corrigir:** coloque os parênteses que expressam a sua intenção.

**7. Usar nao sem parênteses.**
`nao media >= 7` dá erro, porque o `nao` tenta negar o número `media`.
**Como corrigir:** `nao (media >= 7)`, ou melhor ainda, `media < 7`.

**8. Escrever os operadores de outras linguagens.**
`&&`, `||`, `!`, `and`, `or`, `E`, `OU`.
**Como corrigir:** no Portugol Studio são `e`, `ou`, `nao`, sempre em minúsculas.

**9. Condição impossível ou sempre verdadeira.**
`media < 5 e media > 7` nunca é verdadeira (nenhum número é as duas coisas). `media >= 5 ou media < 7` é sempre verdadeira (todo número cumpre pelo menos uma).
**Como corrigir:** faça a tabela-verdade com um valor de cada região. Se uma coluna for só F, ou só V, desconfie.

**10. Escada de aninhamentos sem necessidade.**
Três ou quatro `se` um dentro do outro, cada um sem `senao`.
**Como corrigir:** junte as condições com `e` (seção 7.5).

---

## Para pensar

A Bia escreveu duas versões da regra "o aluno pode participar da olimpíada se tem média pelo menos 8 **e** não tem nenhuma falta, **ou** se foi indicado pela professora".

```text
Versão 1: (media >= 8 e faltas == 0) ou indicado == 'S'
Versão 2: media >= 8 e (faltas == 0 ou indicado == 'S')
```

Encontre um aluno (valores de `media`, `faltas` e `indicado`) para o qual as duas versões dão resultados **diferentes**. Qual das duas versões corresponde à regra? (Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Com `a = 3`, `b = 8` e `c = 3`, diga se cada expressão vale `verdadeiro` ou `falso`:

a) `a == c e b > a` b) `a > b ou c > b` c) `nao (a == c)` d) `a < b e b < c` e) `a == c ou b == 0` f) `nao (a > b) e b != c` g) `verdadeiro ou falso e falso` h) `(verdadeiro ou falso) e falso`

**2.** Escreva a condição em Portugol:

a) a nota está entre 0 e 10, inclusive os extremos b) o turno é manhã (`'M'`) ou tarde (`'T'`) c) a idade **não** está entre 13 e 17 d) o número é par e positivo e) o ano termina em 0 ou em 5

**3.** Complete a tabela-verdade de `A ou nao B`:

| A | B | nao B | A ou nao B |
| --- | --- | --- | --- |
| V | V | | |
| V | F | | |
| F | V | | |
| F | F | | |

**4.** O programa abaixo classifica a temperatura. Diga o que ele mostra para: a) `35` b) `25` c) `15` d) `30`

```portugol
programa
{
	funcao inicio()
	{
		inteiro t
		leia(t)
		se (t > 30)
		{
			escreva("Quente\n")
		}
		senao se (t >= 20)
		{
			escreva("Agradável\n")
		}
		senao
		{
			escreva("Frio\n")
		}
	}
}
```

### Aplicação

**5.** Faça um programa que leia a idade de uma pessoa e mostre a categoria da natação: `Infantil` (até 10 anos), `Juvenil` (11 a 15), `Júnior` (16 a 17) e `Adulto` (18 ou mais).

**6.** Faça um programa que leia um número inteiro e diga se ele é `positivo`, `negativo` ou `zero`.

**7.** A cantina tem uma promoção: quem compra **3 ou mais** coxinhas **e** um suco ganha um bombom. Faça um programa que leia a quantidade de coxinhas e se comprou suco (`S`/`N`) e diga se o cliente ganha o bombom.

**8.** Faça um programa que leia uma nota e mostre o **conceito**: `A` (9 a 10), `B` (7 a menos de 9), `C` (5 a menos de 7), `D` (0 a menos de 5). Se a nota for menor que 0 ou maior que 10, mostre `Nota inválida`.

**9.** Faça um programa que leia uma letra minúscula e diga se ela é `vogal` ou `consoante`.

### Desafio

**10.** Reescreva o Exemplo 7.2 (versão aninhada) de forma que **nenhum** `se` fique dentro de outro e **nenhuma** condição use `e`. Dica: aproveite o fato de que o `senao se` só é testado quando as condições anteriores deram falso.

**11.** O Caio escreveu a regra "quem tem menos de 12 anos **ou** mais de 60 não paga ônibus" assim: `se (idade < 12 e idade > 60)`. Faça o teste de mesa com as idades 8, 30 e 70. O que acontece? Corrija.

**12.** Faça um programa que leia três números inteiros **diferentes** e os mostre em **ordem crescente**. Use `senao se` e condições com `e`. (São seis ordens possíveis.)

**13.** Usando a lei de De Morgan, reescreva cada condição **sem o `nao`**:

a) `nao (idade >= 18 e possuiCarteira == 'S')` b) `nao (turno == 'M' ou turno == 'T')` c) `nao (nota < 0 ou nota > 10)`

---

## Problemas estilo olimpíada

### Problema 1 – Ano bissexto

O calendário da escola para o ano que vem precisa saber se fevereiro terá 28 ou 29 dias. Pelas regras do calendário gregoriano, um ano é **bissexto** se for divisível por 4, **exceto** os anos divisíveis por 100, que só são bissextos se também forem divisíveis por 400.

- **Tarefa:** dizer se um ano é bissexto.
- **Entrada:** uma linha com o inteiro A, o ano.
- **Saída:** uma linha com `S` se o ano for bissexto, ou `N` caso contrário.
- **Restrições:** 1583 ≤ A ≤ 9999.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `2024` | `S` |
| 2 | `1900` | `N` |
| 3 | `2000` | `S` |
| 4 | `2027` | `N` |

### Problema 2 – Triângulo

Na aula de Matemática, a professora entregou à turma vários palitos de tamanhos diferentes. Três palitos só formam um triângulo se **cada** lado for **menor** que a soma dos outros dois. Se formarem, o triângulo é **equilátero** (três lados iguais), **isósceles** (exatamente dois lados iguais) ou **escaleno** (três lados diferentes).

- **Tarefa:** dizer se os três palitos formam um triângulo e, se formarem, de que tipo.
- **Entrada:** três linhas, cada uma com um inteiro: A, B e C, os comprimentos dos palitos.
- **Saída:** uma linha com uma das palavras `invalido`, `equilatero`, `isosceles` ou `escaleno`.
- **Restrições:** 1 ≤ A, B, C ≤ 1000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`4`<br>`5` | `escaleno` |
| 2 | `5`<br>`5`<br>`8` | `isosceles` |
| 3 | `7`<br>`7`<br>`7` | `equilatero` |
| 4 | `1`<br>`2`<br>`3` | `invalido` |

> **Dica:** o exemplo 4 está na fronteira: 3 não é **menor** que 1 + 2, é igual. Palitos assim ficam "deitados" um sobre o outro.

### Problema 3 – Desempate do campeonato

No campeonato de futsal do intercolegial, dois times terminaram empatados no topo da tabela. O regulamento diz: vence quem tem **mais pontos**; se empatar em pontos, vence quem tem **maior saldo de gols**; se empatar também no saldo, vence quem marcou **mais gols**. Se empatar nos três critérios, haverá jogo extra.

- **Tarefa:** dizer quem é o campeão.
- **Entrada:** seis linhas. As três primeiras contêm os inteiros P1, S1 e G1 (pontos, saldo e gols marcados do time A). As três seguintes contêm P2, S2 e G2, do time B.
- **Saída:** uma linha com `A` ou `B`, o campeão, ou `jogo extra`, se houver empate nos três critérios.
- **Restrições:** 0 ≤ P1, P2 ≤ 100; −100 ≤ S1, S2 ≤ 100; 0 ≤ G1, G2 ≤ 200.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `20`<br>`5`<br>`18`<br>`17`<br>`9`<br>`25` | `A` |
| 2 | `20`<br>`5`<br>`18`<br>`20`<br>`8`<br>`15` | `B` |
| 3 | `20`<br>`5`<br>`18`<br>`20`<br>`5`<br>`21` | `B` |
| 4 | `20`<br>`5`<br>`18`<br>`20`<br>`5`<br>`18` | `jogo extra` |

---

## Resumo do capítulo

- `se ... senao se ... senao` escolhe **um** entre vários caminhos. As condições são testadas de cima para baixo, e a cadeia **para na primeira verdadeira**.
- Em faixas de valores, a **ordem** das condições é decisiva. Teste um valor de cada faixa.
- Um `se` pode ficar **dentro** de outro (aninhamento). Use quando a segunda pergunta só faz sentido depois da primeira, mas evite escadas profundas.
- Os operadores lógicos são `e` (as duas), `ou` (pelo menos uma) e `nao` (o contrário). Em Portugol, sempre em minúsculas e sem til.
- Cada lado do `e`/`ou` precisa ser uma condição completa. `5 <= x < 7` não funciona: use `x >= 5 e x < 7`.
- Prioridade: `nao`, aritméticos, relacionais, `e`, `ou`. Na dúvida, use **parênteses**.
- A **tabela-verdade** lista todas as combinações de V e F e serve como plano de testes.
- O `e` e o `ou` fazem **curto-circuito**: o lado direito só é calculado se for necessário.
- De Morgan: `nao (A e B)` = `nao A ou nao B`; `nao (A ou B)` = `nao A e nao B`.

---

## Gabarito comentado

**Para pensar.** Um exemplo: `media = 5.0`, `faltas = 3`, `indicado = 'S'`.

| Passo | Expressão | Cálculo | Resultado |
| --- | --- | --- | --- |
| 1 | Versão 1 | `(F e F) ou V` = `F ou V` | V |
| 2 | Versão 2 | `F e (F ou V)` = `F e V` | F |

A Versão 1 corresponde à regra: quem foi indicado pela professora participa, qualquer que seja a média. Na Versão 2, a indicação só vale para quem já tem média 8, o que não é o que a regra diz. Os parênteses mudaram o significado.

**1.** a) V b) F c) F d) F (8 < 3 é falso) e) V f) V (`nao F` = V; `8 != 3` = V) g) V (`e` primeiro) h) F

**2.** a) `nota >= 0 e nota <= 10` b) `turno == 'M' ou turno == 'T'` c) `idade < 13 ou idade > 17` (ou `nao (idade >= 13 e idade <= 17)`) d) `numero % 2 == 0 e numero > 0` e) `ano % 10 == 0 ou ano % 10 == 5` (ou simplesmente `ano % 5 == 0`)

**3.**

| A | B | nao B | A ou nao B |
| --- | --- | --- | --- |
| V | V | F | V |
| V | F | V | V |
| F | V | F | F |
| F | F | V | V |

**4.** a) `Quente` b) `Agradável` c) `Frio` d) `Agradável` (30 > 30 é falso; 30 >= 20 é verdadeiro)

**5.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro idade

		escreva("Idade: ")
		leia(idade)

		se (idade <= 10)
		{
			escreva("Infantil\n")
		}
		senao se (idade <= 15)
		{
			escreva("Juvenil\n")
		}
		senao se (idade <= 17)
		{
			escreva("Júnior\n")
		}
		senao
		{
			escreva("Adulto\n")
		}
	}
}
```

Comentário: como a cadeia vai da menor faixa para a maior, cada condição só precisa do limite de cima. Quem chega ao `senao se (idade <= 15)` já tem mais de 10 anos.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro numero

		leia(numero)

		se (numero > 0)
		{
			escreva("positivo\n")
		}
		senao se (numero < 0)
		{
			escreva("negativo\n")
		}
		senao
		{
			escreva("zero\n")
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
		inteiro coxinhas
		caracter suco

		escreva("Quantas coxinhas? ")
		leia(coxinhas)
		escreva("Comprou suco? (S/N) ")
		leia(suco)

		se (coxinhas >= 3 e suco == 'S')
		{
			escreva("Ganhou um bombom!\n")
		}
		senao
		{
			escreva("Sem bombom desta vez.\n")
		}
	}
}
```

**8.**

```portugol
programa
{
	funcao inicio()
	{
		real nota

		escreva("Nota: ")
		leia(nota)

		se (nota < 0 ou nota > 10)
		{
			escreva("Nota inválida\n")
		}
		senao se (nota >= 9)
		{
			escreva("Conceito A\n")
		}
		senao se (nota >= 7)
		{
			escreva("Conceito B\n")
		}
		senao se (nota >= 5)
		{
			escreva("Conceito C\n")
		}
		senao
		{
			escreva("Conceito D\n")
		}
	}
}
```

Comentário: a validação vem **primeiro**. Se ela viesse por último, uma nota 15 pararia em `nota >= 9` e ganharia conceito A.

**9.**

```portugol
programa
{
	funcao inicio()
	{
		caracter letra

		escreva("Letra minúscula: ")
		leia(letra)

		se (letra == 'a' ou letra == 'e' ou letra == 'i' ou letra == 'o' ou letra == 'u')
		{
			escreva("vogal\n")
		}
		senao
		{
			escreva("consoante\n")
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
		const real FREQUENCIA_MINIMA = 75.0
		real media, frequencia

		escreva("Média: ")
		leia(media)
		escreva("Frequência (%): ")
		leia(frequencia)

		se (frequencia < FREQUENCIA_MINIMA)
		{
			escreva("Reprovado por falta\n")
		}
		senao se (media >= 7)
		{
			escreva("Aprovado\n")
		}
		senao se (media >= 5)
		{
			escreva("Recuperação\n")
		}
		senao
		{
			escreva("Reprovado por nota\n")
		}
	}
}
```

Comentário: é o Exemplo 7.3 sem o `e media < 7`, que era redundante. Quando a cadeia está em ordem, cada `senao se` "herda" as respostas negativas das perguntas anteriores. A versão com a faixa completa é mais explícita; esta é mais enxuta. As duas estão certas.

**11.**

| Passo | idade | idade < 12 | idade > 60 | `e` | `ou` |
| --- | --- | --- | --- | --- | --- |
| 1 | 8 | V | F | F | V |
| 2 | 30 | F | F | F | F |
| 3 | 70 | F | V | F | V |

Com `e`, a condição é **impossível**: nenhuma idade é menor que 12 e maior que 60 ao mesmo tempo, e todo mundo paga ônibus. O correto é `se (idade < 12 ou idade > 60)`, que dá a resposta certa nas três linhas.

**12.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro a, b, c

		leia(a)
		leia(b)
		leia(c)

		se (a < b e b < c)
		{
			escreva(a, " ", b, " ", c, "\n")
		}
		senao se (a < c e c < b)
		{
			escreva(a, " ", c, " ", b, "\n")
		}
		senao se (b < a e a < c)
		{
			escreva(b, " ", a, " ", c, "\n")
		}
		senao se (b < c e c < a)
		{
			escreva(b, " ", c, " ", a, "\n")
		}
		senao se (c < a e a < b)
		{
			escreva(c, " ", a, " ", b, "\n")
		}
		senao
		{
			escreva(c, " ", b, " ", a, "\n")
		}
	}
}
```

Comentário: com 3 números, são 6 ordens. Com 10 números, seriam mais de 3 milhões. Ordenar com `se` não escala: quando chegarem os vetores e a repetição (capítulos 11 e 12), você vai ver jeitos de ordenar que funcionam para qualquer quantidade.

**13.** a) `idade < 18 ou possuiCarteira != 'S'` b) `turno != 'M' e turno != 'T'` c) `nota >= 0 e nota <= 10`

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A

		leia(A)

		se ((A % 4 == 0 e A % 100 != 0) ou A % 400 == 0)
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

Teste de mesa com os quatro exemplos:

| Passo | A | A % 4 == 0 | A % 100 != 0 | A % 400 == 0 | `(... e ...) ou ...` | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2024 | V | V | F | `V ou F` = V | `S` |
| 2 | 1900 | V | F | F | `F ou F` = F | `N` |
| 3 | 2000 | V | F | V | `F ou V` = V | `S` |
| 4 | 2027 | F | V | F | `F ou F` = F | `N` |

Comentário: a regra em português tem uma "exceção da exceção". A condição traduz assim: "divisível por 4 **e não** por 100, **ou** divisível por 400". Os exemplos 2 e 3 são os que pegam quem esquece uma das partes.

**Problema 2.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro A, B, C

		leia(A)
		leia(B)
		leia(C)

		se (A >= B + C ou B >= A + C ou C >= A + B)
		{
			escreva("invalido\n")
		}
		senao se (A == B e B == C)
		{
			escreva("equilatero\n")
		}
		senao se (A == B ou B == C ou A == C)
		{
			escreva("isosceles\n")
		}
		senao
		{
			escreva("escaleno\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | A, B, C | Algum lado >= soma dos outros? | A == B e B == C? | Algum par igual? | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | 3, 4, 5 | F | F | F | `escaleno` |
| 2 | 5, 5, 8 | F | F | V (A == B) | `isosceles` |
| 3 | 7, 7, 7 | F | V | (não testa) | `equilatero` |
| 4 | 1, 2, 3 | V (3 >= 1 + 2) | (não testa) | (não testa) | `invalido` |

Comentário: a primeira condição usa De Morgan. "Forma triângulo" é `A < B + C e B < A + C e C < A + B`; "não forma" é a negação, que vira três `>=` ligados por `ou`. A ordem importa: equilátero vem antes de isósceles, porque um triângulo equilátero também tem "pelo menos um par igual".

**Problema 3.**

```portugol
programa
{
	funcao inicio()
	{
		inteiro P1, S1, G1, P2, S2, G2

		leia(P1)
		leia(S1)
		leia(G1)
		leia(P2)
		leia(S2)
		leia(G2)

		se (P1 > P2)
		{
			escreva("A\n")
		}
		senao se (P2 > P1)
		{
			escreva("B\n")
		}
		senao se (S1 > S2)
		{
			escreva("A\n")
		}
		senao se (S2 > S1)
		{
			escreva("B\n")
		}
		senao se (G1 > G2)
		{
			escreva("A\n")
		}
		senao se (G2 > G1)
		{
			escreva("B\n")
		}
		senao
		{
			escreva("jogo extra\n")
		}
	}
}
```

Teste de mesa com os quatro exemplos:

| Passo | Exemplo | Pontos | Saldo | Gols | Condição que parou a cadeia | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 20 × 17 | (não testa) | (não testa) | `P1 > P2` | `A` |
| 2 | 2 | 20 × 20 | 5 × 8 | (não testa) | `S2 > S1` | `B` |
| 3 | 3 | 20 × 20 | 5 × 5 | 18 × 21 | `G2 > G1` | `B` |
| 4 | 4 | 20 × 20 | 5 × 5 | 18 × 18 | nenhuma | `jogo extra` |

Comentário: o exemplo 1 mostra a força do `senao se`. O time B tem saldo e gols maiores, mas isso não importa: os pontos já decidiram. A cadeia percorre os critérios na ordem do regulamento, e cada `senao se` só é testado quando todos os critérios anteriores deram empate. Não foi preciso nenhum `e`.
