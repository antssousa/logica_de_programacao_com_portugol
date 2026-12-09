# Capítulo 14 – Cadeias e bibliotecas do Portugol Studio

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Incluir** uma biblioteca no programa com `inclua biblioteca ... --> apelido` e chamar suas funções.
2. **Usar** as funções da biblioteca `Matematica` para potência, raiz e arredondamento.
3. **Manipular** cadeias com a biblioteca `Texto`: tamanho, maiúsculas, caracteres e trechos.
4. **Sortear** números com a biblioteca `Util` e **converter** valores com a biblioteca `Tipos`.
5. **Percorrer** uma cadeia caractere por caractere com `para`.

---

## Situação-problema: médias com casas demais e nomes bagunçados

O boletim do capítulo 13 mostrou a média do Caio como `6.625`, e a média da turma no 1º bimestre como `6.666666666666667`. A professora Helena torceu o nariz:

> — Ninguém escreve média com quinze casas decimais. No boletim, é **uma** casa: 6.6, 6.7.

E tinha mais. Cada professor digitou os nomes de um jeito: `maria clara`, `MARIA CLARA`, `Maria clara`. Na hora de procurar um aluno (capítulo 12), `"maria clara" == "Maria Clara"` dá falso, e o sistema diz que a aluna não existe.

> — Para arredondar, dá para fazer uma conta com `inteiro`... — começou o Caio.

> — E para passar para maiúsculas, uma tabela com as 26 letras e um `escolha` com 26 casos? — riu a Bia. — Alguém já deve ter feito isso.

Alguém já fez. O Portugol Studio vem com **bibliotecas**: coleções de funções prontas, testadas, que você só precisa chamar.

---

## 14.1 O que é uma biblioteca e como usá-la

Uma **biblioteca** é um conjunto de funções prontas, agrupadas por assunto. Você já usa funções desde o capítulo 2: `escreva` e `leia` são funções que já vêm na linguagem. As das bibliotecas precisam ser **incluídas** antes do uso.

```text
programa
{
	inclua biblioteca NomeDaBiblioteca --> apelido

	funcao inicio()
	{
		... apelido.nome_da_funcao(valores) ...
	}
}
```

**Exemplo 14.1 – Primeira chamada a uma biblioteca**

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		real media = 6.625

		escreva("Média original: ", media, "\n")
		escreva("Média no boletim: ", mat.arredondar(media, 1), "\n")
	}
}
```

```text
Média original: 6.625
Média no boletim: 6.6
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `inclua biblioteca Matematica --> mat` | Fica **dentro** de `programa`, **antes** de `funcao inicio()`. Diz: "vou usar a biblioteca `Matematica` e vou chamá-la de `mat`". |
| `mat.arredondar(media, 1)` | Chama a função `arredondar` da biblioteca `mat`: apelido, **ponto**, nome da função, parênteses com os valores. |
| `media` e `1` | Os **parâmetros** (ou argumentos): os valores que a função precisa receber. Aqui, o número e a quantidade de casas decimais. |
| O resultado | A função **devolve** um valor (6.6), que pode ser mostrado, guardado numa variável ou usado numa conta. |

> **Dica:** o apelido é escolhido por você. `mat`, `m`, `matematica` funcionam. Escolha algo curto, já que ele vai aparecer em toda chamada. Neste livro, usamos sempre `mat`, `tx`, `u` e `tp`.

> **Atenção:** os nomes das bibliotecas começam com **maiúscula** e não têm acento: `Matematica`, `Texto`, `Util`, `Tipos`. Os nomes das funções são em **minúsculas**, com palavras separadas por `_`: `numero_caracteres`, `caixa_alta`.

Para descobrir todas as funções de uma biblioteca, use a **Ajuda** do Portugol Studio (menu de ajuda, seção "Bibliotecas"). Lá, cada função tem descrição, parâmetros e exemplo.

---

## 14.2 Biblioteca Matematica

| Função | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `potencia(base, expoente)` | base elevada ao expoente | `mat.potencia(2.0, 10.0)` | 1024.0 |
| `raiz(radicando, indice)` | raiz de índice dado | `mat.raiz(16.0, 2.0)` | 4.0 |
| `arredondar(numero, casas)` | arredonda para N casas | `mat.arredondar(6.625, 1)` | 6.6 |
| `valor_absoluto(numero)` | módulo (sem sinal) | `mat.valor_absoluto(-3.0)` | 3.0 |
| `maior_numero(a, b)` | o maior dos dois | `mat.maior_numero(7.0, 9.5)` | 9.5 |
| `menor_numero(a, b)` | o menor dos dois | `mat.menor_numero(7.0, 9.5)` | 7.0 |
| `PI` (constante) | o número π | `mat.PI` | 3.141592653589793 |

Todas trabalham com `real` e devolvem `real`. Se você passar um `inteiro`, o Portugol Studio converte automaticamente (e mostra um aviso). Se guardar o resultado num `inteiro`, ele é truncado, como no capítulo 3.

**Exemplo 14.2 – Distância entre dois pontos**

A quadra da escola tem um sistema de coordenadas (em metros). A distância entre dois pontos (x1, y1) e (x2, y2) é a raiz quadrada de (x2 − x1)² + (y2 − y1)², pelo teorema de Pitágoras.

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		real x1, y1, x2, y2, distancia

		leia(x1)
		leia(y1)
		leia(x2)
		leia(y2)

		distancia = mat.raiz(mat.potencia(x2 - x1, 2.0) + mat.potencia(y2 - y1, 2.0), 2.0)

		escreva("Distância: ", mat.arredondar(distancia, 2), " m\n")
	}
}
```

Com os pontos (0, 0) e (3, 4), a saída é `Distância: 5.0 m`. Com (1, 1) e (4, 3), é `Distância: 3.61 m`.

Repare que uma chamada pode estar **dentro** de outra: `mat.raiz(mat.potencia(...) + mat.potencia(...), 2.0)`. O Portugol Studio calcula primeiro as de dentro, como nos parênteses da matemática.

---

## 14.3 Biblioteca Texto

| Função | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `numero_caracteres(cad)` | tamanho da cadeia | `tx.numero_caracteres("Bia")` | 3 |
| `caixa_alta(cad)` | tudo em maiúsculas | `tx.caixa_alta("maria clara")` | `"MARIA CLARA"` |
| `caixa_baixa(cad)` | tudo em minúsculas | `tx.caixa_baixa("CAIO")` | `"caio"` |
| `obter_caracter(cad, i)` | o caractere da posição i | `tx.obter_caracter("Caio", 0)` | `'C'` |
| `extrair_subtexto(cad, ini, fim)` | trecho de ini até antes de fim | `tx.extrair_subtexto("Portugol", 0, 4)` | `"Port"` |
| `posicao_texto(busca, cad, ini)` | onde `busca` aparece em `cad`, a partir de ini (−1 se não aparece) | `tx.posicao_texto("tu", "Portugol", 0)` | 3 |
| `substituir(cad, de, para)` | troca todas as ocorrências | `tx.substituir("1A-2025", "2025", "2026")` | `"1A-2026"` |

Uma cadeia funciona como um **vetor de caracteres**: as posições começam em 0 e vão até o tamanho − 1. A diferença é que não se escreve `nome[0]` (o Portugol Studio recusa); usa-se `tx.obter_caracter(nome, 0)`.

| Posição | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| `"Caio"` | C | a | i | o |

**Exemplo 14.3 – Padronizando os nomes em maiúsculas**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		const inteiro N = 3
		cadeia nomes[N]
		cadeia procurado
		inteiro posicao

		para (inteiro i = 0; i < N; i++)
		{
			escreva("Nome ", i + 1, ": ")
			leia(nomes[i])
			nomes[i] = tx.caixa_alta(nomes[i])
		}

		escreva("Procurar: ")
		leia(procurado)
		procurado = tx.caixa_alta(procurado)

		posicao = -1
		para (inteiro i = 0; i < N; i++)
		{
			se (nomes[i] == procurado)
			{
				posicao = i
			}
		}

		se (posicao != -1)
		{
			escreva(procurado, " é o aluno ", posicao + 1, "\n")
		}
		senao
		{
			escreva(procurado, " não encontrado\n")
		}
	}
}
```

Com os nomes `maria clara`, `CAIO` e `Bia`, e a busca por `Maria Clara`:

```text
Nome 1: maria clara
Nome 2: CAIO
Nome 3: Bia
Procurar: Maria Clara
MARIA CLARA é o aluno 1
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `nomes[i] = tx.caixa_alta(nomes[i])` | Lê o nome e, em seguida, substitui pela versão em maiúsculas. A função **não altera** a cadeia original: ela devolve uma cadeia nova, que precisa ser guardada. |
| `procurado = tx.caixa_alta(procurado)` | O valor procurado também é padronizado. Agora, os dois lados da comparação estão no mesmo formato. |
| `nomes[i] == procurado` | A comparação de cadeias do capítulo 6, sem a armadilha das maiúsculas. |

### Percorrendo uma cadeia caractere por caractere

Com `numero_caracteres` e `obter_caracter`, um `para` visita cada letra, exatamente como visitava cada posição de um vetor.

**Exemplo 14.4 – Iniciais de um nome**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia nome, iniciais
		caracter c, anterior

		escreva("Nome completo: ")
		leia(nome)

		iniciais = ""
		anterior = ' '
		para (inteiro i = 0; i < tx.numero_caracteres(nome); i++)
		{
			c = tx.obter_caracter(nome, i)
			se (anterior == ' ' e c != ' ')
			{
				iniciais = iniciais + c
			}
			anterior = c
		}

		escreva("Iniciais: ", tx.caixa_alta(iniciais), "\n")
	}
}
```

Com `ana beatriz souza`, a saída é `Iniciais: ABS`.

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `iniciais = ""` | Uma cadeia **vazia**: o "zero" das cadeias, ponto de partida de um acumulador de texto. |
| `anterior = ' '` | Faz de conta que antes da primeira letra havia um espaço, para que a primeira letra conte como inicial. |
| `i < tx.numero_caracteres(nome)` | O laço vai da posição 0 até o tamanho − 1. |
| `c = tx.obter_caracter(nome, i)` | O caractere da posição atual. |
| `anterior == ' ' e c != ' '` | Uma inicial é uma letra que vem logo depois de um espaço. |
| `iniciais = iniciais + c` | Concatenação (capítulo 4): junta o caractere ao fim da cadeia. |

---

## 14.4 Biblioteca Util: números sorteados e pausas

| Função | O que faz | Exemplo |
| --- | --- | --- |
| `sorteia(min, max)` | sorteia um inteiro entre min e max, **incluindo os dois** | `u.sorteia(1, 6)` (um dado) |
| `aguarde(ms)` | pausa o programa por ms milissegundos | `u.aguarde(1000)` (1 segundo) |
| `numero_elementos(vetor)` | tamanho de um vetor | `u.numero_elementos(notas)` |

**Exemplo 14.5 – Jogo de adivinhação com número sorteado**

O jogo do exercício 7 do capítulo 10 tinha o número secreto fixo, 42. Depois da primeira partida, todo mundo já sabia a resposta.

```portugol
programa
{
	inclua biblioteca Util --> u

	funcao inicio()
	{
		inteiro secreto, palpite, tentativas

		secreto = u.sorteia(1, 100)
		tentativas = 0

		escreva("Pensei num número de 1 a 100. Adivinhe!\n")
		faca
		{
			escreva("Palpite: ")
			leia(palpite)
			tentativas++

			se (palpite < secreto)
			{
				escreva("Mais alto\n")
			}
			senao se (palpite > secreto)
			{
				escreva("Mais baixo\n")
			}
		}
		enquanto (palpite != secreto)

		escreva("Acertou em ", tentativas, " tentativa(s)!\n")
	}
}
```

A cada execução, o número secreto é outro. A única mudança em relação ao capítulo 10 é a linha `secreto = u.sorteia(1, 100)`.

> **Curiosidade:** computadores não sorteiam "de verdade": eles calculam sequências de números que **parecem** aleatórias, a partir de uma semente (geralmente o relógio). Por isso esses números se chamam **pseudoaleatórios**. Para jogos e simulações, é mais que suficiente.

> **Dica:** com uma estratégia esperta (sempre chutar o meio do intervalo que sobrou: 50, depois 25 ou 75...), você acerta qualquer número de 1 a 100 em, no máximo, **7** tentativas. Essa estratégia se chama **busca binária**.

---

## 14.5 Biblioteca Tipos: convertendo texto em número

Às vezes um número chega como cadeia: o usuário digitou `"42"` num campo de texto, ou o número faz parte de um código como `"1A-2026"`. Para fazer contas, é preciso convertê-lo.

| Função | O que faz | Exemplo | Resultado |
| --- | --- | --- | --- |
| `cadeia_e_inteiro(cad, 10)` | a cadeia representa um inteiro? | `tp.cadeia_e_inteiro("4x", 10)` | `falso` |
| `cadeia_para_inteiro(cad, 10)` | converte cadeia em inteiro | `tp.cadeia_para_inteiro("42", 10)` | 42 |
| `cadeia_para_real(cad)` | converte cadeia em real | `tp.cadeia_para_real("7.5")` | 7.5 |
| `caracter_para_inteiro(c)` | converte um dígito em número | `tp.caracter_para_inteiro('7')` | 7 |
| `inteiro_para_cadeia(n, 10)` | converte inteiro em cadeia | `tp.inteiro_para_cadeia(2026, 10)` | `"2026"` |

O `10` nas funções de inteiro é a **base** de numeração (decimal). Com 2, a cadeia seria lida em binário.

**Exemplo 14.6 – Somando os dígitos da matrícula**

```portugol
programa
{
	inclua biblioteca Texto --> tx
	inclua biblioteca Tipos --> tp

	funcao inicio()
	{
		cadeia matricula
		caracter c
		inteiro soma

		escreva("Matrícula: ")
		leia(matricula)

		soma = 0
		para (inteiro i = 0; i < tx.numero_caracteres(matricula); i++)
		{
			c = tx.obter_caracter(matricula, i)
			se (c >= '0' e c <= '9')
			{
				soma = soma + tp.caracter_para_inteiro(c)
			}
		}

		escreva("Soma dos dígitos: ", soma, "\n")
	}
}
```

Com `2026-1A-0457`, a saída é `Soma dos dígitos: 27` (2 + 0 + 2 + 6 + 1 + 0 + 4 + 5 + 7). Os caracteres que não são dígitos (`-` e `A`) são pulados pelo `se`: os dígitos `'0'` a `'9'` vêm em sequência na tabela de caracteres, então `c >= '0' e c <= '9'` testa se `c` é um dígito.

---

## Testes de mesa

### Teste 1 – Percorrendo uma cadeia caractere por caractere (Exemplo 14.4)

Entrada: `ana bia`. Tamanho: 7.

| Passo | i | c | anterior (antes) | anterior == ' ' e c != ' '? | iniciais |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | `a` | `' '` | V | `"a"` |
| 2 | 1 | `n` | `a` | F | `"a"` |
| 3 | 2 | `a` | `n` | F | `"a"` |
| 4 | 3 | `' '` | `a` | F | `"a"` |
| 5 | 4 | `b` | `' '` | V | `"ab"` |
| 6 | 5 | `i` | `b` | F | `"ab"` |
| 7 | 6 | `a` | `i` | F | `"ab"` |

Saída: `Iniciais: AB`. O teste de mesa mostra o papel do `anterior`: ele "lembra" o caractere da volta passada, como o `anterior` do Problema 3 do capítulo 11.

### Teste 2 – Soma dos dígitos com caracteres misturados (Exemplo 14.6)

Entrada: `7B-30`.

| Passo | i | c | É dígito? | tp.caracter_para_inteiro(c) | soma |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | `7` | V | 7 | 7 |
| 2 | 1 | `B` | F | – | 7 |
| 3 | 2 | `-` | F | – | 7 |
| 4 | 3 | `3` | V | 3 | 10 |
| 5 | 4 | `0` | V | 0 | 10 |

Saída: `Soma dos dígitos: 10`. Se o `se` não existisse, a chamada `tp.caracter_para_inteiro('B')` causaria erro de execução: a conversão só funciona com dígitos.

---

## Erros comuns

**1. Esquecer o inclua.**
Chamar `mat.raiz(...)` sem `inclua biblioteca Matematica --> mat`. O Portugol Studio não sabe o que é `mat`.
**Como corrigir:** inclua a biblioteca no início do programa, dentro de `programa` e antes das funções.

**2. Colocar o inclua no lugar errado.**
Dentro de `funcao inicio()` ou fora de `programa`.
**Como corrigir:** o `inclua` fica logo depois de `programa {`.

**3. Errar o nome da biblioteca ou da função.**
`Matemática` (com acento), `matematica` (minúscula), `tx.caixaAlta` (sem `_`), `tx.tamanho`.
**Como corrigir:** consulte a Ajuda do Portugol Studio; os nomes precisam ser exatos.

**4. Chamar a função sem o apelido.**
`arredondar(media, 1)` em vez de `mat.arredondar(media, 1)`.
**Como corrigir:** apelido, ponto, função.

**5. Achar que a função altera a variável.**
`tx.caixa_alta(nome)` sozinho numa linha é aceito pelo Portugol Studio, mas não muda `nome`: o resultado é calculado e jogado fora.
**Como corrigir:** guarde o resultado: `nome = tx.caixa_alta(nome)`.

**6. Acessar a cadeia como vetor.**
`nome[0]`. O Portugol Studio responde "A variável nome está sendo utilizada como um vetor".
**Como corrigir:** `tx.obter_caracter(nome, 0)`.

**7. Ir até o tamanho, inclusive.**
`para (inteiro i = 0; i <= tx.numero_caracteres(nome); i++)`: a última volta pede uma posição que não existe.
**Como corrigir:** `i < tx.numero_caracteres(nome)`, como nos vetores.

**8. Confundir o dígito com o número.**
`'7'` é um caractere; `7` é um inteiro. `'7' + 1` não dá 8.
**Como corrigir:** converta com `tp.caracter_para_inteiro('7')`.

**9. Esperar que o sorteio se repita.**
Testar um programa com `u.sorteia` e esperar sempre a mesma saída.
**Como corrigir:** para testar a lógica, troque temporariamente o sorteio por um valor fixo; depois, volte ao sorteio.

---

## Para pensar

O que o programa abaixo mostra quando o usuário digita `banana`? E `Arara`? Descubra o que ele conta.

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia palavra
		inteiro conta

		leia(palavra)
		palavra = tx.caixa_baixa(palavra)

		conta = 0
		para (inteiro i = 0; i < tx.numero_caracteres(palavra); i++)
		{
			se (tx.obter_caracter(palavra, i) == 'a')
			{
				conta++
			}
		}

		escreva(conta, "\n")
	}
}
```

(Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Diga o resultado de cada chamada (considere `mat`, `tx` e `tp` incluídos):

a) `mat.potencia(3.0, 2.0)` b) `mat.raiz(27.0, 3.0)` c) `mat.arredondar(7.85, 1)` d) `tx.numero_caracteres("Portugol Studio")` e) `tx.obter_caracter("Helena", 2)` f) `tx.extrair_subtexto("Sistema de Notas", 11, 16)` g) `tp.cadeia_para_inteiro("12", 10) * 2`

**2.** Escreva a linha de `inclua` para usar a biblioteca `Texto` com o apelido `t`. Como fica a chamada de `caixa_alta` com esse apelido?

**3.** Por que este trecho não muda nada? `tx.caixa_alta(turma)`. Como corrigir?

**4.** Quantas voltas dá o laço `para (inteiro i = 0; i < tx.numero_caracteres("1A"); i++)`? Quais caracteres ele visita?

### Aplicação

**5.** Faça um programa que leia o raio de um círculo e mostre a área (π × r²), arredondada para 2 casas.

**6.** Faça um programa que leia as três notas de um aluno e mostre a média arredondada para 1 casa decimal.

**7.** Faça um programa que leia uma palavra e a mostre **soletrada**, uma letra por linha, e depois mostre quantas letras ela tem.

**8.** Faça um programa que simule o lançamento de dois dados 10 vezes e mostre, para cada lançamento, os dois valores e a soma.

**9.** Faça um programa que leia um nome completo e mostre só o **primeiro nome**. Dica: encontre a posição do primeiro espaço com `tx.posicao_texto(" ", nome, 0)` e use `tx.extrair_subtexto`.

### Desafio

**10.** Faça um programa que leia uma frase e a mostre **invertida**: `Bom dia` vira `aid moB`.

**11.** Faça um programa que leia uma frase e conte quantas **palavras** ela tem (palavras separadas por um ou mais espaços).

**12.** A senha do Wi-Fi da escola precisa ter pelo menos 8 caracteres, pelo menos um dígito e pelo menos uma letra maiúscula. Faça um programa que leia uma senha e diga se ela é forte ou o que está faltando. Dica: para saber se um caractere é maiúsculo, compare com `'A'` e `'Z'`, como no Exemplo 14.6.

**13.** Faça um "sorteador de duplas": leia 6 nomes num vetor e, usando `u.sorteia`, embaralhe o vetor (para cada posição i, sorteie uma posição j de 0 a 5 e troque os dois). Depois, mostre as 3 duplas formadas por posições consecutivas.

---

## Problemas estilo olimpíada

### Problema 1 – Palíndromo

Palíndromos são palavras que se leem igual de trás para frente, como `arara`, `osso` e `radar`. A Bia está colecionando palíndromos e quer um programa que confira os candidatos.

- **Tarefa:** dizer se uma palavra é palíndromo.
- **Entrada:** uma linha com uma palavra P, só com letras minúsculas sem acento.
- **Saída:** uma linha com `S` se P for palíndromo, ou `N` caso contrário.
- **Restrições:** 1 ≤ tamanho de P ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `arara` | `S` |
| 2 | `osso` | `S` |
| 3 | `portugol` | `N` |
| 4 | `a` | `S` |

### Problema 2 – Cifra de César

Júlio César, o imperador romano, mandava mensagens secretas trocando cada letra pela letra que fica K posições à frente no alfabeto. Com K = 3, `a` vira `d`, `b` vira `e`, e assim por diante; no fim do alfabeto, a contagem volta ao começo: `x` vira `a`, `y` vira `b`, `z` vira `c`.

- **Tarefa:** cifrar uma mensagem.
- **Entrada:** a primeira linha contém o inteiro K. A segunda contém a mensagem M, com letras minúsculas sem acento e espaços.
- **Saída:** uma linha com a mensagem cifrada. Os espaços são mantidos.
- **Restrições:** 0 ≤ K ≤ 25; 1 ≤ tamanho de M ≤ 200.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `3`<br>`ataque ao amanhecer` | `dwdtxh dr dpdqkhfhu` |
| 2 | `1`<br>`xyz` | `yza` |
| 3 | `0`<br>`portugol` | `portugol` |

> **Dica:** guarde o alfabeto numa cadeia, `"abcdefghijklmnopqrstuvwxyz"`. A posição de uma letra nessa cadeia (com `tx.posicao_texto`) é o número dela, de 0 a 25. A letra cifrada está na posição `(posição + K) % 26`.

### Problema 3 – Contando vogais

A professora de Português pediu à turma que escrevesse frases com muitas vogais. Para conferir quem ganhou, o Caio quer um programa.

- **Tarefa:** contar as vogais de uma frase.
- **Entrada:** uma linha com a frase F, com letras maiúsculas e minúsculas sem acento, espaços e sinais de pontuação.
- **Saída:** uma linha com a quantidade de vogais (a, e, i, o, u, maiúsculas ou minúsculas).
- **Restrições:** 1 ≤ tamanho de F ≤ 200.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `Bom dia, turma!` | `5` |
| 2 | `AEIOU aeiou` | `10` |
| 3 | `xyz` | `0` |

---

## Resumo do capítulo

- Uma **biblioteca** é um conjunto de funções prontas. Inclua com `inclua biblioteca Nome --> apelido`, logo depois de `programa {`, e chame com `apelido.funcao(parâmetros)`.
- **Matematica**: `potencia`, `raiz`, `arredondar`, `valor_absoluto`, `maior_numero`, `menor_numero` e a constante `PI`.
- **Texto**: `numero_caracteres`, `caixa_alta`, `caixa_baixa`, `obter_caracter`, `extrair_subtexto`, `posicao_texto`, `substituir`.
- **Util**: `sorteia(min, max)` (inclui os dois extremos) e `aguarde(ms)`.
- **Tipos**: conversões como `cadeia_para_inteiro(cad, 10)`, `cadeia_para_real`, `caracter_para_inteiro`.
- As funções **devolvem** um valor novo; para mudar a variável, guarde o resultado nela.
- Uma cadeia se percorre como um vetor: `para (inteiro i = 0; i < tx.numero_caracteres(s); i++)` com `tx.obter_caracter(s, i)`.

---

## Gabarito comentado

**Para pensar.** O programa conta quantas letras `a` a palavra tem, sem diferenciar maiúsculas de minúsculas. Com `banana`, a saída é `3`. Com `Arara`, também é `3`: o `caixa_baixa` transforma o `A` inicial em `a` antes da contagem.

| Passo | i | caractere de "arara" | == 'a'? | conta |
| --- | --- | --- | --- | --- |
| 1 | 0 | a | V | 1 |
| 2 | 1 | r | F | 1 |
| 3 | 2 | a | V | 2 |
| 4 | 3 | r | F | 2 |
| 5 | 4 | a | V | 3 |

Sem a linha do `caixa_baixa`, `Arara` daria 2, porque `'A'` é diferente de `'a'`.

**1.** a) 9.0 b) 3.0 c) 7.9 d) 15 (o espaço conta) e) `'l'` (H=0, e=1, l=2) f) `"Notas"` g) 24

**2.** `inclua biblioteca Texto --> t`, e a chamada fica `t.caixa_alta(turma)`.

**3.** A função devolve a cadeia em maiúsculas, mas o resultado não é guardado em lugar nenhum: o programa roda, sem erro e sem efeito. Correção: `turma = tx.caixa_alta(turma)`.

**4.** 2 voltas: `i = 0` visita `'1'` e `i = 1` visita `'A'`.

**5.**

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		real raio, area

		escreva("Raio: ")
		leia(raio)

		area = mat.PI * mat.potencia(raio, 2.0)

		escreva("Área: ", mat.arredondar(area, 2), "\n")
	}
}
```

Com raio 3, a saída é `Área: 28.27`.

**6.**

```portugol
programa
{
	inclua biblioteca Matematica --> mat

	funcao inicio()
	{
		real n1, n2, n3, media

		leia(n1)
		leia(n2)
		leia(n3)

		media = (n1 + n2 + n3) / 3
		escreva("Média: ", mat.arredondar(media, 1), "\n")
	}
}
```

Com 7.0, 8.0 e 8.0 (média 7.666...), a saída é `Média: 7.7`.

**7.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia palavra

		leia(palavra)

		para (inteiro i = 0; i < tx.numero_caracteres(palavra); i++)
		{
			escreva(tx.obter_caracter(palavra, i), "\n")
		}
		escreva("Total: ", tx.numero_caracteres(palavra), " letras\n")
	}
}
```

**8.**

```portugol
programa
{
	inclua biblioteca Util --> u

	funcao inicio()
	{
		inteiro d1, d2

		para (inteiro lancamento = 1; lancamento <= 10; lancamento++)
		{
			d1 = u.sorteia(1, 6)
			d2 = u.sorteia(1, 6)
			escreva("Lançamento ", lancamento, ": ", d1, " + ", d2, " = ", d1 + d2, "\n")
		}
	}
}
```

**9.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia nome
		inteiro espaco

		escreva("Nome completo: ")
		leia(nome)

		espaco = tx.posicao_texto(" ", nome, 0)
		se (espaco == -1)
		{
			escreva("Primeiro nome: ", nome, "\n")
		}
		senao
		{
			escreva("Primeiro nome: ", tx.extrair_subtexto(nome, 0, espaco), "\n")
		}
	}
}
```

Comentário: o `extrair_subtexto` vai da posição inicial até **antes** da final, então `(nome, 0, espaco)` pega exatamente o primeiro nome, sem o espaço. O `se` trata o caso de um nome sem sobrenome, em que `posicao_texto` devolve −1.

**10.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia frase, invertida

		leia(frase)

		invertida = ""
		para (inteiro i = tx.numero_caracteres(frase) - 1; i >= 0; i--)
		{
			invertida = invertida + tx.obter_caracter(frase, i)
		}

		escreva(invertida, "\n")
	}
}
```

**11.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia frase
		caracter c, anterior
		inteiro palavras

		leia(frase)

		palavras = 0
		anterior = ' '
		para (inteiro i = 0; i < tx.numero_caracteres(frase); i++)
		{
			c = tx.obter_caracter(frase, i)
			se (anterior == ' ' e c != ' ')
			{
				palavras++
			}
			anterior = c
		}

		escreva(palavras, " palavra(s)\n")
	}
}
```

Comentário: é o Exemplo 14.4 com um contador no lugar da cadeia de iniciais. Cada palavra começa com um não-espaço depois de um espaço, então vários espaços seguidos não atrapalham.

**12.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia senha
		caracter c
		logico temDigito, temMaiuscula

		leia(senha)

		temDigito = falso
		temMaiuscula = falso
		para (inteiro i = 0; i < tx.numero_caracteres(senha); i++)
		{
			c = tx.obter_caracter(senha, i)
			se (c >= '0' e c <= '9')
			{
				temDigito = verdadeiro
			}
			se (c >= 'A' e c <= 'Z')
			{
				temMaiuscula = verdadeiro
			}
		}

		se (tx.numero_caracteres(senha) >= 8 e temDigito e temMaiuscula)
		{
			escreva("Senha forte\n")
		}
		senao
		{
			se (tx.numero_caracteres(senha) < 8)
			{
				escreva("Falta: pelo menos 8 caracteres\n")
			}
			se (nao temDigito)
			{
				escreva("Falta: pelo menos um dígito\n")
			}
			se (nao temMaiuscula)
			{
				escreva("Falta: pelo menos uma letra maiúscula\n")
			}
		}
	}
}
```

**13.**

```portugol
programa
{
	inclua biblioteca Util --> u

	funcao inicio()
	{
		const inteiro N = 6
		cadeia nomes[N]
		cadeia aux
		inteiro j

		para (inteiro i = 0; i < N; i++)
		{
			leia(nomes[i])
		}

		para (inteiro i = 0; i < N; i++)
		{
			j = u.sorteia(0, N - 1)
			aux = nomes[i]
			nomes[i] = nomes[j]
			nomes[j] = aux
		}

		para (inteiro i = 0; i < N; i += 2)
		{
			escreva("Dupla: ", nomes[i], " e ", nomes[i + 1], "\n")
		}
	}
}
```

Comentário: quando o sorteio dá `j == i`, a troca não muda nada, e está tudo bem. O último laço anda de 2 em 2 para formar as duplas (0 e 1, 2 e 3, 4 e 5).

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia P
		inteiro n
		logico palindromo

		leia(P)
		n = tx.numero_caracteres(P)

		palindromo = verdadeiro
		para (inteiro i = 0; i < n / 2; i++)
		{
			se (tx.obter_caracter(P, i) != tx.obter_caracter(P, n - 1 - i))
			{
				palindromo = falso
			}
		}

		se (palindromo)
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

Teste de mesa com o exemplo 3 (`portugol`, n = 8):

| Passo | i | n − 1 − i | Caractere i | Caractere n − 1 − i | Iguais? | palindromo |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 7 | p | l | F | F |
| 2 | 1 | 6 | o | o | V | F |
| 3 | 2 | 5 | r | g | F | F |
| 4 | 3 | 4 | t | u | F | F |

Saída: `N`. Comentário: é a mesma ideia do "Para pensar" do capítulo 12 (inverter o vetor), só que comparando em vez de trocar: a primeira letra com a última, a segunda com a penúltima, até o meio. Com uma letra só (exemplo 4), `1 / 2` é 0, o laço não executa e a resposta é `S`.

**Problema 2.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia alfabeto = "abcdefghijklmnopqrstuvwxyz"
		cadeia M, cifrada, letra
		inteiro K, posicao

		leia(K)
		leia(M)

		cifrada = ""
		para (inteiro i = 0; i < tx.numero_caracteres(M); i++)
		{
			letra = tx.extrair_subtexto(M, i, i + 1)
			posicao = tx.posicao_texto(letra, alfabeto, 0)
			se (posicao == -1)
			{
				cifrada = cifrada + letra
			}
			senao
			{
				cifrada = cifrada + tx.obter_caracter(alfabeto, (posicao + K) % 26)
			}
		}

		escreva(cifrada, "\n")
	}
}
```

Teste de mesa com o exemplo 2 (K = 1, `xyz`):

| Passo | i | letra | posicao no alfabeto | (posicao + 1) % 26 | Letra cifrada | cifrada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | x | 23 | 24 | y | `"y"` |
| 2 | 1 | y | 24 | 25 | z | `"yz"` |
| 3 | 2 | z | 25 | 0 | a | `"yza"` |

Saída: `yza`. Comentário: o `% 26` faz a "volta" do fim do alfabeto para o começo, como os ponteiros de um relógio. A letra é extraída como **cadeia** de um caractere (`extrair_subtexto(M, i, i + 1)`), porque `posicao_texto` procura uma cadeia dentro de outra. O espaço não está no alfabeto (posição −1) e é copiado sem mudança.

**Problema 3.**

```portugol
programa
{
	inclua biblioteca Texto --> tx

	funcao inicio()
	{
		cadeia F
		caracter c
		inteiro vogais

		leia(F)
		F = tx.caixa_baixa(F)

		vogais = 0
		para (inteiro i = 0; i < tx.numero_caracteres(F); i++)
		{
			c = tx.obter_caracter(F, i)
			se (c == 'a' ou c == 'e' ou c == 'i' ou c == 'o' ou c == 'u')
			{
				vogais++
			}
		}

		escreva(vogais, "\n")
	}
}
```

Teste de mesa com o exemplo 1 (`bom dia, turma!` depois do `caixa_baixa`), mostrando só os caracteres que são vogais:

| Passo | i | c | vogais |
| --- | --- | --- | --- |
| 1 | 1 | o | 1 |
| 2 | 5 | i | 2 |
| 3 | 6 | a | 3 |
| 4 | 10 | u | 4 |
| 5 | 13 | a | 5 |

Saída: `5`. Comentário: em vez de testar as maiúsculas e as minúsculas (dez comparações), o programa converte a frase inteira para minúsculas antes de contar. Pontuação e espaços não são vogais e simplesmente não entram na contagem.
