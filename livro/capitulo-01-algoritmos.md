# Capítulo 1 – Algoritmos e pensamento computacional

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Definir o que é um algoritmo e reconhecer algoritmos em situações do dia a dia.
2. Aplicar as quatro etapas do pensamento computacional (decomposição, reconhecimento de padrões, abstração e algoritmo) a um problema simples.
3. Identificar a entrada, o processamento e a saída de um problema.
4. Escrever um mesmo algoritmo em descrição narrativa, em pseudocódigo e em fluxograma.
5. Explicar a diferença entre um algoritmo e um programa, diferenciar linguagens de baixo e de alto nível e dizer o que fazem um compilador e um interpretador.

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

Veja o que cada palavra em destaque quer dizer:

| Característica | O que significa | Exemplo do que não pode |
| --- | --- | --- |
| Finito | O algoritmo precisa terminar em algum momento. | "Mexa a massa para sempre." |
| Bem definido | Cada passo tem um único jeito de ser entendido. | "Coloque um pouco de sal." Quanto é "um pouco"? |
| Ordem determinada | Os passos têm sequência. | Colocar o bolo no forno antes de misturar a massa. |
| Tem entrada | Recebe zero ou mais dados para trabalhar. | — |
| Tem saída | Produz pelo menos um resultado. | Um algoritmo que calcula a média e não mostra a média a ninguém. |

> **Curiosidade:** a palavra "algoritmo" vem do nome do matemático persa al-Khwarizmi, que viveu no século IX e escreveu livros sobre como fazer contas passo a passo. Do nome dele também vem a palavra "algarismo".

### Algoritmo de pessoa x algoritmo de computador

Quando você explica algo a um amigo, ele preenche as lacunas sozinho. Se você disser "passa no mercado e compra pão", ele sabe que precisa levar dinheiro, andar até lá e voltar. O computador não sabe nada disso. Um algoritmo computacional precisa dizer tudo, porque o computador:

- não adivinha o que você quis dizer;
- não pula passos "óbvios";
- faz exatamente o que está escrito, mesmo que esteja errado.

Por isso, para programar você precisa aprender a pensar com precisão.

---

## 1.2 Pensamento computacional

Antes de escrever qualquer algoritmo, você precisa entender o problema. O pensamento computacional é um jeito de organizar esse raciocínio em quatro etapas. Pense nele como o que você faz quando arruma o quarto para uma visita.

| Etapa | O que é | No quarto bagunçado | Na média do bimestre |
| --- | --- | --- | --- |
| Decomposição | Quebrar um problema grande em partes menores. | Arrumar a cama, guardar a roupa, varrer o chão. | Obter as notas, somar, dividir, mostrar o resultado. |
| Reconhecimento de padrões | Perceber o que se repete ou se parece com algo que você já resolveu. | Toda roupa vai para o mesmo lugar: dobrar e guardar. | Toda nota é tratada igual: entra na soma. |
| Abstração | Ignorar os detalhes que não importam para resolver o problema. | Não importa a cor da camiseta para guardá-la. | Não importa a matéria nem o nome da prova, só o valor de cada nota. |
| Algoritmo | Escrever os passos na ordem certa. | 1. Arrumar a cama. 2. Guardar a roupa. 3. Varrer. | 1. Obter as notas. 2. Somar. 3. Dividir por 3. 4. Mostrar. |

> **Dica:** se um problema parece grande demais, a primeira pergunta é sempre: "em que partes menores eu consigo quebrar isso?". Essa é a decomposição, e ela vai acompanhar você no livro inteiro.

---

## 1.3 Entrada, processamento e saída

Quase todo algoritmo segue o mesmo esquema de três partes. Pense em um liquidificador:

```mermaid
flowchart LR
    A["ENTRADA<br/>frutas, leite, açúcar"] --> B["PROCESSAMENTO<br/>bater"] --> C["SAÍDA<br/>vitamina"]
```

- **Entrada:** os dados que o algoritmo recebe para trabalhar.
- **Processamento:** o que é feito com esses dados (contas, comparações, transformações).
- **Saída:** o resultado que o algoritmo entrega.

No problema da professora Helena:

| Parte | Média do bimestre |
| --- | --- |
| Entrada | As três notas do bimestre (por exemplo, 6.5, 8.0 e 9.5) |
| Processamento | Somar as três notas e dividir a soma por 3 |
| Saída | A média (8.0) |

Repare que a Bia, na situação-problema, esqueceu de dizer de onde vinham as notas (entrada) e o que fazer com a média (saída). A professora cobrou justamente essas duas partes.

> **Atenção:** a ordem é sempre essa. Não dá para processar um dado que ainda não entrou, nem mostrar um resultado que ainda não foi calculado.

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
**Desvantagem:** o português permite ambiguidade. "Somar as notas" pode ser entendido de mais de um jeito? Neste caso não, mas frases como "coloque um pouco" ou "repita até ficar bom" não servem para um computador.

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

> **Dica:** os nomes `nota1`, `soma` e `media` não têm acento nem espaço. Esse hábito vai ser obrigatório quando você começar a programar no Portugol Studio, então vale começar agora.

Ainda não se preocupe com as regras exatas do pseudocódigo. A partir do capítulo 2, você vai escrever no Portugol Studio, que tem regras bem parecidas e um programa que confere se você escreveu certo.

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

> **Atenção:** todo fluxograma tem exatamente um Início, e todas as setas precisam chegar ao Fim. Se algum caminho "fica pendurado", sem chegar ao Fim, o algoritmo está incompleto.

---

## 1.6 Teste de mesa de um fluxograma

Como saber se um algoritmo está certo antes de transformá-lo em programa? Fazendo um teste de mesa: você finge ser o computador e executa cada passo com lápis e papel, anotando o valor de cada nome em uma tabela.

Com um fluxograma, o teste de mesa fica assim:

1. Escolha valores de entrada que você consegue conferir de cabeça (por exemplo, notas cuja média você já sabe).
2. Monte uma tabela com uma coluna para o passo, uma para o símbolo do fluxograma, uma para cada nome usado (`nota1`, `soma`, `media`...) e uma para o que aparece na tela.
3. Coloque o dedo no Início e siga as setas. A cada símbolo, escreva uma nova linha na tabela.
4. Num retângulo, calcule o valor e anote na coluna do nome que recebe o resultado.
5. Num losango, responda à pergunta com os valores que estão na tabela naquele momento e siga a seta Sim ou Não.
6. Num paralelogramo de saída, copie para a coluna "Saída na tela" o que seria mostrado.
7. Ao chegar ao Fim, compare a saída com o resultado que você esperava.

> **Atenção:** um nome guarda sempre o último valor que recebeu. Quando um passo usa `soma`, use o valor que está na linha mais recente da tabela, não um valor antigo.

Mais adiante, na seção Testes de mesa, você vai ver esse roteiro aplicado aos fluxogramas dos Exemplos 3 e 4.

---

## 1.7 Do algoritmo ao programa

O computador não entende português, nem pseudocódigo, nem fluxograma. Lá dentro, tudo vira 0 e 1 (a chamada linguagem de máquina). Escrever diretamente em 0 e 1 seria impossível para nós, então criamos as linguagens de programação: conjuntos de palavras e regras que uma pessoa consegue ler e que um programa tradutor consegue converter para a linguagem de máquina.

Uma linguagem de programação tem, como o português:

| No português | Na programação |
| --- | --- |
| Vocabulário: as palavras que existem ("comer", "andar") | Comandos: `escreva`, `leia`, `se` |
| Gramática: a ordem e a pontuação certas | Sintaxe: onde vão os parênteses, as chaves, as aspas |
| Sentido: "O teclado almoçou a tela" está gramaticalmente certo, mas não faz sentido | Semântica: o programa pode estar escrito certo e mesmo assim fazer a coisa errada |

Neste livro você vai usar duas linguagens:

- **Portugol**, com comandos em português, no Portugol Studio (capítulos 2 a 15). É uma linguagem feita para quem está aprendendo.
- **JavaScript**, uma das linguagens mais usadas no mundo, presente em praticamente todo site (capítulos 16 a 20).

Só para matar a curiosidade, veja como fica o início do algoritmo da média no Portugol Studio. Você vai aprender cada palavra deste código nos próximos capítulos, então não se preocupe em entendê-lo agora.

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
| `programa {` | Avisa que aqui começa um programa e abre o bloco dele. Tudo que o Portugol Studio vai executar fica entre esta chave e a última. |
| `funcao inicio() {` | Marca o ponto de partida (o computador começa a executar daqui) e abre o bloco da função `inicio`. |
| `// Por enquanto...` | Um comentário: texto para quem lê o código. O computador ignora. |
| `real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5` | Cria três "gavetas" chamadas `nota1`, `nota2` e `nota3`, que guardam números com vírgula (`real`), e coloca as notas nelas. Faz o papel da entrada. |
| `real media = (nota1 + nota2 + nota3) / 3` | Soma as três notas, divide por 3 e guarda o resultado em `media`. É o processamento. Os parênteses fazem a soma acontecer antes da divisão. |
| `escreva("A média da Bia é ", media, "\n")` | Mostra o texto, depois o valor de `media`, e pula uma linha (`\n`). É a saída. |
| `}` | Fecha o bloco da função `inicio`. |
| `}` | Fecha o bloco do programa. |

Ao executar, o Portugol Studio mostra no console:

```saida
A média da Bia é 8.0
```

Compare com o pseudocódigo do Exemplo 2: a ideia é a mesma, só mudou a forma de escrever. A lógica vem antes da linguagem, e por isso este capítulo não teve nenhum programa de verdade.

> **Curiosidade:** o Portugol Studio foi criado na Universidade do Vale do Itajaí (Univali), em Santa Catarina, justamente para ensinar programação em português a iniciantes.

---

## 1.8 Linguagens de programação

Na aula seguinte, o Caio chega com uma dúvida:

> — Professora, meu primo faz faculdade e disse que programa em Python. Meu tio trabalha num banco e usa Java. Por que existem tantas linguagens? Não seria mais fácil ter uma só?

> — Pelo mesmo motivo que existem martelo, chave de fenda e alicate — responde a professora Helena. — Cada linguagem foi criada para resolver bem um tipo de problema. Mas, no fim, todas fazem o mesmo serviço: transformam as ideias de uma pessoa em instruções que o computador executa.

Uma linguagem de programação é um conjunto de palavras, símbolos e regras para escrever instruções que, depois de traduzidas, o computador consegue executar. O texto que a pessoa escreve nessa linguagem se chama código-fonte.

### Linguagem de máquina e níveis

A peça do computador que executa as instruções é o processador (a CPU). Ele só entende linguagem de máquina: sequências de 0 e 1 em que cada padrão significa uma operação bem pequena, como "some estes dois números" ou "copie este valor para aquele lugar da memória". E cada família de processador tem a sua própria linguagem de máquina: o processador de um celular não entende as mesmas sequências que o de um notebook comum.

Escrever programas inteiros em 0 e 1 é lento e fácil de errar. Por isso surgiu a linguagem de montagem, o Assembly, que troca cada sequência de bits por uma abreviação, como `MOV` (mover) ou `ADD` (somar). Mesmo assim, cada linha de Assembly corresponde a uma única instrução do processador. Linguagem de máquina e Assembly são chamadas de linguagens de baixo nível: ficam perto da máquina e longe do jeito como as pessoas pensam.

As linguagens de alto nível ficam do outro lado. Elas usam palavras parecidas com as nossas e contas escritas como na matemática, e uma única linha delas pode virar dezenas de instruções de máquina.

| Nível | Exemplo | Quem lê com facilidade |
| --- | --- | --- |
| Linguagem de máquina | `10110000 01100001` | Só o processador |
| Assembly (baixo nível) | `MOV AL, 61h` | Quem conhece o processador a fundo |
| Python (alto nível) | `total = preco * quantidade` | Quem estudou um pouco da linguagem |

As duas primeiras linhas da tabela são a mesma instrução, para os processadores da maioria dos computadores de mesa: guardar o número 97 (61 em hexadecimal) numa pequena memória interna do processador chamada AL. A terceira faz algo bem mais útil e se lê quase como português: o total é o preço vezes a quantidade.

As linguagens também se diferenciam pelo estilo de organizar o programa, o que se chama paradigma. No estilo imperativo, o programa é uma sequência de comandos executados em ordem, exatamente como os algoritmos deste capítulo. É o estilo que você vai usar no livro todo. Mais adiante no curso você vai ouvir falar de outros, como a orientação a objetos (muito usada em Java e C#) e a programação funcional. Quase todas as linguagens modernas misturam mais de um estilo.

### Compilação e interpretação

O processador só executa linguagem de máquina. Então, quem transforma o código-fonte em 0 e 1? Um programa tradutor. Existem dois jeitos principais de fazer essa tradução.

Pense num livro escrito em inglês. Uma editora pode contratar um tradutor que traduz o livro inteiro de uma vez e imprime a versão em português. Depois disso, qualquer pessoa lê o livro traduzido sem precisar do tradutor. Esse é o jeito do compilador: ele lê o código-fonte inteiro, confere se tudo está escrito certo e gera um arquivo executável, já em linguagem de máquina. Se houver um erro de escrita em qualquer linha, o compilador avisa e não gera nada.

Agora pense numa palestra em inglês com um intérprete ao lado do palestrante. O intérprete traduz frase por frase, na hora, e precisa estar presente toda vez que a palestra acontece. Esse é o jeito do interpretador: ele lê uma instrução, traduz, executa, e só então passa para a próxima. Nenhum arquivo executável é gerado, e o interpretador precisa estar instalado sempre que o programa rodar.

**Exemplo 5 – Os dois caminhos da tradução**

```mermaid
flowchart TD
    A[Código-fonte] --> B[[Compilador]]
    B --> C[Arquivo executável em linguagem de máquina]
    C --> D([Processador executa])
    E[Código-fonte] --> F[[Interpretador]]
    F -- traduz e executa uma instrução por vez --> G([Resultado na tela])
```

| Pergunta | Compilação | Interpretação |
| --- | --- | --- |
| Quando a tradução acontece? | Toda de uma vez, antes de executar | Durante a execução, instrução por instrução |
| O que é gerado? | Um arquivo executável | Nada: o código é executado direto |
| E para executar de novo? | Basta abrir o executável | O interpretador traduz tudo de novo |
| Um erro de escrita na última linha... | Impede o programa inteiro de rodar | Só aparece quando a execução chega lá |
| Velocidade | Costuma ser maior | Costuma ser menor |
| Exemplos | C, C++ | Python, JavaScript |

> **Curiosidade:** hoje a fronteira entre os dois jeitos é menos nítida. O Java compila o código-fonte para bytecode, uma linguagem intermediária que não é de nenhum processador real, e a Máquina Virtual Java (JVM) executa esse bytecode em qualquer computador que tenha a JVM. O C# faz algo parecido na plataforma .NET. E os navegadores, que interpretam JavaScript, compilam na hora os trechos que mais se repetem para ganhar velocidade.

### Linguagens que você vai encontrar

Existem centenas de linguagens, mas algumas aparecem em quase todo lugar. Em dezembro de 2026, o índice TIOBE, que mede a popularidade das linguagens pelas buscas na internet, trazia nesta ordem Python, C, Java, C++, C# e JavaScript nas seis primeiras posições. Conheça cada uma em poucas linhas:

- **Python** (1991): sintaxe enxuta, quase sem símbolos, e por isso muito usada para ensinar. Domina a ciência de dados, a inteligência artificial e a automação de tarefas. É mantida pela Python Software Foundation e costuma ser interpretada.
- **C** (1972): criada por Dennis Ritchie nos Laboratórios Bell, nos Estados Unidos. É compilada, muito rápida e fica perto da máquina. Está no núcleo de sistemas operacionais, como o Linux, e em aparelhos eletrônicos.
- **Java** (1995): criada na Sun Microsystems e hoje mantida pela Oracle. Roda em qualquer computador que tenha a JVM. É comum em sistemas de bancos e de grandes empresas e em muitos aplicativos Android.
- **C++** (1985): criada por Bjarne Stroustrup como uma extensão do C. É compilada e muito usada em jogos, navegadores e programas que precisam de desempenho máximo.
- **C#** (2000): criada pela Microsoft e lida como "cê sharp". Roda na plataforma .NET, que é gratuita e de código aberto. Aparece em sistemas web, programas para Windows e jogos feitos com o Unity.
- **JavaScript** (1995): a linguagem dos navegadores, presente em praticamente toda página web interativa. A especificação oficial da linguagem se chama ECMAScript e é mantida pela Ecma International. Na pesquisa anual de 2025 do Stack Overflow, foi a linguagem mais usada pelos desenvolvedores que responderam. Você vai programar nela a partir do capítulo 16.

Veja como cada uma mostra uma mensagem na tela. O comando muda, mas a ideia é a mesma:

| Linguagem | Mostrar "Olá" na tela |
| --- | --- |
| Portugol | `escreva("Olá")` |
| Python | `print("Olá")` |
| JavaScript | `console.log("Olá")` |
| C | `printf("Olá");` |
| Java | `System.out.println("Olá");` |
| C# | `Console.WriteLine("Olá");` |

> **Atenção:** HTML e CSS, que você vai ver no capítulo 19, não são linguagens de programação. O HTML é uma linguagem de marcação: diz o que é título, parágrafo ou botão numa página. O CSS é uma linguagem de estilo: diz cores, tamanhos e posições. Nenhum dos dois tem decisões ou repetições. Quem dá comportamento à página é o JavaScript.

### Onde entra o Portugol

O Portugol não aparece em nenhuma das listas acima, e isso é de propósito. Ele é uma pseudolinguagem: um pseudocódigo em português, como o da seção 1.4, mas com regras rígidas o bastante para um programa conseguir executá-lo. Ninguém escreve o sistema de um banco em Portugol. Ele existe para ensinar.

A vantagem é que você aprende a lógica sem brigar ao mesmo tempo com o inglês e com uma sintaxe cheia de detalhes. Os comandos se chamam `escreva`, `leia`, `se` e `enquanto`, e as mensagens de erro vêm em português.

O Portugol Studio, que você vai instalar no próximo capítulo, usa um caminho misto de tradução. Antes de começar, ele confere o programa inteiro, como um compilador. Por isso, ao longo do livro, você vai ver o nome erro de compilação para um erro de escrita que impede o programa de começar. Se estiver tudo certo, ele executa o programa comando por comando, como um interpretador, sem gerar um arquivo executável.

> — Então eu vou aprender uma linguagem que ninguém usa no trabalho? — pergunta o Caio.

> — Você vai aprender a parte que todas usam — responde a Bia, antes da professora. — Variável, decisão, repetição, vetor, função... Muda o nome do comando, mas a lógica é a mesma. Foi o que a gente viu com o programa da média.

A Bia tem razão. Tudo o que você aprender em Portugol existe em Python, Java, C, C# e JavaScript. No capítulo 16, você vai reescrever em JavaScript os mesmos algoritmos que fez em Portugol e vai perceber que já sabe programar. Só falta aprender o vocabulário novo.

---

## Testes de mesa

### Teste 1 – Fluxograma da média (Exemplo 3)

Notas da Bia: 6.5, 8.0 e 9.5. Resultado esperado: 8.0.

| Passo | Símbolo do fluxograma | nota1 | nota2 | nota3 | soma | media | Saída na tela |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Início | | | | | | |
| 2 | Ler nota1, nota2, nota3 | 6.5 | 8.0 | 9.5 | | | |
| 3 | `soma <- nota1 + nota2 + nota3` | 6.5 | 8.0 | 9.5 | 24.0 | | |
| 4 | `media <- soma / 3` | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | |
| 5 | Mostrar media | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | 8.0 |
| 6 | Fim | | | | | | |

A saída foi 8.0, igual ao esperado. O algoritmo passou no teste. O pseudocódigo do Exemplo 2 daria a mesma tabela, porque é o mesmo algoritmo escrito de outro jeito.

### Teste 2 – Fluxograma "aprovado ou não" (Exemplo 4)

Num fluxograma com decisão, vale testar um valor para cada caminho. Vamos executar duas vezes: com média 8.0 (deve sair pela seta Sim) e com média 5.5 (deve sair pela seta Não).

**Execução com media = 8.0:**

| Passo | Símbolo do fluxograma | media | media >= 7? | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | Início | | | |
| 2 | Ler media | 8.0 | | |
| 3 | Losango `media >= 7?` | 8.0 | Sim | |
| 4 | Mostrar 'Aprovada' | 8.0 | | Aprovada |
| 5 | Fim | | | |

**Execução com media = 5.5:**

| Passo | Símbolo do fluxograma | media | media >= 7? | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | Início | | | |
| 2 | Ler media | 5.5 | | |
| 3 | Losango `media >= 7?` | 5.5 | Não | |
| 4 | Mostrar 'Em recuperação' | 5.5 | | Em recuperação |
| 5 | Fim | | | |

Cada execução passou por cinco dos seis símbolos: o paralelogramo do outro caminho ficou de fora.

> **Dica:** além de um valor para cada caminho, teste o valor de fronteira, aquele que fica exatamente no limite da pergunta. Aqui, é a média 7.0. Ela deve dar "Aprovada", porque a pergunta é `media >= 7` (maior ou igual). O Exercício 1.4 pede esse teste.

### Teste 3 – O algoritmo do Caio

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

| Passo | Instrução | nota1 | nota2 | nota3 | media | Saída na tela |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia nota1` | 6.5 | | | | |
| 2 | `leia nota2` | 6.5 | 8.0 | | | |
| 3 | `leia nota3` | 6.5 | 8.0 | 9.5 | | |
| 4 | `media <- nota1 + nota2 + nota3 / 3` | 6.5 | 8.0 | 9.5 | 17.67 | |
| 5 | `escreva media` | 6.5 | 8.0 | 9.5 | 17.67 | 17.67 |

Uma média 17.67 numa escala de 0 a 10? Algo deu errado. Como na matemática, a divisão é feita antes da soma: o algoritmo calculou `6.5 + 8.0 + (9.5 / 3)`. O teste de mesa encontrou o erro sem precisar de computador. Você vai ver como corrigir isso com parênteses no capítulo 4.

> **Dica:** faça teste de mesa sempre com valores que você consegue conferir de cabeça. Se você já sabe que a resposta é 8.0, fica fácil perceber quando o algoritmo erra.

---

## Erros comuns

O Caio cometeu (quase) todos estes erros na primeira semana. Aprenda com ele.

**1. Pular passos "óbvios".**
O Caio escreveu: "1. Calcular a média. 2. Mostrar." Para o computador, "calcular a média" não é um passo, é o problema inteiro.
**Como corrigir:** pergunte a cada passo "uma pessoa que nunca fez isso conseguiria executar só com essa frase?". Se a resposta for não, quebre o passo em passos menores.

**2. Esquecer a entrada ou a saída.**
O algoritmo do Caio calculava a média, mas nunca dizia de onde vinham as notas, nem mostrava o resultado.
**Como corrigir:** antes de escrever, preencha a tabela Entrada / Processamento / Saída. Se alguma coluna ficar vazia, falta algo.

**3. Passos fora de ordem.**
"1. Dividir a soma por 3. 2. Somar as notas." Não dá para dividir uma soma que ainda não existe.
**Como corrigir:** faça o teste de mesa. Se um passo precisa de um valor que ainda está em branco na tabela, a ordem está errada.

**4. Instruções ambíguas.**
"Somar algumas notas", "repetir até ficar bom", "colocar um pouco".
**Como corrigir:** troque palavras vagas por quantidades e condições exatas: "somar as 3 notas", "repetir 5 vezes", "colocar 2 colheres".

**5. Algoritmo que não termina.**
"Enquanto o aluno estiver estudando, conferir as notas." E se ele nunca parar de estudar?
**Como corrigir:** garanta que existe uma situação que leva ao fim. No fluxograma, todo caminho precisa chegar ao símbolo Fim.

**6. Fluxograma com o símbolo errado.**
Usar retângulo para "Ler nota" ou paralelogramo para "soma <- nota1 + nota2".
**Como corrigir:** se o passo recebe ou mostra algo, é paralelogramo. Se calcula ou guarda algo, é retângulo. Se pergunta algo, é losango.

---

## Para pensar

A professora Helena mostrou este algoritmo no quadro e pediu que a turma dissesse o que aparece na tela, sem fazer nenhuma conta no caderno antes de responder.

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

**Exercício 1.2** Para cada problema, identifique a entrada, o processamento e a saída:

a) Calcular o troco de uma compra na cantina.
b) Converter uma temperatura de graus Celsius para Fahrenheit.
c) Descobrir quantos gols um time fez no campeonato, sabendo os gols de cada jogo.

**Exercício 1.3** Ligue cada símbolo do fluxograma à sua função:

| Símbolo | Função |
| --- | --- |
| a) Oval | ( ) Fazer uma pergunta de sim ou não |
| b) Paralelogramo | ( ) Calcular ou guardar um valor |
| c) Retângulo | ( ) Início ou fim |
| d) Losango | ( ) Receber ou mostrar um dado |

**Exercício 1.4** Faça o teste de mesa do fluxograma do Exemplo 4 com média 7.0. Por qual seta o dedo sai do losango? O que aparece na tela? Explique por que esse valor é importante de testar.

**Exercício 1.5** Para cada frase, diga se ela descreve a compilação (C) ou a interpretação (I):

a) Gera um arquivo executável, que depois roda sem o tradutor.
b) Traduz e executa uma instrução por vez.
c) Se a última linha tiver um erro de escrita, as primeiras linhas chegam a ser executadas.
d) Toda vez que o programa roda, o tradutor precisa estar presente.
e) Se houver um erro de escrita em qualquer linha, nada é executado.

**Exercício 1.6** Explique, com suas palavras, por que o Portugol é chamado de pseudolinguagem. Depois, cite uma vantagem de aprender com ele e uma coisa que ele não oferece e que Python ou JavaScript oferecem.

### Aplicação

**Exercício 1.7** Escreva, em descrição narrativa, um algoritmo para comprar um salgado na cantina, desde chegar na fila até sair com o salgado. Use pelo menos 6 passos e suponha que você tem dinheiro suficiente.

**Exercício 1.8** Aplique as quatro etapas do pensamento computacional (decomposição, padrões, abstração e algoritmo) ao problema: "organizar a escalação de um time de futsal para o interclasse". Responda em uma tabela como a da seção 1.2.

**Exercício 1.9** Escreva em pseudocódigo um algoritmo que recebe o preço de um lanche e a quantia que o cliente entregou, calcula o troco e o mostra. Depois faça o teste de mesa com preço 7.50 e quantia entregue 10.00.

**Exercício 1.10** Desenhe o fluxograma do algoritmo do Exercício 1.9. Você pode desenhar no caderno, usar uma ferramenta on-line de fluxogramas ou escrever no formato Mermaid usado neste capítulo.

**Exercício 1.11** No interclasse de futsal, cada vitória vale 3 pontos, cada empate vale 1 ponto e cada derrota vale 0 ponto. Escreva em pseudocódigo um algoritmo que recebe as vitórias, os empates e as derrotas da turma 1A e mostra o total de pontos. Faça o teste de mesa com 5 vitórias, 2 empates e 1 derrota.

### Desafio

**Exercício 1.12** O pseudocódigo abaixo deveria calcular a média de duas provas e mostrar o resultado, mas tem dois erros. Encontre-os usando um teste de mesa com as notas 6.0 e 8.0, e reescreva o algoritmo corrigido.

```text
algoritmo MediaDuasProvas
inicio
    leia p1
    media <- (p1 + p2) / 2
    leia p2
fim
```

**Exercício 1.13** Um jogo de celular dá uma estrela para cada fase concluída e um bônus de 10 estrelas quando o jogador termina as 3 fases de um mundo. Escreva um algoritmo em pseudocódigo que recebe quantas fases o jogador concluiu em um mundo (de 0 a 3) e mostra o total de estrelas. Desenhe também o fluxograma. (Dica: você vai precisar de um losango.)

**Exercício 1.14** O Caio diz que "algoritmo e programa são a mesma coisa". Escreva um parágrafo de 4 a 6 linhas concordando ou discordando dele, usando os termos algoritmo, linguagem de programação, sintaxe e semântica.

**Exercício 1.15** A professora Helena decidiu que a segunda prova vale mais: a nota final usa peso 2 para a primeira prova e peso 3 para a segunda, ou seja, (2 × P1 + 3 × P2) dividido por 5. Escreva o pseudocódigo e o fluxograma desse cálculo e faça o teste de mesa com P1 = 5.0 e P2 = 10.0. Depois responda: o que aconteceria se você esquecesse os parênteses?

---

## Treino olímpico

Nas olimpíadas de programação, como a OBI (Olimpíada Brasileira de Informática), cada problema vem num formato fixo: uma história, a tarefa, a descrição exata da entrada e da saída, as restrições (os limites) e exemplos que a sua resposta precisa reproduzir exatamente. Repare que é o esquema entrada, processamento e saída da seção 1.3.

Como você ainda não programa, os dois primeiros problemas são desafios de lógica, como os da modalidade Iniciação da OBI: resolva no papel. O terceiro já pode ser resolvido em pseudocódigo. Em todos, confira os exemplos com um teste de mesa.

### Problema 1 – Travessia do rio

O Caio foi passar as férias no sítio do avô e precisa levar um cachorro, uma galinha e um saco de milho para a outra margem do rio. O barco é pequeno: cabe o Caio e mais um item por viagem, e só o Caio sabe remar. O problema é que, se o Caio não estiver por perto, o cachorro ataca a galinha, e a galinha come o milho. Cachorro e milho podem ficar juntos sem problema.

- **Tarefa:** escrever a sequência de travessias que leva os três itens para a outra margem, sem que nenhum par perigoso fique sozinho em uma margem, usando o menor número possível de travessias.
- **Entrada:** não há; a situação é sempre a descrita acima.
- **Saída:** uma travessia por linha, no formato `leva X` (Caio atravessa com o item X) ou `volta sozinho` / `traz X` (Caio volta para a margem de origem, sozinho ou com o item X).
- **Restrições:** no barco cabem o Caio e no máximo 1 item; o barco não atravessa sem o Caio; em nenhum momento cachorro e galinha, ou galinha e milho, podem ficar numa margem sem o Caio.

| Exemplo | Situação | Saída |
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

| Exemplo | Entrada | Saída |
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

> **Dica:** antes de enviar uma solução numa olimpíada, confira todos os exemplos. Se um só falhar, a solução está errada.

---

## Resumo do capítulo

- Um algoritmo é uma sequência finita de passos bem definidos, em ordem, que resolve um problema. Receitas, rotas e regras de fila são algoritmos do cotidiano.
- O computador segue instruções ao pé da letra: um algoritmo computacional não pode pular passos nem ter ambiguidade.
- O pensamento computacional organiza a solução em quatro etapas: decomposição, reconhecimento de padrões, abstração e algoritmo.
- Quase todo algoritmo tem entrada, processamento e saída, nessa ordem.
- Um algoritmo pode ser escrito em descrição narrativa (português comum), em pseudocódigo (português com regras) ou em fluxograma (desenho com símbolos).
- No fluxograma: oval para início e fim, paralelogramo para entrada e saída, retângulo para processamento, losango para decisão.
- O teste de mesa executa o algoritmo no papel, passo a passo, e encontra erros antes de existir um programa.
- Uma linguagem de programação tem vocabulário (comandos), sintaxe (regras de escrita) e semântica (significado). Neste livro, você vai usar Portugol e depois JavaScript.
- **A lógica vem antes da linguagem:** o mesmo algoritmo pode ser escrito em qualquer linguagem.
- O processador só entende linguagem de máquina (0 e 1). Linguagem de máquina e Assembly são de baixo nível; Python, Java, C# e JavaScript são de alto nível.
- O compilador traduz o programa inteiro antes de executar e gera um arquivo executável. O interpretador traduz e executa uma instrução por vez, sem gerar arquivo.
- O Portugol é uma pseudolinguagem em português, feita para aprender. O Portugol Studio confere o programa inteiro antes de começar e depois o executa comando por comando.
- No teste de mesa de um fluxograma com decisão, teste um valor para cada caminho e o valor de fronteira.
- Problemas de olimpíada descrevem com exatidão a tarefa, a entrada, a saída, as restrições e os exemplos. Uma solução só está certa se acertar todos os exemplos.
