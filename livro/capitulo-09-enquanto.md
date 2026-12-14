# Capítulo 9 – A estrutura enquanto: contadores, acumuladores e flags

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Explicar por que a repetição é necessária e como a estrutura `enquanto` funciona.
2. Usar variáveis contadoras e acumuladoras, inicializando-as corretamente.
3. Controlar uma repetição por contagem, por valor sentinela e por flag (variável `logico`).
4. Acompanhar, num teste de mesa, o valor das variáveis a cada volta do laço.
5. Identificar a causa de um laço infinito e corrigi-la.

---

## Situação-problema: a média da turma inteira

Até agora, o Sistema de Notas trabalha com um aluno de cada vez. A professora Helena quer mais:

> — No fim do bimestre, preciso da média da turma. Eu digito a média de cada aluno, e o programa calcula a média geral. O problema é que o número de alunos muda: a 1A tem 35, a 1B tem 32, e às vezes chega aluno transferido.

O Caio começou a escrever, com o que já sabia:

```text
leia(media1)
leia(media2)
leia(media3)
...
leia(media35)
soma = media1 + media2 + media3 + ... + media35
```

> — Trinta e cinco variáveis e trinta e cinco `leia`? — espantou-se a Bia. — E se a turma tiver 36 alunos, tem que mudar o programa?

O que o Caio está fazendo à mão, o computador sabe fazer sozinho: repetir os mesmos comandos quantas vezes for preciso. Mas, para isso, o programa precisa saber quando parar. A professora não sabe quantos alunos virão; ela só sabe que, quando acabar, vai avisar. Neste capítulo você vai ver como o programa repete os comandos e percebe esse aviso.

---

## 9.1 Por que repetir

Repare no que se repete no programa do Caio: a cada aluno, ele lê uma média e soma ao total. São sempre os mesmos dois passos. Em vez de escrevê-los 35 vezes, vamos escrevê-los uma vez e pedir ao computador: "faça isso de novo enquanto ainda houver alunos".

Você faz isso no dia a dia sem perceber, por exemplo ao lavar a louça: "enquanto houver louça suja, pegue um prato, lave, enxágue e coloque no escorredor". Uma estrutura que repete comandos se chama laço (ou loop, em inglês), e cada execução dos comandos repetidos é uma volta (ou iteração).

O Portugol Studio tem três estruturas de repetição: `enquanto` (este capítulo), `faca ... enquanto` (capítulo 10) e `para` (capítulo 11).

---

## 9.2 enquanto (condição): teste antes de entrar

```text
enquanto (condição) {
	comandos que se repetem
}
```

Funciona assim:

1. O programa testa a condição.
2. Se for verdadeira, executa o bloco inteiro e volta ao passo 1.
3. Se for falsa, pula o bloco e continua depois dele.

```mermaid
flowchart TD
    A[Comandos antes] --> B{condição?}
    B -- verdadeiro --> C[bloco do enquanto]
    C --> B
    B -- falso --> D[Comandos depois]
```

Compare com o fluxograma do `se` (capítulo 6): a única diferença é a seta que volta do bloco para a condição. É ela que faz a repetição.

**Exemplo 9.1 – Contagem regressiva**

```portugol
programa {
	funcao inicio() {
		inteiro contador

		// inicialização: o valor de partida
		contador = 5
		// condição: testada antes de cada volta
		enquanto (contador >= 1) {
			escreva(contador, "... ")
			// atualização: aproxima o laço do fim
			contador = contador - 1
		}
		// fora do laço: executa uma vez só
		escreva("Fogo!\n")
	}
}
```

```saida
5... 4... 3... 2... 1... Fogo!
```

Os comentários marcam as três partes que todo laço controlado por uma variável tem: inicialização, condição e atualização. A atualização é a que mais se esquece. Sem a linha `contador = contador - 1`, o contador seria 5 para sempre, a condição nunca ficaria falsa e o programa não chegaria ao "Fogo!". Esqueça qualquer uma das três partes, e o laço não funciona.

> **Dica:** o `enquanto` testa antes de entrar. Se a condição já começar falsa (por exemplo, `contador = 0`), o bloco não executa nenhuma vez, e o programa vai direto para "Fogo!".

> **Antes de seguir:**
>
> 1. Quantas vezes o `escreva` de dentro do laço é executado? E o de fora?
> 2. Que mudança na condição faria o programa mostrar também o `0...` antes do "Fogo!"?

---

## 9.3 Contadores e acumuladores

Dois tipos de variável aparecem em quase todo laço:

| Tipo | O que faz | Forma típica | Valor inicial |
| --- | --- | --- | --- |
| Contador | Conta quantas vezes algo aconteceu | `quantidade = quantidade + 1` ou `quantidade++` | 0 |
| Acumulador | Soma valores que vão chegando | `soma = soma + valor` | 0 |

O contador aumenta sempre de 1 em 1. O acumulador aumenta de valor em valor. Os dois precisam começar em zero antes do laço. Lembre do capítulo 3: uma variável sem valor nem pode ser usada (o Portugol Studio recusa), e, se fosse inicializada dentro do laço, voltaria a zero a cada volta.

![Figura 9.1 – Contador e acumulador no Exemplo 9.2, volta a volta.](figuras/cap09-contador-acumulador.svg)

**Exemplo 9.2 – Notas de 5 alunos (repetição por contagem)**

```portugol
programa {
	funcao inicio() {
		inteiro alunosLidos
		real nota, soma

		alunosLidos = 0
		soma = 0.0

		enquanto (alunosLidos < 5) {
			escreva("Nota do aluno ", alunosLidos + 1, ": ")
			leia(nota)
			soma = soma + nota
			alunosLidos = alunosLidos + 1
		}

		escreva("Soma: ", soma, "\n")
		escreva("Média: ", soma / 5, "\n")
	}
}
```

Com as notas `8.0`, `6.5`, `9.0`, `7.0` e `5.5`:

```saida
Nota do aluno 1: 8.0
Nota do aluno 2: 6.5
Nota do aluno 3: 9.0
Nota do aluno 4: 7.0
Nota do aluno 5: 5.5
Soma: 36.0
Média: 7.2
```

O programa tem três partes, e vale olhar uma de cada vez. A primeira prepara as variáveis:

```portugol trecho
		inteiro alunosLidos
		real nota, soma

		alunosLidos = 0
		soma = 0.0
```

O contador `alunosLidos` e o acumulador `soma` começam em zero, fora do laço. A variável `nota` não precisa de valor inicial, porque recebe um valor do `leia` antes de ser usada.

A segunda parte é o laço. Cada volta lê uma nota e a processa:

```portugol trecho
		enquanto (alunosLidos < 5) {
			escreva("Nota do aluno ", alunosLidos + 1, ": ")
			leia(nota)
			soma = soma + nota
			alunosLidos = alunosLidos + 1
		}
```

Como `alunosLidos` começa em 0 e a condição é `< 5`, o laço dá 5 voltas, com o contador valendo 0, 1, 2, 3 e 4. O `escreva` mostra `alunosLidos + 1` porque, para quem digita, o primeiro aluno é o 1, e não o 0. A última linha do bloco é a atualização: é ela que leva o laço ao fim.

A terceira parte só executa quando o laço termina:

```portugol trecho
		escreva("Soma: ", soma, "\n")
		escreva("Média: ", soma / 5, "\n")
```

Aqui a soma já tem as cinco notas, e a média é calculada uma única vez. Se essas duas linhas estivessem dentro das chaves, o programa mostraria uma soma parcial e uma média errada a cada aluno.

> **Antes de seguir:**
>
> 1. O que muda na execução se a condição for `alunosLidos <= 5`?
> 2. Depois do laço, `soma / 5` e `soma / alunosLidos` dão o mesmo resultado. Por quê?

Este programa resolve o caso de uma turma de 5. Para 35 alunos, basta trocar o 5 (melhor ainda: usar uma constante ou ler a quantidade). Mas a professora disse que não sabe quantos alunos virão. Para isso, há outra técnica.

---

## 9.4 Sentinela e flag

### Sentinela

Um valor sentinela é um valor "impossível" que o usuário digita para avisar que acabou. Nenhuma média é negativa, então a professora pode digitar `-1` para encerrar. O programa repete enquanto o valor lido não for o sentinela.

**Exemplo 9.3 – Média da turma com sentinela**

```portugol
programa {
	funcao inicio() {
		const real FIM = -1.0
		inteiro quantidade
		real media, soma

		quantidade = 0
		soma = 0.0

		escreva("Média do aluno (-1 para encerrar): ")
		leia(media)

		enquanto (media != FIM) {
			soma = soma + media
			quantidade = quantidade + 1

			escreva("Média do aluno (-1 para encerrar): ")
			leia(media)
		}

		se (quantidade > 0) {
			escreva("Alunos: ", quantidade, "\n")
			escreva("Média da turma: ", soma / quantidade, "\n")
		} senao {
			escreva("Nenhuma média foi digitada.\n")
		}
	}
}
```

Com as médias `8.0`, `6.0`, `7.0` e depois `-1`:

```saida
Média do aluno (-1 para encerrar): 8.0
Média do aluno (-1 para encerrar): 6.0
Média do aluno (-1 para encerrar): 7.0
Média do aluno (-1 para encerrar): -1
Alunos: 3
Média da turma: 7.0
```

As declarações do começo seguem o Exemplo 9.2: `quantidade` e `soma` começam em zero. A novidade é a constante `FIM`, que dá nome ao sentinela. Quem lê `media != FIM` entende o que o `-1` significa sem precisar adivinhar. O que muda de verdade está em três pontos. O primeiro é uma leitura antes do laço:

```portugol trecho
		escreva("Média do aluno (-1 para encerrar): ")
		leia(media)
```

O `enquanto` testa a condição antes da primeira volta, então precisa de um valor já lido para comparar com `FIM`. Sem essa leitura, `media` não teria valor nenhum na hora do teste.

O segundo ponto é a ordem dos comandos dentro do laço:

```portugol trecho
		enquanto (media != FIM) {
			soma = soma + media
			quantidade = quantidade + 1

			escreva("Média do aluno (-1 para encerrar): ")
			leia(media)
		}
```

Primeiro o programa processa o valor que já foi lido; só depois lê o próximo. Esse segundo `leia`, no fim do bloco, é a atualização deste laço: ele traz o valor que será testado na próxima volta. Quando a professora digita `-1`, a condição fica falsa antes que o valor chegue à soma.

O terceiro ponto vem depois do laço:

```portugol trecho
		se (quantidade > 0) {
			escreva("Alunos: ", quantidade, "\n")
			escreva("Média da turma: ", soma / quantidade, "\n")
		} senao {
			escreva("Nenhuma média foi digitada.\n")
		}
```

Se a professora digitar `-1` logo de cara, o laço não dá nenhuma volta e `quantidade` continua 0. O `se` impede a divisão por zero e mostra um aviso no lugar da média.

> **Atenção:** o sentinela não pode entrar na soma nem na contagem. Por isso o padrão é "ler antes do laço; dentro do laço, primeiro processar, depois ler o próximo". Se você inverter a ordem (ler e somar logo em seguida), o `-1` acaba somado. O Teste 2 mostra isso.

> **Antes de seguir:**
>
> 1. O que acontece se você apagar o `leia(media)` de dentro do laço e digitar `8.0` na primeira leitura?
> 2. Por que `0` seria um sentinela ruim para este programa?

### Flag

Uma flag (bandeira) é uma variável `logico` que guarda se algo já aconteceu. Ela começa com um valor e "vira" quando o evento acontece. Pode ser usada na condição do laço.

**Exemplo 9.4 – O radar da avenida**

O radar da avenida da escola registra a velocidade dos carros. O limite é 60 km/h. O programa lê as velocidades (até o sentinela `0`), conta quantos carros foram multados e avisa se algum passou acima de 100 km/h (infração gravíssima).

```portugol
programa {
	funcao inicio() {
		const inteiro LIMITE = 60
		const inteiro GRAVISSIMA = 100
		inteiro velocidade, carros, multados
		logico houveGravissima

		carros = 0
		multados = 0
		houveGravissima = falso

		leia(velocidade)
		enquanto (velocidade != 0) {
			carros++
			se (velocidade > LIMITE) {
				multados++
			}
			se (velocidade > GRAVISSIMA) {
				houveGravissima = verdadeiro
			}
			leia(velocidade)
		}

		escreva("Carros: ", carros, "\n")
		escreva("Multados: ", multados, "\n")
		se (houveGravissima) {
			escreva("Atenção: houve infração gravíssima!\n")
		}
	}
}
```

Com as velocidades `45`, `72`, `58`, `110`, `61` e `0`:

```saida
Carros: 5
Multados: 3
Atenção: houve infração gravíssima!
```

As constantes `LIMITE` e `GRAVISSIMA` dão nome aos números da lei de trânsito. Depois delas vem a preparação:

```portugol trecho
		carros = 0
		multados = 0
		houveGravissima = falso
```

São dois contadores e uma flag. Os contadores começam em zero, como sempre. A flag começa "abaixada", com `falso`, porque até aqui nenhum carro passou acima de 100 km/h.

O laço segue o padrão do sentinela, agora com `0` como aviso de fim, já que nenhum carro passa pelo radar parado:

```portugol trecho
		leia(velocidade)
		enquanto (velocidade != 0) {
			carros++
			se (velocidade > LIMITE) {
				multados++
			}
			se (velocidade > GRAVISSIMA) {
				houveGravissima = verdadeiro
			}
			leia(velocidade)
		}
```

Cada volta faz três coisas com a velocidade lida. O `carros++` conta todos os carros. O primeiro `se` é um contador condicional: só conta quem passou do limite. O segundo `se` levanta a flag. Repare que nenhuma linha volta a flag para `falso`. Depois de levantada, ela fica assim até o fim, mesmo que os carros seguintes sejam lentos.

Por fim, a saída:

```portugol trecho
		escreva("Carros: ", carros, "\n")
		escreva("Multados: ", multados, "\n")
		se (houveGravissima) {
			escreva("Atenção: houve infração gravíssima!\n")
		}
```

Depois do laço, a flag responde à pergunta "aconteceu pelo menos uma vez?". Como ela já é `logico`, a condição é só `houveGravissima`, sem `== verdadeiro`.

> **Antes de seguir:**
>
> 1. Um carro a 110 km/h entra em qual contador: `carros`, `multados` ou nos dois? E o que acontece com a flag?
> 2. Suponha que o segundo `se` ganhasse um `senao` com `houveGravissima = falso`. Com as velocidades do exemplo, o aviso de infração gravíssima apareceria?

Uma flag também pode controlar o laço. Por exemplo, para procurar o primeiro carro acima de 100 km/h e parar ali:

```portugol
programa {
	funcao inicio() {
		inteiro velocidade, posicao
		logico achou

		achou = falso
		posicao = 0

		enquanto (nao achou) {
			leia(velocidade)
			posicao++
			se (velocidade > 100) {
				achou = verdadeiro
			}
		}

		escreva("O carro número ", posicao, " passou acima de 100 km/h.\n")
	}
}
```

Com `80`, `95`, `120`, o programa para na terceira leitura e mostra `O carro número 3 passou acima de 100 km/h.` A condição `nao achou` lê-se "enquanto não achou".

> **Curiosidade:** o nome "flag" vem das bandeirinhas das caixas de correio americanas: o carteiro levanta a bandeira quando deixa uma carta, e o morador sabe, de longe, que algo aconteceu.

---

## 9.5 Laço infinito: como acontece e como sair

Um laço infinito é um laço cuja condição nunca fica falsa. O programa fica preso, repetindo para sempre. As causas mais comuns:

| Causa | Exemplo | Por quê |
| --- | --- | --- |
| Esqueceu a atualização | `enquanto (i <= 10) { escreva(i) }` | `i` nunca muda. |
| Atualização no sentido errado | `enquanto (i <= 10) { i-- }` | `i` se afasta de 10 em vez de se aproximar. |
| Esqueceu de ler o próximo valor | sentinela sem o `leia` no fim do bloco | o valor testado é sempre o primeiro. |
| Atualização fora das chaves | `enquanto (i <= 3)` sem chaves, com `i++` na linha de baixo | só o primeiro comando é repetido (capítulo 6). |
| Condição que nunca pode ser falsa | `enquanto (x > 0 ou x <= 0)` | todo número cumpre uma das partes. |

**Como sair:** no Portugol Studio, clique no botão Parar (o quadrado vermelho, ao lado do botão de executar). Depois, encontre a causa com um teste de mesa: escreva o valor da variável da condição a cada volta e veja se ela está, de fato, caminhando para tornar a condição falsa.

> **Dica:** antes de executar um laço novo, pergunte-se: "o que, dentro deste bloco, faz a condição ficar falsa um dia?". Se você não souber apontar a linha, o laço provavelmente é infinito.

---

## Testes de mesa

Em laços, o teste de mesa ganha uma coluna para a volta e mostra o valor das variáveis ao final de cada volta.

### Teste 1 – Acumulador volta a volta (Exemplo 9.3)

Entradas: `8.0`, `6.0`, `7.0`, `-1`.

| Passo | Volta | Comando | media | media != -1? | soma | quantidade |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | – | inicialização | | | 0.0 | 0 |
| 2 | – | `leia(media)` antes do laço | 8.0 | | 0.0 | 0 |
| 3 | 1 | teste da condição | 8.0 | V | 0.0 | 0 |
| 4 | 1 | `soma = soma + media`; `quantidade++` | 8.0 | | 8.0 | 1 |
| 5 | 1 | `leia(media)` no fim do bloco | 6.0 | | 8.0 | 1 |
| 6 | 2 | teste da condição | 6.0 | V | 8.0 | 1 |
| 7 | 2 | soma e conta | 6.0 | | 14.0 | 2 |
| 8 | 2 | `leia(media)` | 7.0 | | 14.0 | 2 |
| 9 | 3 | teste da condição | 7.0 | V | 14.0 | 2 |
| 10 | 3 | soma e conta | 7.0 | | 21.0 | 3 |
| 11 | 3 | `leia(media)` | -1.0 | | 21.0 | 3 |
| 12 | – | teste da condição | -1.0 | F: sai do laço | 21.0 | 3 |
| 13 | – | `soma / quantidade` | | | 21.0 | 3 |

Saída: `Alunos: 3` e `Média da turma: 7.0`. Repare que o `-1` foi lido no passo 11, mas nunca foi somado: a condição foi testada antes.

### Teste 2 – A versão do Caio, que soma o sentinela

O Caio achou estranho ter dois `leia` e "simplificou":

```portugol
programa {
	funcao inicio() {
		inteiro quantidade = 0
		real media = 0.0
		real soma = 0.0

		enquanto (media != -1) {
			leia(media)
			soma = soma + media
			quantidade++
		}

		escreva("Média da turma: ", soma / quantidade, "\n")
	}
}
```

Com as mesmas entradas:

| Passo | Volta | media (lida) | media != -1? | soma | quantidade |
| --- | --- | --- | --- | --- | --- |
| 1 | – | 0.0 (inicial) | V | 0.0 | 0 |
| 2 | 1 | 8.0 | | 8.0 | 1 |
| 3 | 2 | 6.0 | | 14.0 | 2 |
| 4 | 3 | 7.0 | | 21.0 | 3 |
| 5 | 4 | -1.0 | | 20.0 | 4 |
| 6 | – | -1.0 | F: sai | 20.0 | 4 |

Saída: `Média da turma: 5.0`. Errado! O `-1` foi somado e contado como se fosse um aluno. O teste de mesa mostra exatamente onde: na volta 4, o valor é lido e processado antes de a condição ter a chance de barrá-lo.

### Teste 3 – O laço que nunca termina

```portugol infinito
programa {
	funcao inicio() {
		inteiro i = 1
		inteiro soma = 0

		enquanto (i <= 3) {
			soma = soma + i
		}
		i++

		escreva(soma, "\n")
	}
}
```

| Passo | Volta | i | i <= 3? | soma |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | V | 1 |
| 2 | 2 | 1 | V | 2 |
| 3 | 3 | 1 | V | 3 |
| 4 | 4 | 1 | V | 4 |
| ... | ... | 1 | V | ... |

A coluna `i` nunca muda. O `i++` está fora das chaves, depois do laço, e nunca chega a ser executado. A correção é mover o `i++` para dentro do bloco; aí o laço dá 3 voltas e a soma é 6.

---

## Erros comuns

**1. Não inicializar o contador ou o acumulador.**
O Portugol Studio recusa com "A variável não foi inicializada".
**Como corrigir:** `contador = 0` e `soma = 0` antes do laço.

**2. Inicializar dentro do laço.**
`soma = 0` dentro do bloco zera a soma a cada volta; no final, ela tem só o último valor.
**Como corrigir:** a inicialização fica fora e antes do laço.

**3. Esquecer a atualização.**
A variável da condição nunca muda, e o laço é infinito (seção 9.5).
**Como corrigir:** aponte a linha que faz a condição ficar falsa.

**4. Somar o sentinela.**
Ler e processar no mesmo passo, como no Teste 2.
**Como corrigir:** leia antes do laço; dentro dele, processe e depois leia o próximo.

**5. Dividir pela quantidade sem verificar se é zero.**
Se o usuário digitar o sentinela logo de cara, `soma / quantidade` é uma divisão por zero (erro de execução, capítulo 4).
**Como corrigir:** `se (quantidade > 0)` antes de dividir.

**6. Errar o número de voltas por um.**
`enquanto (i <= 5)` começando em 0 dá 6 voltas (0, 1, 2, 3, 4, 5).
**Como corrigir:** faça o teste de mesa da primeira e da última volta. Começando em 0, use `< 5`; começando em 1, use `<= 5`.

**7. Ponto e vírgula depois da condição.**
`enquanto (i <= 5);` não é aceito pelo Portugol Studio.
**Como corrigir:** apague o `;`.

**8. Esquecer as chaves.**
Só o primeiro comando é repetido, e a atualização fica de fora (Teste 3, com o mesmo efeito).
**Como corrigir:** use sempre chaves.

**9. Escolher um sentinela que pode ser um valor válido.**
Usar `0` como fim numa lista de notas: um aluno que tirou 0 encerra a digitação.
**Como corrigir:** escolha um valor impossível (`-1` para notas) e avise o usuário na mensagem.

---

## Para pensar

Sem executar, descubra o que o programa abaixo mostra. Depois, descubra o que ele calcula, em português.

```portugol
programa {
	funcao inicio() {
		inteiro n, resultado

		n = 4
		resultado = 1

		enquanto (n > 1) {
			resultado = resultado * n
			n--
		}

		escreva(resultado, "\n")
	}
}
```

---

## Exercícios sugeridos

### Fixação

**Exercício 9.1** Quantas vezes o bloco de cada laço é executado? Considere que o bloco tem só `i++` (ou `i--`, no item d).

a) `i = 0` e `enquanto (i < 10)`
b) `i = 1` e `enquanto (i <= 10)`
c) `i = 10` e `enquanto (i < 10)`
d) `i = 10` e `enquanto (i > 0)`, com `i--`

**Exercício 9.2** Diga se cada variável é contador, acumulador ou flag:

a) `totalPago = totalPago + preco`
b) `aprovados++`
c) `encontrou = verdadeiro`
d) `pontos = pontos + 3`
e) `voltas = voltas + 1`

**Exercício 9.3** Faça o teste de mesa e diga a saída:

```portugol
programa {
	funcao inicio() {
		inteiro x = 1
		enquanto (x < 50) {
			escreva(x, " ")
			x = x * 3
		}
		escreva("\n")
	}
}
```

**Exercício 9.4** O programa abaixo deveria mostrar os números de 1 a 5, mas nunca termina. Encontre o erro sem executar.

```portugol infinito
programa {
	funcao inicio() {
		inteiro i = 1
		enquanto (i <= 5) {
			escreva(i, "\n")
			i = i - 1
		}
	}
}
```

### Aplicação

**Exercício 9.5** Faça um programa que mostre a tabuada de um número lido do teclado, de 1 a 10, no formato `7 x 3 = 21`.

**Exercício 9.6** Faça um programa que leia números inteiros até o usuário digitar `0` e mostre quantos eram pares e quantos eram ímpares (o 0 não conta).

**Exercício 9.7** A cantina quer fechar o caixa do dia. Faça um programa que leia o valor de cada venda (sentinela: `0`) e mostre o total vendido, o número de vendas e o valor médio por venda.

**Exercício 9.8** Faça um programa que leia as médias dos alunos (sentinela: `-1`) e mostre quantos foram aprovados (média ≥ 7), quantos ficaram em recuperação (≥ 5 e < 7) e quantos foram reprovados.

**Exercício 9.9** Faça um programa que leia um número inteiro positivo N e mostre a soma de todos os números de 1 a N. Para N = 100, o resultado é 5050.

### Desafio

**Exercício 9.10** Faça um programa que leia as notas de uma prova (sentinela: `-1`) e mostre a maior nota digitada. Dica: guarde a primeira nota como "maior até agora" e compare as seguintes com ela, como no Exercício 6.10.

**Exercício 9.11** Uma aplicação rende 1% ao mês. Faça um programa que leia o valor inicial e o valor desejado e mostre quantos meses são necessários para atingir o valor desejado. Para R$ 1000.00 e R$ 1100.00, a resposta é 10 meses.

**Exercício 9.12** A professora quer saber se a turma inteira passou. Faça um programa que leia as médias (sentinela: `-1`) e, no final, mostre `Todos aprovados` ou `Há alunos abaixo da média`. Use uma flag. Depois, explique por que não dá para sair do laço assim que aparecer a primeira média baixa sem mudar a condição.

**Exercício 9.13** Faça um programa que leia um número inteiro positivo e mostre seus dígitos de trás para frente, um por linha. Para 3071, a saída é 1, 7, 0, 3. Dica: `n % 10` é o último dígito, e `n / 10` remove o último dígito (capítulo 4).

---

## Treino olímpico

### Problema 1 – Soma até o zero

A tesouraria do grêmio anota as entradas e saídas de dinheiro da festa: valores positivos para o que entrou, negativos para o que saiu. A anotação termina com um zero.

- **Tarefa:** calcular o saldo final da festa.
- **Entrada:** uma sequência de linhas, cada uma com um inteiro V. A última linha contém 0, que indica o fim e não faz parte dos valores.
- **Saída:** uma linha com a soma dos valores.
- **Restrições:** −1000 ≤ V ≤ 1000; no máximo 1000 valores antes do zero.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `50`<br>`30`<br>`-20`<br>`0` | `60` |
| 2 | `-15`<br>`-5`<br>`0` | `-20` |
| 3 | `0` | `0` |

### Problema 2 – Sequência de Collatz

Na aula de Matemática, a professora mostrou uma brincadeira: escolha um número inteiro positivo N. Se ele for par, divida por 2; se for ímpar, multiplique por 3 e some 1. Repita com o novo número. Ninguém conseguiu provar, até hoje, que a sequência sempre chega a 1, mas nunca se encontrou um número que não chegasse.

- **Tarefa:** contar quantos passos são necessários para chegar a 1.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha com o número de passos.
- **Restrições:** 1 ≤ N ≤ 10000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `6` | `8` |
| 2 | `1` | `0` |
| 3 | `7` | `16` |

> **Dica:** para N = 6, a sequência é 6, 3, 10, 5, 16, 8, 4, 2, 1. São 8 setas, ou seja, 8 passos.

### Problema 3 – Dígitos

O sistema de matrículas precisa conferir os números de identificação. Uma das conferências usa a quantidade de dígitos e a soma dos dígitos do número.

- **Tarefa:** dada um número inteiro não negativo, dizer quantos dígitos ele tem e qual é a soma deles.
- **Entrada:** uma linha com o inteiro N.
- **Saída:** uma linha com dois inteiros separados por um espaço: a quantidade de dígitos e a soma dos dígitos.
- **Restrições:** 0 ≤ N ≤ 1000000000.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `1234` | `4 10` |
| 2 | `9` | `1 9` |
| 3 | `0` | `1 0` |
| 4 | `1000000000` | `10 1` |

---

## Resumo do capítulo

- Um laço repete comandos. O `enquanto` testa a condição antes de cada volta: se ela começar falsa, o bloco não executa nenhuma vez.
- Todo laço controlado por variável tem inicialização, condição e atualização.
- **Contador**: `c = c + 1`. **Acumulador**: `s = s + valor`. Os dois começam em zero, antes do laço.
- **Sentinela**: um valor impossível que indica o fim. Padrão: ler antes do laço; dentro, processar e depois ler o próximo.
- **Flag**: uma variável `logico` que registra se algo já aconteceu. Pode ser testada depois do laço ou usada na condição (`enquanto (nao achou)`).
- **Laço infinito** acontece quando a condição nunca fica falsa. Para sair, use o botão Parar; para corrigir, encontre a linha que deveria mudar a condição.
- No teste de mesa de um laço, acompanhe as variáveis volta a volta.
