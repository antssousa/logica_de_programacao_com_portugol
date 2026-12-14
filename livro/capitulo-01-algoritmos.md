# Capítulo 1 – Algoritmos e pensamento computacional

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Definir o que é um algoritmo, reconhecer algoritmos em situações do dia a dia e identificar a entrada, o processamento e a saída de um problema.
2. Aplicar as quatro práticas do pensamento computacional (decomposição, reconhecimento de padrões, abstração e elaboração de algoritmos) a um problema simples.
3. Escrever um mesmo algoritmo em descrição narrativa, em pseudocódigo e em fluxograma, incluindo uma decisão simples.
4. Conferir um algoritmo com um teste de mesa, escolhendo valores para cada caminho e para as fronteiras.
5. Explicar a diferença entre um algoritmo e um programa, diferenciar linguagens de baixo e de alto nível e dizer o que fazem a compilação e a interpretação.

---

## Situação-problema: "Como se calcula a média?"

Primeira aula de Algoritmos e Lógica de Programação na turma 1A. A professora Helena entra na sala, escreve no quadro "MÉDIA DO BIMESTRE" e lança o desafio:

> — Vocês vão me ensinar a calcular a média do bimestre. Mas tem uma regra: imaginem que eu sou uma pessoa que nunca fez isso na vida. Eu só faço exatamente o que vocês mandarem, nada a mais, nada a menos.

O Caio levanta a mão na hora:

> — Fácil, professora. É só fazer a média.

A professora fica parada, olhando para ele.

> — E como eu "faço a média"? Eu disse que nunca fiz isso.

A Bia pensa um pouco e arrisca:

> — Primeiro a senhora pega as três notas. Depois soma as três. Depois divide o resultado por 3. O número que sair é a média.

> — Agora sim — responde a professora. — Mas onde eu "pego" as notas? E o que eu faço com a média depois que calcular?

A turma percebe que explicar algo "óbvio" para alguém que segue instruções ao pé da letra é mais difícil do que parece. E é exatamente isso que um computador faz: segue instruções ao pé da letra, sem adivinhar nada.

Neste capítulo você vai aprender a escrever essas instruções de um jeito claro, completo e sem ambiguidade. No fim, você vai ter o primeiro "rascunho" do Sistema de Notas da Turma 1A, que a Bia vai transformar em programa ao longo do livro.

---

## 1.1 O que é um algoritmo

Você usa algoritmos o tempo todo, mesmo sem saber o nome.

- A receita de bolo diz quais ingredientes usar e em que ordem misturar.
- A rota de casa até a escola diz em qual rua virar e em qual ponto descer do ônibus.
- A fila da cantina tem uma regra: entra no fim, espera a vez, pede, paga e sai.

Nos três casos há uma sequência de passos que, seguida na ordem certa, leva a um resultado.

> **Definição:** um algoritmo é uma sequência finita de passos, bem definidos e em uma ordem determinada, que resolve um problema ou realiza uma tarefa.

Veja o que cada característica quer dizer:

| Característica | O que significa | Exemplo do que não pode |
| --- | --- | --- |
| Finito | Para qualquer entrada válida, a execução termina depois de um número finito de passos. | "Mexa a massa para sempre." |
| Bem definido | Cada passo tem um único jeito de ser entendido. | "Coloque um pouco de sal." Quanto é "um pouco"? |
| Ordem determinada | Os passos têm sequência. | Colocar o bolo no forno antes de misturar a massa. |
| Tem entrada | Recebe zero ou mais dados para trabalhar. | — |
| Tem saída | Produz pelo menos um resultado. | Um algoritmo que calcula a média e não entrega o valor a ninguém. |

Repare no "zero ou mais": um algoritmo pode não receber nenhum dado de fora. Um algoritmo que calcula quantos segundos tem um dia (24 × 60 × 60) já tem tudo de que precisa e mesmo assim produz um resultado.

> **Curiosidade:** a palavra "algoritmo" vem do nome do matemático persa al-Khwarizmi, que viveu no século IX e escreveu livros sobre como fazer contas passo a passo. Do nome dele também vem a palavra "algarismo".

### Algoritmos do cotidiano e do computador

Quando você explica algo a um amigo, ele preenche as lacunas sozinho. Se você disser "passa no mercado e compra pão", ele sabe que precisa levar dinheiro, andar até lá e voltar. O computador não sabe nada disso. Um algoritmo computacional precisa dizer tudo, porque o computador:

- não adivinha o que você quis dizer;
- não pula passos "óbvios";
- faz exatamente o que está escrito, mesmo que esteja errado.

Por isso, para programar você precisa aprender a pensar com precisão.

---

## 1.2 Pensamento computacional

Antes de escrever qualquer algoritmo, você precisa entender o problema. O pensamento computacional reúne quatro práticas que ajudam a organizar esse raciocínio. Pense nelas como o que você faz quando arruma o quarto para uma visita.

| Prática | O que é | No quarto bagunçado | Na média do bimestre |
| --- | --- | --- | --- |
| Decomposição | Quebrar um problema grande em partes menores. | Arrumar a cama, guardar a roupa, varrer o chão. | Obter as notas, somar, dividir, mostrar o resultado. |
| Reconhecimento de padrões | Perceber o que se repete ou se parece com algo que você já resolveu. | Toda camiseta é dobrada e guardada do mesmo jeito; toda calça também. | Cada nota entra na soma do mesmo jeito, seja de qual prova for (aqui, todas as provas têm o mesmo peso). |
| Abstração | Manter os detalhes que mudam o resultado e deixar de lado os que não mudam. | A cor da camiseta não muda o jeito de guardá-la. | A matéria e o nome da prova não mudam a conta; o valor de cada nota muda. |
| Elaboração do algoritmo | Escrever os passos na ordem certa. | 1. Arrumar a cama. 2. Guardar a roupa. 3. Varrer. | 1. Obter as notas. 2. Somar. 3. Dividir por 3. 4. Mostrar. |

As quatro práticas não formam uma receita com ordem fixa. É comum começar a escrever o algoritmo, perceber um padrão novo e voltar para dividir o problema de outro jeito. O que importa é usar as quatro.

> **Dica:** se um problema parece grande demais, a primeira pergunta é sempre: "em que partes menores eu consigo quebrar isso?". Essa é a decomposição, e ela vai acompanhar você no livro inteiro.

Experimente com outra tarefa do dia a dia, como arrumar a mochila para a aula de amanhã. Em que partes ela se divide? O que se repete? Que detalhes não mudam nada e podem ser deixados de lado? Em que ordem os passos precisam acontecer?

---

## 1.3 Entrada, processamento e saída

Um jeito útil de analisar um problema é separá-lo em três partes. Pense em um liquidificador:

```mermaid
flowchart LR
    A["ENTRADA<br/>frutas, leite, açúcar"] --> B["PROCESSAMENTO<br/>bater"] --> C["SAÍDA<br/>vitamina"]
```

- **Entrada:** os dados que o algoritmo recebe para trabalhar.
- **Processamento:** o que é feito com esses dados (contas, comparações, transformações).
- **Saída:** o resultado que o algoritmo entrega. Saída não é só mostrar na tela: o resultado pode ser escrito no boletim, guardado num arquivo ou passado para outra parte de um sistema.

No problema da professora Helena:

| Parte | Média do bimestre |
| --- | --- |
| Entrada | As três notas do bimestre (por exemplo, 6.5, 8.0 e 9.5) |
| Processamento | Somar as três notas e dividir a soma por 3 |
| Saída | A média (8.0) |

Neste livro, os números com parte decimal aparecem com ponto (6.5, e não 6,5), também no texto e nas tabelas. É assim que eles são escritos nos programas, e vale se acostumar desde já.

Repare que a Bia, na situação-problema, esqueceu de dizer de onde vinham as notas (entrada) e o que fazer com a média (saída). A professora cobrou justamente essas duas partes.

> **Atenção:** nos exemplos deste capítulo, as partes aparecem sempre nessa ordem: os dados entram, são processados e o resultado sai. Em algoritmos maiores, elas podem se alternar: o programa lê um dado, faz uma conta, mostra algo, lê outro dado. O que nunca muda é que um dado precisa existir antes de ser usado.

---

## 1.4 Descrição narrativa e pseudocódigo

Um mesmo algoritmo pode ser escrito de várias formas. Nesta seção você vai ver duas formas em texto. Na próxima, uma forma em desenho.

### Descrição narrativa

É o algoritmo escrito em português comum, em frases ou passos numerados.

**Exemplo 1 – Média do bimestre (descrição narrativa)**

1. Pegar a primeira nota no diário.
2. Pegar a segunda nota no diário.
3. Pegar a terceira nota no diário.
4. Somar as três notas.
5. Dividir a soma por 3.
6. Escrever o resultado no boletim como a média.

**Vantagem:** qualquer pessoa entende.
**Desvantagem:** o português permite ambiguidade. Frases como "some algumas notas", "coloque um pouco" ou "repita até ficar bom" deixam quem executa sem saber exatamente o que fazer, e não servem para um computador.

### Pseudocódigo

É um meio-termo entre o português e uma linguagem de programação. Usa palavras em português, mas com regras fixas: cada linha faz uma única coisa, e damos nomes aos dados.

**Exemplo 2 – Média do bimestre (pseudocódigo)**

```text
algoritmo MediaDoBimestre
inicio
    leia nota1
    leia nota2
    leia nota3
    soma  <- nota1 + nota2 + nota3
    media <- soma / 3
    escreva media
fim
```

Como ler:

- `leia nota1` significa "receba um valor e guarde com o nome `nota1`".
- `soma <- nota1 + nota2 + nota3` significa "calcule `nota1 + nota2 + nota3` e guarde o resultado com o nome `soma`". A seta `<-` se lê "recebe".
- `escreva media` significa "mostre o valor guardado em `media`".

Cada nome, como `nota1` ou `soma`, identifica um valor guardado que pode ser consultado e trocado durante a execução. Um nome com o seu valor é uma variável, assunto do capítulo 3.

A seta `<-` não é o igual da matemática. Primeiro se calcula o lado direito com os valores atuais; depois o resultado vai para a variável da esquerda, e o valor antigo dela se perde. Por isso `a <- a + 1` faz sentido: se `a` vale 4, o lado direito dá 5, e `a` passa a valer 5.

Não existe uma forma única e oficial de escrever pseudocódigo: cada livro adota a sua. A deste livro está no quadro abaixo.

| Notação | O que significa |
| --- | --- |
| `algoritmo Nome` | Dá nome ao algoritmo. |
| `inicio` e `fim` | Marcam onde os passos começam e terminam. |
| `leia nota1` | Recebe um dado e o guarda em `nota1`. |
| `soma <- nota1 + nota2` | Calcula o lado direito e guarda o resultado em `soma`. |
| `escreva media` | Mostra o valor de `media`. |
| `escreva a, b` | Mostra o valor de `a` e depois o de `b`. |
| `>=` e `<=` | Maior ou igual e menor ou igual (nos desenhos, ≥ e ≤). |
| `=` numa condição | Pergunta se dois valores são iguais. |
| `se ... entao ... fimse` | Executa os passos de dentro só se a condição for verdadeira. |

O `se` é o único que ainda não apareceu. Veja um exemplo:

```text
se media >= 7 entao
    escreva "Aprovada"
fimse
```

Se a média for 7 ou mais, a mensagem é mostrada; se não for, o passo de dentro é pulado. Nos desenhos, a seta `<-` também pode aparecer como ←; as duas formas querem dizer a mesma coisa.

> **Dica:** os nomes `nota1`, `soma` e `media` não têm acento nem espaço. No Portugol Studio isso é regra: um nome só pode ter letras sem acento, algarismos e o sublinhado (`_`), e não pode começar por algarismo. Vale criar o hábito desde já.

A partir do capítulo 2, você vai escrever no Portugol Studio, que tem regras parecidas com as deste quadro e um programa que confere se você escreveu certo.

---

## 1.5 Fluxogramas

O fluxograma é o algoritmo desenhado. Cada tipo de passo tem um símbolo, e setas mostram a ordem.

| Símbolo | Nome | Para que serve |
| --- | --- | --- |
| Retângulo de cantos arredondados (oval) | Terminal | Marca o início e o fim |
| Paralelogramo | Entrada/Saída | Ler um dado ou mostrar um resultado |
| Retângulo | Processamento | Fazer uma conta ou guardar um valor |
| Losango | Decisão | Fazer uma pergunta de sim ou não |
| Seta | Fluxo | Indica qual é o próximo passo |

![Figura 1.1 – Os cinco símbolos do fluxograma.](figuras/cap01-simbolos-fluxograma.svg)

**Exemplo 3 – Média do bimestre (fluxograma)**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler nota1, nota2, nota3/]
    B --> C["soma <- nota1 + nota2 + nota3"]
    C --> D["media <- soma / 3"]
    D --> E[/Mostrar media/]
    E --> F([Fim])
```

Para ler um fluxograma, coloque o dedo no Início e siga as setas. Cada símbolo por onde o dedo passa é um passo executado.

### Um fluxograma com decisão

O losango faz o caminho se dividir em dois. Você vai estudar decisões a fundo no capítulo 6. Por enquanto, basta saber ler.

**Exemplo 4 – Situação da Bia (fluxograma com decisão)**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler media/]
    B --> C{media >= 7?}
    C -- Sim --> D[/Mostrar 'Aprovada'/]
    C -- Não --> E[/Mostrar 'Em recuperação'/]
    D --> F([Fim])
    E --> F
```

Se a média for 8.0, o dedo vai do losango para a seta Sim. Se for 5.5, vai para a seta Não. Só um dos dois caminhos é percorrido em cada execução.

> **Atenção:** neste livro, todo fluxograma tem um único Início e um único Fim, e todo caminho precisa chegar ao Fim. Se algum caminho "fica pendurado", o fluxograma está incompleto. Um desenho bem formado, porém, não garante que o algoritmo termina: quando você estudar repetições, vai ver fluxogramas em que existe um caminho até o Fim, mas a execução fica girando sem nunca chegar a ele.

---

## 1.6 Teste de mesa de um fluxograma

Como saber se um algoritmo está certo antes de transformá-lo em programa? Fazendo um teste de mesa: você finge ser o computador e executa cada passo com lápis e papel, anotando o valor de cada nome em uma tabela.

Com um fluxograma, o teste de mesa fica assim:

1. Escolha valores de entrada que você consegue conferir de cabeça (por exemplo, notas cuja média você já sabe).
2. Monte uma tabela com uma coluna para o passo, uma para o símbolo do fluxograma, uma para cada nome usado (`nota1`, `soma`, `media`...) e uma para a saída.
3. Coloque o dedo no Início e siga as setas. A cada símbolo, escreva uma nova linha na tabela.
4. Num retângulo, calcule o valor e anote na coluna do nome que recebe o resultado.
5. Num losango, responda à pergunta com os valores que estão na tabela naquele momento e siga a seta Sim ou Não.
6. Num paralelogramo de saída, anote na coluna "Saída" o que seria mostrado.
7. Ao chegar ao Fim, compare a saída com o resultado que você esperava.

As tabelas deste livro seguem sempre as mesmas regras:

- cada linha mostra os valores depois que o passo daquela linha foi executado;
- uma célula vazia quer dizer que o nome ainda não recebeu valor;
- um valor que não mudou é repetido nas linhas seguintes, até o Fim;
- a coluna "Saída" mostra só o que aparece naquele passo.

> **Atenção:** um nome guarda sempre o último valor que recebeu. Quando um passo usa `soma`, use o valor da linha anterior da tabela, que é o mais recente.

Veja o roteiro aplicado ao fluxograma da média (Exemplo 3), com as notas da Bia: 6.5, 8.0 e 9.5. O resultado esperado é 8.0.

**Exemplo 5 – Teste de mesa do fluxograma da média**

| Passo | Símbolo | nota1 | nota2 | nota3 | soma | media | Saída |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Início | | | | | | |
| 2 | Ler notas | 6.5 | 8.0 | 9.5 | | | |
| 3 | `soma <- ...` | 6.5 | 8.0 | 9.5 | 24.0 | | |
| 4 | `media <- ...` | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | |
| 5 | Mostrar media | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | 8.0 |
| 6 | Fim | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | |

A saída foi 8.0, igual ao esperado. O pseudocódigo do Exemplo 2 chega ao mesmo resultado, mas a tabela dele seria um pouco diferente: teria três linhas de leitura, uma para cada `leia`, como no Teste 2 da seção Testes de mesa.

**Prática guiada – Ingressos da festa junina**

A turma 1A vai vender ingressos para a festa junina a 5.00 cada um. O algoritmo recebe a quantidade de ingressos vendidos e mostra o total arrecadado. Faça cada parte no caderno antes de passar para a próxima.

a) Complete a análise do problema.

| Parte | Ingressos da festa junina |
| --- | --- |
| Entrada | ? |
| Processamento | Multiplicar a quantidade por 5.00 |
| Saída | ? |

b) Complete as lacunas do pseudocódigo.

```text
algoritmo Ingressos
inicio
    leia quantidade
    total <- ____ * 5.00
    escreva ____
fim
```

c) Antes de fazer o teste de mesa, preveja: com 4 ingressos vendidos, que valor deve sair? Depois complete a tabela.

| Passo | Instrução | quantidade | total | Saída |
| --- | --- | --- | --- | --- |
| 1 | `leia quantidade` | 4 | | |
| 2 | `total <- ...` | ? | ? | |
| 3 | `escreva ...` | ? | ? | ? |

Confira: 4 ingressos de 5.00 dão 20.00, uma conta que você faz de cabeça. Se a sua tabela mostrou outro valor, volte à primeira linha em que um número ficou diferente do que você esperava.

d) Agora sem lacunas: a festa passou a ter dois preços, 5.00 para estudantes e 8.00 para visitantes. Escreva o algoritmo que recebe as duas quantidades e mostra o total arrecadado, e faça o teste de mesa com 4 estudantes e 2 visitantes.

---

## 1.7 Do algoritmo ao programa

O computador não entende português, nem pseudocódigo, nem fluxograma. Lá dentro, tudo vira 0 e 1 (a chamada linguagem de máquina). Escrever programas inteiros em 0 e 1 seria lento, cansativo e cheio de erros, então criamos as linguagens de programação: conjuntos de palavras e regras que uma pessoa consegue ler e que outros programas conseguem traduzir e executar.

Algoritmo e programa não são a mesma coisa. O algoritmo é a descrição da solução, e pode estar em português, em pseudocódigo ou num fluxograma. O programa é a implementação de um ou mais algoritmos numa linguagem de programação, escrita de um jeito que o computador consegue executar.

Uma linguagem de programação tem, como o português:

| No português | Na programação |
| --- | --- |
| Vocabulário: as palavras que existem ("comer", "andar") | Comandos: `escreva`, `leia`, `se` |
| Gramática: a ordem e a pontuação certas | Sintaxe: as regras de escrita (onde vão os parênteses, as chaves, as aspas) |
| Sentido: "O teclado almoçou a tela" está gramaticalmente certo, mas não faz sentido | Semântica: o significado de cada construção, ou seja, o que ela faz quando é executada |

Com essas ideias dá para separar três tipos de problema:

- Erro de sintaxe: o texto quebra uma regra de escrita, como um parêntese que abre e não fecha. O programa nem chega a ser executado.
- Erro de semântica: o texto está bem escrito, mas não tem um significado válido, como tentar dividir um texto por 3. É o "teclado almoçou a tela" da programação.
- Erro de lógica: tudo está escrito certo e tem significado, mas o programa não resolve o problema que você queria resolver.

O erro de lógica é o mais traiçoeiro, porque nada avisa. A expressão `nota1 + nota2 + nota3 / 3` está bem escrita e tem um significado bem definido: divide `nota3` por 3 e soma o resultado com as outras duas notas. O problema é que essa não é a conta da média. Você vai ver esse erro acontecer no Teste 2 da seção Testes de mesa.

Neste livro você vai usar duas linguagens:

- **Portugol**, com comandos em português, no Portugol Studio (capítulos 2 a 15). É uma linguagem feita para quem está aprendendo.
- **JavaScript**, uma das linguagens mais usadas no mundo, presente em praticamente todo site (capítulos 16 a 20).

Só para matar a curiosidade, veja como fica o algoritmo da média no Portugol Studio. Você vai aprender cada palavra deste código nos próximos capítulos, então não se preocupe em entendê-lo agora.

```portugol
programa {
	funcao inicio() {
		// Por enquanto, as notas já estão escritas no próprio programa
		real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5
		real media = (nota1 + nota2 + nota3) / 3

		escreva("A média da Bia é ", media, "\n")
	}
}
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `programa {` | Abre o bloco que reúne tudo o que faz parte do programa. Ele termina na última chave. |
| `funcao inicio() {` | Marca onde a execução começa: os comandos executados são os que ficam dentro deste bloco. |
| `// Por enquanto...` | Um comentário: texto para quem lê o código. O computador ignora. |
| `real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5` | Cria `nota1`, `nota2` e `nota3`, que guardam números com parte decimal (`real`), e coloca as notas nelas. No código, a parte decimal é separada por ponto. |
| `real media = (nota1 + nota2 + nota3) / 3` | Soma as três notas, divide por 3 e guarda o resultado em `media`. É o processamento. Os parênteses fazem a soma acontecer antes da divisão. |
| `escreva("A média da Bia é ", media, "\n")` | Mostra o texto, depois o valor de `media`, e pula uma linha (`\n`). É a saída. |
| `}` | Fecha o bloco da função `inicio`. |
| `}` | Fecha o bloco do programa. |

Ao executar, o Portugol Studio mostra no console:

```saida
A média da Bia é 8.0
```

Compare com o pseudocódigo do Exemplo 2. O cálculo é o mesmo, mas há uma diferença: o pseudocódigo lê as notas, e este programa já começa com elas escritas no código. Ler valores digitados no teclado fica para o capítulo 5. Você acabou de ver um programa completo, mas ainda não precisa saber escrevê-lo sozinho: a lógica vem antes da linguagem, e é ela que este capítulo treina.

> **Curiosidade:** o Portugol Studio foi criado na Universidade do Vale do Itajaí (Univali), em Santa Catarina, justamente para ensinar programação em português a iniciantes.

---

## 1.8 Linguagens de programação

Na aula seguinte, o Caio chega com uma dúvida:

> — Professora, meu primo faz faculdade e disse que programa em Python. Meu tio trabalha num banco e usa Java. Por que existem tantas linguagens? Não seria mais fácil ter uma só?

> — Pelo mesmo motivo que existem martelo, chave de fenda e alicate — responde a professora Helena. — Cada linguagem foi criada para resolver bem um tipo de problema. Mas todas servem para a mesma coisa: transformar as ideias de uma pessoa em instruções que o computador executa.

Uma linguagem de programação é um conjunto de palavras, símbolos e regras para escrever instruções que o computador consegue executar, depois de traduzidas ou com a ajuda de outro programa. O texto que a pessoa escreve nessa linguagem se chama código-fonte.

### Linguagem de máquina e níveis

A peça do computador que executa as instruções é o processador (a CPU). Ele executa linguagem de máquina: sequências de 0 e 1 em que cada padrão significa uma operação bem pequena, como "some estes dois números" ou "copie este valor para aquele lugar da memória". Cada arquitetura de processador tem o seu próprio conjunto de instruções. A maioria dos celulares usa processadores da arquitetura ARM, e a maioria dos computadores de mesa usa a arquitetura x86; um programa em linguagem de máquina feito para uma não funciona direto na outra.

Escrever programas inteiros em 0 e 1 é lento e fácil de errar. Por isso surgiu a linguagem de montagem, o Assembly, que troca cada sequência de bits por uma abreviação, como `MOV` (mover) ou `ADD` (somar). Em geral, cada instrução em Assembly corresponde a uma instrução do processador. Linguagem de máquina e Assembly são chamadas de linguagens de baixo nível: ficam perto da máquina e longe do jeito como as pessoas pensam.

As linguagens de alto nível ficam do outro lado. Elas usam palavras parecidas com as nossas e contas escritas como na matemática, e uma única linha delas pode virar dezenas de instruções de máquina.

| Nível | Exemplo | Para uma pessoa ler |
| --- | --- | --- |
| Linguagem de máquina (x86) | `10110000 01100001` | Muito difícil; o processador executa direto |
| Assembly (baixo nível) | `MOV AL, 61h` | Exige conhecer o processador |
| Python (alto nível) | `total = preco * quantidade` | Basta ter estudado um pouco da linguagem |

As duas primeiras linhas da tabela são a mesma instrução, para processadores x86: guardar o número 97 em AL, um registrador de 8 bits (uma pequena memória dentro do processador). No Assembly, o número aparece como 61h: o h avisa que ele está escrito em hexadecimal, a base 16, em que 61 vale 6 × 16 + 1 = 97. A terceira linha faz algo bem mais útil e se lê quase como português: o total é o preço vezes a quantidade.

> **Curiosidade:** as linguagens também se diferenciam pelo estilo de organizar o programa, o que se chama paradigma. No estilo imperativo, o programa é uma sequência de comandos executados em ordem, como os algoritmos deste capítulo, e é ele que você vai usar no livro. Outros estilos são a orientação a objetos e a programação funcional, e muitas linguagens modernas misturam mais de um.

### Compilação e interpretação

O processador só executa linguagem de máquina. Então, como o código-fonte chega até ele? Por meio de outros programas, que traduzem o código ou executam as instruções dele. Existem duas estratégias principais: a compilação e a interpretação.

Um compilador traduz o código de uma linguagem para outra representação. O destino pode ser a linguagem de máquina de um processador, mas também pode ser uma forma intermediária ou até outra linguagem de programação. Antes de traduzir, o compilador analisa o código inteiro e, se encontrar um erro de escrita, avisa e não termina a tradução. Pense numa editora que traduz um livro inteiro antes de imprimi-lo: depois disso, quem lê não precisa do tradutor por perto.

Um interpretador é um programa que executa as instruções de outro programa. Em vez de entregar uma tradução pronta, ele vai fazendo o que o programa manda: calcula, guarda valores, mostra mensagens. Pense num intérprete numa palestra: ele precisa estar presente toda vez que a palestra acontece. Muitos interpretadores também analisam o programa inteiro antes de começar, e por isso um erro de escrita na última linha pode impedir até a primeira de ser executada.

As duas estratégias podem ser combinadas, e isso é muito comum. O Java compila o código-fonte para bytecode, uma linguagem intermediária que não é de nenhum processador real, e a Máquina Virtual Java (JVM) executa esse bytecode, interpretando uma parte e compilando na hora os trechos que mais se repetem. O Python costuma traduzir o código para bytecode e depois interpretá-lo, e os navegadores fazem algo parecido com o JavaScript. Por isso, dizer que uma linguagem "é compilada" ou "é interpretada" é uma simplificação: quem compila ou interpreta é a ferramenta usada para executá-la.

**Exemplo 6 – Os dois caminhos**

```mermaid
flowchart LR
    A[Código-fonte] --> B[[Compilador]]
    B --> C["Código traduzido<br/>(máquina, bytecode<br/>ou outra linguagem)"]
    C --> D(["Executado pelo<br/>processador ou por<br/>outro programa"])
    E["Código-fonte ou<br/>código traduzido"] --> F[[Interpretador]]
    F --> G(["Efeitos da execução<br/>(contas, mensagens,<br/>dados guardados)"])
```

O interpretador também é um programa, e quem o executa é o processador. Em todos os caminhos, no fim, é o processador que trabalha.

| Pergunta | Compilação | Interpretação |
| --- | --- | --- |
| O que faz? | Traduz o código para outra representação | Executa as instruções do programa |
| O que entrega? | Código traduzido, num arquivo ou na memória | Os efeitos da execução |
| Quando acontece? | Antes da execução ou durante ela | Durante a execução |
| Erros de escrita | Aparecem na análise, antes da tradução | Em muitos casos, aparecem antes de começar |

E a velocidade? Programas traduzidos para linguagem de máquina costumam ser rápidos, mas o desempenho depende da ferramenta, das otimizações que ela faz e do próprio programa. Não dá para dizer que um caminho é sempre mais rápido que o outro.

### Linguagens que você vai encontrar

Existem centenas de linguagens, mas algumas aparecem em quase todo lugar. As seis abaixo estão há anos entre as mais populares do mundo:

- **Python** (1991): sintaxe geralmente concisa, e por isso muito usada para ensinar. É muito usada em ciência de dados, inteligência artificial e automação de tarefas. Costuma ser executada por um interpretador.
- **C** (1972): criada por Dennis Ritchie nos Laboratórios Bell, nos Estados Unidos. Costuma ser compilada para linguagem de máquina e fica perto do hardware. Está no núcleo de sistemas operacionais, como o Linux, e em aparelhos eletrônicos.
- **Java** (1995): criada na Sun Microsystems e hoje mantida pela Oracle. Roda em qualquer computador que tenha a JVM. É comum em sistemas de bancos e de grandes empresas e em muitos aplicativos Android.
- **C++** (1985): criada por Bjarne Stroustrup a partir do C. Costuma ser compilada e é muito usada em jogos, navegadores e programas que precisam de alto desempenho.
- **C#** (2000): criada pela Microsoft e lida como "cê sharp". Roda na plataforma .NET, que é gratuita e de código aberto. Aparece em sistemas web, programas para Windows e jogos feitos com o Unity.
- **JavaScript** (1995): a linguagem que os navegadores executam, usada em praticamente toda página web interativa. A especificação oficial se chama ECMAScript. Na pesquisa de 2025 do Stack Overflow com desenvolvedores, foi a linguagem mais usada por quem respondeu. Você vai programar nela a partir do capítulo 16.

Veja como cada uma mostra uma mensagem. São trechos, não programas completos: em C, Java e C#, por exemplo, essas linhas precisam ficar dentro de uma estrutura maior, como acontece com o `programa { }` do Portugol.

| Linguagem | Mostrar "Olá" no console |
| --- | --- |
| Portugol | `escreva("Olá")` |
| Python | `print("Olá")` |
| JavaScript | `console.log("Olá")` |
| C | `printf("Olá");` |
| Java | `System.out.println("Olá");` |
| C# | `Console.WriteLine("Olá");` |

> **Atenção:** HTML e CSS, que você vai ver no capítulo 19, não costumam ser chamados de linguagens de programação. O HTML é uma linguagem de marcação: diz o que é título, parágrafo ou botão numa página. O CSS é uma linguagem de estilos: diz cores, tamanhos e posições. Neste livro, quem vai dar à página um comportamento programado por você é o JavaScript.

### Onde entra o Portugol

O Portugol não está entre essas seis linguagens, e isso é de propósito. Ele é uma pseudolinguagem: parece o pseudocódigo da seção 1.4, mas tem regras rígidas o bastante para um programa conseguir executá-lo. Foi criado para ensinar, e não para construir sistemas profissionais, como o de um banco.

Cuidado com três nomes parecidos. O pseudocódigo deste capítulo é informal: serve para pensar no papel, e ninguém o executa. O Portugol é uma linguagem com regras exatas. O Portugol Studio é o ambiente onde você escreve e executa programas em Portugol.

A vantagem de aprender com o Portugol é que você treina a lógica sem brigar ao mesmo tempo com o inglês e com uma sintaxe cheia de detalhes. Os comandos se chamam `escreva`, `leia`, `se` e `enquanto`, e as mensagens de erro vêm em português.

O Portugol Studio, que você vai instalar no próximo capítulo, também combina as duas estratégias, e faz tudo sozinho. Quando você manda executar, ele primeiro analisa o programa inteiro. Se encontrar um erro de escrita, mostra uma mensagem e o programa nem começa: é o erro de compilação, nome que você vai ver muito ao longo do livro. Se estiver tudo certo, ele traduz o programa e o executa (a versão instalada no computador traduz o Portugol para a linguagem Java). Você não precisa saber nada disso para usá-lo: basta escrever e clicar em executar.

> — Então eu vou aprender uma linguagem que ninguém usa no trabalho? — pergunta o Caio.

> — Você vai aprender a parte que todas usam — responde a Bia, antes da professora. — Variável, decisão, repetição, vetor, função... Muda o nome do comando, mas a lógica é a mesma. Foi o que a gente viu com o programa da média.

A Bia tem boa parte da razão. Variáveis, decisões, repetições, vetores e funções existem em Python, Java, C, C# e JavaScript, e o raciocínio que você treinar em Portugol vai com você. Mas cada linguagem tem as suas próprias regras: a forma de escrever, os tipos de dados, as bibliotecas e o jeito de executar mudam. No capítulo 16, você vai reescrever em JavaScript algoritmos que fez em Portugol e vai ver o que se aproveita e o que muda.

---

## Testes de mesa

O primeiro teste de mesa do capítulo, o do fluxograma da média, está na seção 1.6 (Exemplo 5). Aqui estão mais dois.

### Teste 1 – Fluxograma "aprovado ou não" (Exemplo 4)

Num fluxograma com decisão, vale testar um valor para cada caminho. Vamos executar duas vezes: com média 8.0 (deve sair pela seta Sim) e com média 5.5 (deve sair pela seta Não). A coluna da pergunta só é preenchida no passo do losango, que é quando a pergunta é feita.

**Execução com media = 8.0:**

| Passo | Símbolo do fluxograma | media | media >= 7? | Saída |
| --- | --- | --- | --- | --- |
| 1 | Início | | | |
| 2 | Ler media | 8.0 | | |
| 3 | Losango `media >= 7?` | 8.0 | Sim | |
| 4 | Mostrar 'Aprovada' | 8.0 | | Aprovada |
| 5 | Fim | 8.0 | | |

**Execução com media = 5.5:**

| Passo | Símbolo do fluxograma | media | media >= 7? | Saída |
| --- | --- | --- | --- | --- |
| 1 | Início | | | |
| 2 | Ler media | 5.5 | | |
| 3 | Losango `media >= 7?` | 5.5 | Não | |
| 4 | Mostrar 'Em recuperação' | 5.5 | | Em recuperação |
| 5 | Fim | 5.5 | | |

Cada execução passou por cinco dos seis símbolos: o paralelogramo do outro caminho ficou de fora.

> **Dica:** além de um valor para cada caminho, teste o valor de fronteira, aquele que fica exatamente no limite da pergunta. Aqui, é a média 7.0, e o Exercício 1.4 pede esse teste. Vale testar também um valor logo abaixo e outro logo acima da fronteira, como 6.9 e 7.1.

Um teste que dá certo mostra que o algoritmo funcionou para aqueles valores, e só para eles. Se um teste falha com uma entrada válida, você encontrou um erro. Se todos passam, você ganha confiança, mas não uma garantia de que o algoritmo funciona para qualquer entrada. Por isso os testes precisam ser bem escolhidos: um para cada caminho, os valores de fronteira e os casos extremos, como as notas 0 e 10.

### Teste 2 – O algoritmo do Caio

O Caio escreveu esta versão do algoritmo da média:

```text
algoritmo MediaDoCaio
inicio
    leia nota1
    leia nota2
    leia nota3
    media <- nota1 + nota2 + nota3 / 3
    escreva media
fim
```

| Passo | Instrução | nota1 | nota2 | nota3 | media | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia nota1` | 6.5 | | | | |
| 2 | `leia nota2` | 6.5 | 8.0 | | | |
| 3 | `leia nota3` | 6.5 | 8.0 | 9.5 | | |
| 4 | `media <- ...` | 6.5 | 8.0 | 9.5 | 17.67 | |
| 5 | `escreva media` | 6.5 | 8.0 | 9.5 | 17.67 | 17.67 |

A conta exata dá 17.666..., com o 6 se repetindo para sempre. Na tabela, o valor foi arredondado para 17.67 só para facilitar a leitura; o algoritmo não arredonda nada.

Uma média de 17.67 numa escala de 0 a 10? Algo deu errado. Como na matemática, a divisão é feita antes da soma: o algoritmo calculou `6.5 + 8.0 + (9.5 / 3)`. É o erro de lógica da seção 1.7, e o teste de mesa o encontrou sem precisar de computador. A correção é a do Exemplo 2: somar primeiro e dividir depois. No capítulo 4, você vai ver como os parênteses resolvem isso numa linha só.

> **Dica:** faça teste de mesa sempre com valores que você consegue conferir de cabeça. Se você já sabe que a resposta é 8.0, fica fácil perceber quando o algoritmo erra.

---

## Erros comuns

Estes erros apareceram em vários cadernos da turma 1A na primeira semana, inclusive no da Bia. Errar faz parte de aprender; o que importa é saber encontrar o erro.

**1. Pular passos "óbvios".**
O Caio escreveu: "1. Calcular a média. 2. Mostrar." Para o computador, "calcular a média" não é um passo, é o problema inteiro.
**Como corrigir:** pergunte a cada passo "uma pessoa que nunca fez isso conseguiria executar só com essa frase?". Se a resposta for não, quebre o passo em passos menores.

**2. Esquecer a entrada ou a saída.**
O primeiro algoritmo da Bia calculava a média, mas não dizia de onde vinham as notas, nem o que fazer com o resultado.
**Como corrigir:** antes de escrever, preencha a tabela Entrada / Processamento / Saída. Confira se cada dado de que o problema precisa tem uma origem e se o resultado pedido tem um destino. Uma entrada vazia só está certa quando o problema não depende de nenhum dado de fora.

**3. Passos fora de ordem.**
"1. Dividir a soma por 3. 2. Somar as notas." Não dá para dividir uma soma que ainda não existe.
**Como corrigir:** faça o teste de mesa. Se um passo precisa de um valor que ainda está em branco na tabela, a ordem está errada.

**4. Instruções ambíguas.**
"Somar algumas notas", "repetir até ficar bom", "colocar um pouco".
**Como corrigir:** troque palavras vagas por quantidades e condições exatas: "somar as 3 notas", "repetir 5 vezes", "colocar 2 colheres".

**5. Algoritmo que não termina.**
"Enquanto o aluno estiver estudando, conferir as notas." E se ele nunca parar de estudar?
**Como corrigir:** ter uma seta até o Fim não basta. Garanta que, para toda entrada válida, a execução de fato chega lá: alguma coisa precisa mudar a cada passo até a situação de parada acontecer. Você vai treinar isso no capítulo 9.

**6. Fluxograma com o símbolo errado.**
Usar retângulo para "Ler nota" ou paralelogramo para "soma <- nota1 + nota2".
**Como corrigir:** se o passo recebe ou mostra algo, é paralelogramo. Se calcula ou guarda algo, é retângulo. Se pergunta algo, é losango.

---

## Para pensar

A professora Helena mostrou este algoritmo no quadro e pediu que a turma dissesse quais valores aparecem na tela, sem fazer nenhuma conta no caderno antes de responder.

```text
algoritmo Misterio
inicio
    a <- 5
    b <- 3
    a <- a + b
    b <- a - b
    escreva a, b
fim
```

Anote a sua resposta antes de continuar. Depois faça o teste de mesa e confira.

> **Dica:** preste atenção na linha `b <- a - b`. Quando ela é executada, quanto vale `a`? Ainda é 5?

---

## Exercícios sugeridos

### Fixação

**Exercício 1.1** Quais das situações abaixo descrevem um algoritmo? Justifique cada resposta usando as características da seção 1.1.

a) Uma receita de miojo com o tempo de cozimento.
b) "Seja feliz."
c) As instruções de montagem de um guarda-roupa.
d) "Conte todos os números naturais."

**Exercício 1.2** Para cada problema, identifique a entrada, o processamento e a saída. Basta identificar as três partes; ainda não é preciso escrever o algoritmo.

a) Calcular o troco de uma compra na cantina.
b) Converter uma temperatura de graus Celsius para Fahrenheit, usando a fórmula F = C × 9 / 5 + 32.
c) Descobrir quantos gols um time fez no campeonato, sabendo os gols de cada jogo.

**Exercício 1.3** Ligue cada símbolo do fluxograma à sua função:

| Símbolo | Função |
| --- | --- |
| a) Oval | ( ) Fazer uma pergunta de sim ou não |
| b) Paralelogramo | ( ) Calcular ou guardar um valor |
| c) Retângulo | ( ) Início ou fim |
| d) Losango | ( ) Receber ou mostrar um dado |

**Exercício 1.4** Faça o teste de mesa do fluxograma do Exemplo 4 com média 7.0. Por qual seta o dedo sai do losango? O que aparece na tela? Explique por que esse valor é importante de testar.

**Exercício 1.5** Explique, com suas palavras, a diferença entre compilar e interpretar um programa. Depois diga por que cada afirmação abaixo não é necessariamente verdadeira:

a) Todo compilador gera um arquivo executável em linguagem de máquina.
b) Um interpretador só encontra um erro de escrita quando a execução chega à linha errada.
c) Uma linguagem é sempre só compilada ou só interpretada, nunca as duas coisas.

**Exercício 1.6** Explique, com suas palavras, por que o Portugol é chamado de pseudolinguagem. Depois, usando o que você leu na seção 1.8, cite uma vantagem de aprender com ele e uma diferença de finalidade entre ele e Python ou JavaScript.

**Exercício 1.7** Observe a tabela de níveis da seção 1.8, com as linhas de linguagem de máquina, Assembly e Python.

a) Qual das três linhas é mais fácil de ler para uma pessoa? Por quê?
b) Por que um programa em linguagem de máquina feito para um processador x86 não funciona direto num processador ARM?
c) Cite uma vantagem de programar numa linguagem de alto nível.

### Aplicação

**Exercício 1.8** Escreva, em descrição narrativa, um algoritmo para comprar um salgado na cantina, desde chegar na fila até sair com o salgado. Use pelo menos 6 passos e suponha que você tem dinheiro suficiente.

**Exercício 1.9** A turma 1A tem 9 alunos inscritos no futsal do interclasse, e cada um já disse se prefere jogar no gol ou na linha. O time entra em quadra com 1 goleiro e 4 jogadores de linha. Aplique as quatro práticas do pensamento computacional (decomposição, reconhecimento de padrões, abstração e elaboração do algoritmo) ao problema de escalar o time. Não é preciso achar a melhor escalação possível: descreva um plano e justifique as escolhas. Responda em uma tabela como a da seção 1.2.

**Exercício 1.10** Escreva em pseudocódigo um algoritmo que recebe o preço de um lanche e a quantia que o cliente entregou, calcula o troco e o mostra. Considere que os dois valores não são negativos e que a quantia entregue é sempre maior ou igual ao preço. Depois faça o teste de mesa duas vezes: com preço 7.50 e quantia 10.00, e com preço e quantia iguais a 6.00.

**Exercício 1.11** Desenhe o fluxograma do algoritmo do Exercício 1.10. Você pode desenhar no caderno ou usar uma ferramenta on-line de fluxogramas.

**Exercício 1.12** No interclasse de futsal, cada vitória vale 3 pontos, cada empate vale 1 ponto e cada derrota vale 0 ponto. Escreva em pseudocódigo um algoritmo que recebe as vitórias, os empates e as derrotas da turma 1A (três números inteiros, nenhum negativo) e mostra o total de pontos. Faça o teste de mesa com 5 vitórias, 2 empates e 1 derrota. Que total o algoritmo mostra para uma turma que ainda não jogou?

### Desafio

**Exercício 1.13** O pseudocódigo abaixo deveria calcular a média de duas provas e mostrar o resultado, mas tem dois erros. Faça o teste de mesa com as notas 6.0 e 8.0, observe em que passos algo dá errado e reescreva o algoritmo corrigido.

```text
algoritmo MediaDuasProvas
inicio
    leia p1
    media <- (p1 + p2) / 2
    leia p2
fim
```

**Exercício 1.14** Um jogo de celular dá uma estrela para cada fase concluída e, uma única vez, um bônus de 10 estrelas quando o jogador termina as 3 fases de um mundo. Escreva um algoritmo em pseudocódigo que recebe quantas fases o jogador concluiu em um mundo (de 0 a 3) e mostra o total de estrelas. Use o `se ... entao ... fimse` do quadro da seção 1.4 e desenhe também o fluxograma, com um losango.

**Exercício 1.15** O Caio diz que "algoritmo e programa são a mesma coisa". Escreva um parágrafo de 4 a 6 linhas concordando ou discordando dele. Use o algoritmo da média do Caio (Teste 2) para mostrar a diferença entre um erro de sintaxe e um erro de lógica.

**Exercício 1.16** A professora Helena decidiu que a segunda prova vale mais: a nota final usa peso 2 para a primeira prova e peso 3 para a segunda, ou seja, (2 × P1 + 3 × P2) dividido por 5. As notas vão de 0 a 10. Escreva o pseudocódigo e o fluxograma desse cálculo e faça o teste de mesa com P1 = 5.0 e P2 = 10.0. Depois responda: o que aconteceria se você esquecesse os parênteses?

---

## Treino olímpico

Nas olimpíadas de programação, como a OBI (Olimpíada Brasileira de Informática), os problemas costumam trazer uma história, a tarefa, a descrição exata da entrada e da saída, as restrições (os limites dos valores) e exemplos. Repare que é o esquema entrada, processamento e saída da seção 1.3. Os problemas deste livro são inspirados nesse formato; não são questões oficiais.

Como você ainda não programa, os dois primeiros problemas são desafios de lógica, parecidos com os da modalidade Iniciação da OBI: resolva no papel. Eles têm um formato um pouco diferente, porque a situação é fixa e os exemplos são versões menores do problema, para você praticar antes. O terceiro tem entrada numérica e já pode ser resolvido em pseudocódigo. Em todos, confira a sua resposta com um teste de mesa.

### Problema 1 – Travessia do rio

O Caio foi passar as férias no sítio do avô e precisa levar um cachorro, uma galinha e um saco de milho para a outra margem do rio. O barco é pequeno: cabe o Caio e mais um item por viagem, e só o Caio sabe remar. O problema é que, se o Caio não estiver por perto, o cachorro ataca a galinha, e a galinha come o milho. Cachorro e milho podem ficar juntos sem problema.

- **Tarefa:** escrever a sequência de travessias que leva os três itens da margem de origem para a margem de destino, usando o menor número possível de travessias. O Caio e os três itens começam na margem de origem e todos precisam terminar na de destino.
- **Entrada:** não há; a situação é sempre a descrita acima.
- **Saída:** uma travessia por linha. Para ir à margem de destino, `leva X` (com o item X) ou `vai sozinho`; para voltar à margem de origem, `traz X` (com o item X) ou `volta sozinho`. Qualquer sequência que respeite as restrições e use o menor número de travessias está certa; pode haver mais de uma.
- **Restrições:** no barco cabem o Caio e no máximo 1 item; o barco não atravessa sem o Caio; em nenhum momento cachorro e galinha, ou galinha e milho, podem ficar numa margem sem o Caio.

Os exemplos abaixo não são casos do problema principal: são versões simplificadas, com menos itens, para você praticar o formato da saída.

| Exemplo | Versão simplificada | Saída |
| --- | --- | --- |
| 1 | Só o cachorro | `leva cachorro` |
| 2 | Só a galinha e o milho | `leva galinha`<br>`volta sozinho`<br>`leva milho` |

> **Dica:** qual item é o "problemático", que não pode ficar sozinho com nenhum dos outros dois? Comece por ele. E lembre que o barco também pode trazer um item de volta.

### Problema 2 – A fila da cantina

Na hora do intervalo, cinco colegas da turma 1A ficaram em fila na cantina: Ana, Bia, Caio, Davi e Eva. A professora Helena não viu a ordem, mas ouviu estas pistas, todas verdadeiras:

1. O Caio é o último da fila.
2. O Davi está logo à frente da Bia (não há ninguém entre os dois).
3. A Ana não é a primeira e não está ao lado do Caio.
4. A Eva está em algum lugar à frente do Davi.

- **Tarefa:** descobrir a ordem da fila.
- **Entrada:** as pistas acima.
- **Saída:** os cinco nomes, do primeiro ao último da fila, separados por um espaço.
- **Restrições:** cada posição tem exatamente um aluno; todas as pistas são verdadeiras; existe uma única ordem possível.

O exemplo abaixo é um problema preparatório, menor e com outras pistas. Ele não é um caso do problema principal; serve para treinar o raciocínio e o formato da saída.

| Exemplo | Problema preparatório | Saída |
| --- | --- | --- |
| 1 | Alunos: Ana, Bia, Caio. Pistas: "O Caio está logo atrás da Ana"; "A Bia não é a última". | `Bia Ana Caio` |

> **Dica:** comece pela pista que fixa uma posição sem dúvida. Depois, use as outras para eliminar possibilidades, como num sudoku.

### Problema 3 – Álbum de figurinhas

A Bia coleciona figurinhas da Copa. Ela já tem algumas figurinhas soltas e vai comprar alguns pacotes. Cada pacote vem com exatamente 5 figurinhas.

- **Tarefa:** escrever um algoritmo em pseudocódigo que calcula quantas figurinhas a Bia terá depois da compra.
- **Entrada:** dois números inteiros, *F* e *P*, nessa ordem: as figurinhas que a Bia já tem e os pacotes que vai comprar.
- **Saída:** um único número inteiro, o total de figurinhas.
- **Restrições:** 0 ≤ *F* ≤ 1000 e 0 ≤ *P* ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `12 3` | `27` |
| 2 | `0 0` | `0` |
| 3 | `100 20` | `200` |

> **Dica:** antes de enviar uma solução numa olimpíada, confira todos os exemplos. Se um só falhar, a solução está errada. Mas acertar os exemplos não basta: a solução precisa funcionar para qualquer entrada que respeite as restrições, inclusive os limites, como *F* = 1000 e *P* = 100.

---

## Resumo do capítulo

- Um algoritmo é uma sequência finita de passos bem definidos, em ordem, que resolve um problema. Receitas, rotas e regras de fila são algoritmos do cotidiano.
- O computador segue instruções ao pé da letra: um algoritmo computacional não pode pular passos nem ter ambiguidade.
- O pensamento computacional reúne quatro práticas: decomposição, reconhecimento de padrões, abstração e elaboração de algoritmos. Elas não têm ordem fixa; é normal ir e voltar entre elas.
- Entrada, processamento e saída é um modelo para analisar problemas. Nos exemplos simples, as três partes vêm nessa ordem. Um algoritmo pode não ter entrada, mas precisa produzir algum resultado, que nem sempre é mostrado na tela.
- Um algoritmo pode ser escrito em descrição narrativa (português comum), em pseudocódigo (português com regras) ou em fluxograma (desenho com símbolos). Não existe um pseudocódigo oficial; este livro usa a convenção da seção 1.4.
- No fluxograma: oval para início e fim, paralelogramo para entrada e saída, retângulo para processamento, losango para decisão.
- O teste de mesa executa o algoritmo no papel, passo a passo. Teste um valor para cada caminho e os valores de fronteira. Um teste que passa mostra que o algoritmo funcionou para aqueles valores, mas não prova que funciona para todos.
- O algoritmo é a solução; o programa é a implementação dela numa linguagem de programação. Sintaxe são as regras de escrita, semântica é o significado de cada construção, e um erro de lógica é um programa bem escrito que não resolve o problema pretendido.
- A lógica vem antes da linguagem: o mesmo algoritmo pode ser escrito em várias linguagens, cada uma com as suas regras.
- O processador executa linguagem de máquina, que muda de uma arquitetura para outra. Linguagem de máquina e Assembly são de baixo nível; Python, Java, C# e JavaScript são de alto nível.
- Compilar é traduzir o código para outra representação; interpretar é executar as instruções de um programa. As duas estratégias costumam ser combinadas, e o desempenho depende da ferramenta e do programa.
- O Portugol é uma pseudolinguagem em português, feita para aprender. O Portugol Studio analisa o programa inteiro, mostra os erros de compilação e, se estiver tudo certo, traduz e executa o programa automaticamente.
- Problemas de olimpíada descrevem com exatidão a tarefa, a entrada, a saída, as restrições e os exemplos. Uma solução precisa acertar os exemplos e também qualquer outra entrada que respeite as restrições.
