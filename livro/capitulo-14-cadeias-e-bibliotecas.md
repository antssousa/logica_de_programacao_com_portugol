# Capítulo 14 – Cadeias e bibliotecas do Portugol Studio

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Incluir uma biblioteca no programa com `inclua biblioteca ... --> apelido` e chamar suas funções.
2. Usar as funções da biblioteca `Matematica` para potência, raiz e arredondamento.
3. Manipular cadeias com a biblioteca `Texto`: tamanho, maiúsculas, caracteres e trechos.
4. Sortear números com a biblioteca `Util` e converter valores com a biblioteca `Tipos`.
5. Percorrer uma cadeia caractere por caractere com `para`.

---

## Situação-problema: médias e nomes

O boletim do capítulo 13 mostrou a média do Caio como `6.625`, e a média da turma no 1º bimestre como `6.666666666666667`. A professora Helena torceu o nariz:

> — Ninguém escreve média com quinze casas decimais. No boletim, é uma casa: 6.6, 6.7.

E tinha mais. Cada professor digitou os nomes de um jeito: `maria clara`, `MARIA CLARA`, `Maria clara`. Na hora de procurar um aluno (capítulo 12), `"maria clara" == "Maria Clara"` dá falso, e o sistema diz que a aluna não existe.

> — Para arredondar, dá para fazer uma conta com `inteiro`... — começou o Caio.

> — E para passar para maiúsculas, uma tabela com as 26 letras e um `escolha` com 26 casos? — riu a Bia. — Alguém já deve ter feito isso.

Alguém já fez. O Portugol Studio vem com bibliotecas: coleções de funções prontas, testadas, que você só precisa chamar.

---

## 14.1 O que é uma biblioteca e como usá-la

Uma biblioteca é um conjunto de funções prontas, agrupadas por assunto. Você já usa funções desde o capítulo 2: `escreva` e `leia` são funções que já vêm na linguagem. As das bibliotecas precisam ser incluídas antes do uso.

```text
programa {
	inclua biblioteca NomeDaBiblioteca --> apelido

	funcao inicio() {
		... apelido.nome_da_funcao(valores) ...
	}
}
```

**Exemplo 14.1 – Primeira chamada a uma biblioteca**

```portugol
programa {
	inclua biblioteca Matematica --> mat

	funcao inicio() {
		real media = 6.625

		escreva("Média original: ", media, "\n")
		escreva("Média no boletim: ", mat.arredondar(media, 1), "\n")
	}
}
```

```saida
Média original: 6.625
Média no boletim: 6.6
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `inclua biblioteca Matematica --> mat` | Fica dentro de `programa`, antes de `funcao inicio()`. Diz: "vou usar a biblioteca `Matematica` e vou chamá-la de `mat`". |
| `mat.arredondar(media, 1)` | Chama a função `arredondar` da biblioteca `mat`: apelido, ponto, nome da função, parênteses com os valores. |
| `media` e `1` | Os parâmetros (ou argumentos): os valores que a função precisa receber. Aqui, o número e a quantidade de casas decimais. |
| O resultado | A função devolve um valor (6.6), que pode ser mostrado, guardado numa variável ou usado numa conta. |

> **Dica:** o apelido é escolhido por você. `mat`, `m`, `matematica` funcionam. Escolha algo curto, já que ele vai aparecer em toda chamada. Neste livro, usamos sempre `mat`, `tx`, `u` e `tp`.

> **Atenção:** os nomes das bibliotecas começam com maiúscula e não têm acento: `Matematica`, `Texto`, `Util`, `Tipos`. Os nomes das funções são em minúsculas, com palavras separadas por `_`: `numero_caracteres`, `caixa_alta`.

Para descobrir todas as funções de uma biblioteca, use a Ajuda do Portugol Studio (menu de ajuda, seção "Bibliotecas"). Lá, cada função tem descrição, parâmetros e exemplo.

---

## 14.2 Biblioteca Matematica

| Função e exemplo | O que faz | Resultado |
| --- | --- | --- |
| `potencia(base, expoente)`<br>`mat.potencia(2.0, 10.0)` | base elevada ao expoente | 1024.0 |
| `raiz(radicando, indice)`<br>`mat.raiz(16.0, 2.0)` | raiz de índice dado | 4.0 |
| `arredondar(numero, casas)`<br>`mat.arredondar(6.625, 1)` | arredonda para N casas | 6.6 |
| `valor_absoluto(numero)`<br>`mat.valor_absoluto(-3.0)` | módulo (sem sinal) | 3.0 |
| `maior_numero(a, b)`<br>`mat.maior_numero(7.0, 9.5)` | o maior dos dois | 9.5 |
| `menor_numero(a, b)`<br>`mat.menor_numero(7.0, 9.5)` | o menor dos dois | 7.0 |
| `PI` (constante)<br>`mat.PI` | o número π | 3.141592653589793 |

Todas trabalham com `real` e devolvem `real`. Se você passar um `inteiro`, o Portugol Studio converte automaticamente (e mostra um aviso). Se guardar o resultado num `inteiro`, ele é truncado, como no capítulo 3.

**Exemplo 14.2 – Distância entre dois pontos**

A quadra da escola tem um sistema de coordenadas (em metros). A distância entre dois pontos (x1, y1) e (x2, y2) é a raiz quadrada de (x2 − x1)² + (y2 − y1)², pelo teorema de Pitágoras.

```portugol
programa {
	inclua biblioteca Matematica --> mat

	funcao inicio() {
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

Repare que uma chamada pode estar dentro de outra: `mat.raiz(mat.potencia(...) + mat.potencia(...), 2.0)`. O Portugol Studio calcula primeiro as de dentro, como nos parênteses da matemática.

---

## 14.3 Biblioteca Texto

| Função e exemplo | O que faz | Resultado |
| --- | --- | --- |
| `numero_caracteres(cad)`<br>`tx.numero_caracteres("Bia")` | tamanho da cadeia | 3 |
| `caixa_alta(cad)`<br>`tx.caixa_alta("maria clara")` | tudo em maiúsculas | `"MARIA CLARA"` |
| `caixa_baixa(cad)`<br>`tx.caixa_baixa("CAIO")` | tudo em minúsculas | `"caio"` |
| `obter_caracter(cad, i)`<br>`tx.obter_caracter("Caio", 0)` | o caractere da posição i | `'C'` |
| `extrair_subtexto(cad, ini, fim)`<br>`tx.extrair_subtexto("Portugol", 0, 4)` | trecho de ini até antes de fim | `"Port"` |
| `posicao_texto(busca, cad, ini)`<br>`tx.posicao_texto("tu", "Portugol", 0)` | onde `busca` aparece em `cad`, a partir de ini (−1 se não aparece) | 3 |
| `substituir(cad, de, para)`<br>`tx.substituir("1A-2025", "2025", "2026")` | troca todas as ocorrências | `"1A-2026"` |

Uma cadeia funciona como um vetor de caracteres: as posições começam em 0 e vão até o tamanho − 1. A diferença é que não se escreve `nome[0]` (o Portugol Studio recusa); usa-se `tx.obter_caracter(nome, 0)`.

| Posição | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| `"Caio"` | C | a | i | o |

**Exemplo 14.3 – Padronizando os nomes em maiúsculas**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		const inteiro N = 3
		cadeia nomes[N]
		cadeia procurado
		inteiro posicao

		para (inteiro i = 0; i < N; i++) {
			escreva("Nome ", i + 1, ": ")
			leia(nomes[i])
			nomes[i] = tx.caixa_alta(nomes[i])
		}

		escreva("Procurar: ")
		leia(procurado)
		procurado = tx.caixa_alta(procurado)

		posicao = -1
		para (inteiro i = 0; i < N; i++) {
			se (nomes[i] == procurado) {
				posicao = i
			}
		}

		se (posicao != -1) {
			escreva(procurado, " é o aluno ", posicao + 1, "\n")
		} senao {
			escreva(procurado, " não encontrado\n")
		}
	}
}
```

Com os nomes `maria clara`, `CAIO` e `Bia`, e a busca por `Maria Clara`:

```saida
Nome 1: maria clara
Nome 2: CAIO
Nome 3: Bia
Procurar: Maria Clara
MARIA CLARA é o aluno 1
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `nomes[i] = tx.caixa_alta(nomes[i])` | Lê o nome e, em seguida, substitui pela versão em maiúsculas. A função não altera a cadeia original: ela devolve uma cadeia nova, que precisa ser guardada. |
| `procurado = tx.caixa_alta(procurado)` | O valor procurado também é padronizado. Agora, os dois lados da comparação estão no mesmo formato. |
| `nomes[i] == procurado` | A comparação de cadeias do capítulo 6, sem a armadilha das maiúsculas. |

### Percorrendo uma cadeia caractere por caractere

Com `numero_caracteres` e `obter_caracter`, um `para` visita cada letra, exatamente como visitava cada posição de um vetor.

**Exemplo 14.4 – Iniciais de um nome**

```portugol
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia nome, iniciais
		caracter c, anterior

		escreva("Nome completo: ")
		leia(nome)

		iniciais = ""
		anterior = ' '
		para (inteiro i = 0; i < tx.numero_caracteres(nome); i++) {
			c = tx.obter_caracter(nome, i)
			se (anterior == ' ' e c != ' ') {
				iniciais = iniciais + c
			}
			anterior = c
		}

		escreva("Iniciais: ", tx.caixa_alta(iniciais), "\n")
	}
}
```

Com `ana beatriz souza`, a saída é `Iniciais: ABS`.

![Figura 14.1 – Uma cadeia é uma sequência de caracteres numerados a partir de 0, como um vetor.](figuras/cap14-cadeia-indices.svg)

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `iniciais = ""` | Uma cadeia vazia: o "zero" das cadeias, ponto de partida de um acumulador de texto. |
| `anterior = ' '` | Faz de conta que antes da primeira letra havia um espaço, para que a primeira letra conte como inicial. |
| `i < tx.numero_caracteres(nome)` | O laço vai da posição 0 até o tamanho − 1. |
| `c = tx.obter_caracter(nome, i)` | O caractere da posição atual. |
| `anterior == ' ' e c != ' '` | Uma inicial é uma letra que vem logo depois de um espaço. |
| `iniciais = iniciais + c` | Concatenação (capítulo 4): junta o caractere ao fim da cadeia. |

---

## 14.4 Biblioteca Util: sorteios e pausas

| Função | O que faz | Exemplo |
| --- | --- | --- |
| `sorteia(min, max)` | sorteia um inteiro entre min e max, incluindo os dois | `u.sorteia(1, 6)` (um dado) |
| `aguarde(ms)` | pausa o programa por ms milissegundos | `u.aguarde(1000)` (1 segundo) |
| `numero_elementos(vetor)` | tamanho de um vetor | `u.numero_elementos(notas)` |

**Exemplo 14.5 – Jogo de adivinhação com número sorteado**

O jogo do Exercício 10.7 tinha o número secreto fixo, 42. Depois da primeira partida, todo mundo já sabia a resposta.

```portugol
programa {
	inclua biblioteca Util --> u

	funcao inicio() {
		inteiro secreto, palpite, tentativas

		secreto = u.sorteia(1, 100)
		tentativas = 0

		escreva("Pensei num número de 1 a 100. Adivinhe!\n")
		faca {
			escreva("Palpite: ")
			leia(palpite)
			tentativas++

			se (palpite < secreto) {
				escreva("Mais alto\n")
			} senao se (palpite > secreto) {
				escreva("Mais baixo\n")
			}
		} enquanto (palpite != secreto)

		escreva("Acertou em ", tentativas, " tentativa(s)!\n")
	}
}
```

A cada execução, o número secreto é outro. A única mudança em relação ao capítulo 10 é a linha `secreto = u.sorteia(1, 100)`.

> **Curiosidade:** computadores não sorteiam "de verdade": eles calculam sequências de números que parecem aleatórias, a partir de uma semente (geralmente o relógio). Por isso esses números se chamam pseudoaleatórios. Para jogos e simulações, é mais que suficiente.

> **Dica:** com uma estratégia esperta (sempre chutar o meio do intervalo que sobrou: 50, depois 25 ou 75...), você acerta qualquer número de 1 a 100 em, no máximo, 7 tentativas. Essa estratégia se chama busca binária.

---

## 14.5 Biblioteca Tipos: texto em número

Às vezes um número chega como cadeia: o usuário digitou `"42"` num campo de texto, ou o número faz parte de um código como `"1A-2026"`. Para fazer contas, é preciso convertê-lo.

| Função e exemplo | O que faz | Resultado |
| --- | --- | --- |
| `cadeia_e_inteiro(cad, 10)`<br>`tp.cadeia_e_inteiro("4x", 10)` | a cadeia representa um inteiro? | `falso` |
| `cadeia_para_inteiro(cad, 10)`<br>`tp.cadeia_para_inteiro("42", 10)` | converte cadeia em inteiro | 42 |
| `cadeia_para_real(cad)`<br>`tp.cadeia_para_real("7.5")` | converte cadeia em real | 7.5 |
| `caracter_para_inteiro(c)`<br>`tp.caracter_para_inteiro('7')` | converte um dígito em número | 7 |
| `inteiro_para_cadeia(n, 10)`<br>`tp.inteiro_para_cadeia(2026, 10)` | converte inteiro em cadeia | `"2026"` |

O `10` nas funções de inteiro é a base de numeração (decimal). Com 2, a cadeia seria lida em binário.

**Exemplo 14.6 – Somando os dígitos da matrícula**

```portugol
programa {
	inclua biblioteca Texto --> tx
	inclua biblioteca Tipos --> tp

	funcao inicio() {
		cadeia matricula
		caracter c
		inteiro soma

		escreva("Matrícula: ")
		leia(matricula)

		soma = 0
		para (inteiro i = 0; i < tx.numero_caracteres(matricula); i++) {
			c = tx.obter_caracter(matricula, i)
			se (c >= '0' e c <= '9') {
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

### Teste 1 – Letra por letra (Exemplo 14.4)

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

### Teste 2 – Soma dos dígitos (Exemplo 14.6)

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
programa {
	inclua biblioteca Texto --> tx

	funcao inicio() {
		cadeia palavra
		inteiro conta

		leia(palavra)
		palavra = tx.caixa_baixa(palavra)

		conta = 0
		para (inteiro i = 0; i < tx.numero_caracteres(palavra); i++) {
			se (tx.obter_caracter(palavra, i) == 'a') {
				conta++
			}
		}

		escreva(conta, "\n")
	}
}
```

---

## Exercícios sugeridos

### Fixação

**Exercício 14.1** Diga o resultado de cada chamada (considere `mat`, `tx` e `tp` incluídos):

a) `mat.potencia(3.0, 2.0)`
b) `mat.raiz(27.0, 3.0)`
c) `mat.arredondar(7.85, 1)`
d) `tx.numero_caracteres("Portugol Studio")`
e) `tx.obter_caracter("Helena", 2)`
f) `tx.extrair_subtexto("Sistema de Notas", 11, 16)`
g) `tp.cadeia_para_inteiro("12", 10) * 2`

**Exercício 14.2** Escreva a linha de `inclua` para usar a biblioteca `Texto` com o apelido `t`. Como fica a chamada de `caixa_alta` com esse apelido?

**Exercício 14.3** Por que este trecho não muda nada? `tx.caixa_alta(turma)`. Como corrigir?

**Exercício 14.4** Quantas voltas dá o laço `para (inteiro i = 0; i < tx.numero_caracteres("1A"); i++)`? Quais caracteres ele visita?

### Aplicação

**Exercício 14.5** Faça um programa que leia o raio de um círculo e mostre a área (π × r²), arredondada para 2 casas.

**Exercício 14.6** Faça um programa que leia as três notas de um aluno e mostre a média arredondada para 1 casa decimal.

**Exercício 14.7** Faça um programa que leia uma palavra e a mostre soletrada, uma letra por linha, e depois mostre quantas letras ela tem.

**Exercício 14.8** Faça um programa que simule o lançamento de dois dados 10 vezes e mostre, para cada lançamento, os dois valores e a soma.

**Exercício 14.9** Faça um programa que leia um nome completo e mostre só o primeiro nome. Dica: encontre a posição do primeiro espaço com `tx.posicao_texto(" ", nome, 0)` e use `tx.extrair_subtexto`.

### Desafio

**Exercício 14.10** Faça um programa que leia uma frase e a mostre invertida: `Bom dia` vira `aid moB`.

**Exercício 14.11** Faça um programa que leia uma frase e conte quantas palavras ela tem (palavras separadas por um ou mais espaços).

**Exercício 14.12** A senha do Wi-Fi da escola precisa ter pelo menos 8 caracteres, pelo menos um dígito e pelo menos uma letra maiúscula. Faça um programa que leia uma senha e diga se ela é forte ou o que está faltando. Dica: para saber se um caractere é maiúsculo, compare com `'A'` e `'Z'`, como no Exemplo 14.6.

**Exercício 14.13** Faça um "sorteador de duplas": leia 6 nomes num vetor e, usando `u.sorteia`, embaralhe o vetor (para cada posição i, sorteie uma posição j de 0 a 5 e troque os dois). Depois, mostre as 3 duplas formadas por posições consecutivas.

---

## Treino olímpico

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

- Uma biblioteca é um conjunto de funções prontas. Inclua com `inclua biblioteca Nome --> apelido`, logo depois de `programa {`, e chame com `apelido.funcao(parâmetros)`.
- **Matematica**: `potencia`, `raiz`, `arredondar`, `valor_absoluto`, `maior_numero`, `menor_numero` e a constante `PI`.
- **Texto**: `numero_caracteres`, `caixa_alta`, `caixa_baixa`, `obter_caracter`, `extrair_subtexto`, `posicao_texto`, `substituir`.
- **Util**: `sorteia(min, max)` (inclui os dois extremos) e `aguarde(ms)`.
- **Tipos**: conversões como `cadeia_para_inteiro(cad, 10)`, `cadeia_para_real`, `caracter_para_inteiro`.
- As funções devolvem um valor novo; para mudar a variável, guarde o resultado nela.
- Uma cadeia se percorre como um vetor: `para (inteiro i = 0; i < tx.numero_caracteres(s); i++)` com `tx.obter_caracter(s, i)`.
