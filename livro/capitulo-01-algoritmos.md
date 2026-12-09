# Capítulo 1 – Algoritmos e pensamento computacional

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Definir** o que é um algoritmo e **reconhecer** algoritmos em situações do dia a dia.
2. **Aplicar** as quatro etapas do pensamento computacional (decomposição, reconhecimento de padrões, abstração e algoritmo) a um problema simples.
3. **Identificar** a entrada, o processamento e a saída de um problema.
4. **Escrever** um mesmo algoritmo em descrição narrativa, em pseudocódigo e em fluxograma.
5. **Explicar** a diferença entre um algoritmo e um programa, e para que serve uma linguagem de programação.

---

## Situação-problema: "Como se calcula a média?"

Primeira aula de Algoritmos e Lógica de Programação na turma 1A. A professora Helena entra na sala, escreve no quadro **"MÉDIA DO BIMESTRE"** e lança o desafio:

> — Vocês vão me ensinar a calcular a média do bimestre. Mas tem uma regra: imaginem que eu sou uma pessoa que nunca fez isso na vida. Eu só faço exatamente o que vocês mandarem, nada a mais, nada a menos.

O Caio levanta a mão na hora:

> — Fácil, professora. É só fazer a média.

A professora fica parada, olhando para ele.

> — E como eu "faço a média"? Eu disse que nunca fiz isso.

A Bia pensa um pouco e arrisca:

> — Primeiro a senhora pega as três notas. Depois soma as três. Depois divide o resultado por 3. O número que sair é a média.

> — Agora sim — responde a professora. — Mas onde eu "pego" as notas? E o que eu faço com a média depois que calcular?

A turma percebe que explicar algo "óbvio" para alguém que segue instruções ao pé da letra é mais difícil do que parece. E é exatamente isso que um computador faz: segue instruções ao pé da letra, sem adivinhar nada.

Neste capítulo você vai aprender a escrever essas instruções de um jeito claro, completo e sem ambiguidade. No fim, você vai ter o primeiro "rascunho" do **Sistema de Notas da Turma 1A**, que a Bia vai transformar em programa ao longo do livro.

---

## 1.1 O que é um algoritmo

Você usa algoritmos o tempo todo, mesmo sem saber o nome.

- A **receita de bolo** diz quais ingredientes usar e em que ordem misturar.
- A **rota de casa até a escola** diz em qual rua virar, em qual ponto descer do ônibus.
- A **fila da cantina** tem uma regra: entra no fim, espera a vez, pede, paga, sai.

Todos esses exemplos têm algo em comum: são **sequências de passos** que, se seguidas na ordem certa, levam a um resultado.

> **Definição:** um **algoritmo** é uma sequência **finita** de passos, **bem definidos** e em uma **ordem** determinada, que resolve um problema ou realiza uma tarefa.

Cada palavra em destaque importa:

| Característica | O que significa | Exemplo do que **não** pode |
| --- | --- | --- |
| Finito | O algoritmo precisa terminar em algum momento. | "Mexa a massa para sempre." |
| Bem definido | Cada passo tem um único jeito de ser entendido. | "Coloque um pouco de sal." Quanto é "um pouco"? |
| Ordem determinada | Os passos têm sequência. | Colocar o bolo no forno antes de misturar a massa. |
| Tem entrada | Recebe zero ou mais dados para trabalhar. | — |
| Tem saída | Produz pelo menos um resultado. | Um algoritmo que calcula a média e não mostra a média a ninguém. |

> **Curiosidade:** a palavra "algoritmo" vem do nome do matemático persa **al-Khwarizmi**, que viveu no século IX e escreveu livros sobre como fazer contas passo a passo. Do nome dele também vem a palavra "algarismo".

### Algoritmo de pessoa x algoritmo de computador

Quando você explica algo a um amigo, ele preenche as lacunas sozinho. Se você disser "passa no mercado e compra pão", ele sabe que precisa levar dinheiro, andar até lá e voltar. O computador não sabe nada disso. Um **algoritmo computacional** precisa dizer tudo, porque o computador:

- não adivinha o que você quis dizer;
- não pula passos "óbvios";
- faz exatamente o que está escrito, mesmo que esteja errado.

Por isso, programar é, antes de tudo, aprender a **pensar com precisão**.

---

## 1.2 Pensamento computacional

Antes de escrever qualquer algoritmo, você precisa entender o problema. O **pensamento computacional** é um jeito de organizar esse raciocínio em quatro etapas. Pense nele como o que você faz quando arruma o quarto para uma visita.

| Etapa | O que é | No quarto bagunçado | Na média do bimestre |
| --- | --- | --- | --- |
| **Decomposição** | Quebrar um problema grande em partes menores. | Arrumar a cama, guardar a roupa, varrer o chão. | Obter as notas, somar, dividir, mostrar o resultado. |
| **Reconhecimento de padrões** | Perceber o que se repete ou se parece com algo que você já resolveu. | Toda roupa vai para o mesmo lugar: dobrar e guardar. | Toda nota é tratada igual: entra na soma. |
| **Abstração** | Ignorar os detalhes que não importam para resolver o problema. | Não importa a cor da camiseta para guardá-la. | Não importa a matéria nem o nome da prova, só o valor de cada nota. |
| **Algoritmo** | Escrever os passos na ordem certa. | 1. Arrumar a cama. 2. Guardar a roupa. 3. Varrer. | 1. Obter as notas. 2. Somar. 3. Dividir por 3. 4. Mostrar. |

> **Dica:** se um problema parece grande demais, a primeira pergunta é sempre: "em que partes menores eu consigo quebrar isso?". Essa é a decomposição, e ela vai acompanhar você no livro inteiro.

---

## 1.3 Entrada, processamento e saída

Quase todo algoritmo segue o mesmo esquema de três partes. Pense em um **liquidificador**:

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

É um meio-termo entre o português e uma linguagem de programação. Usa palavras em português, mas com regras fixas: cada linha faz uma única coisa, e damos **nomes** aos dados.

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
- `soma <- nota1 + nota2 + nota3` significa "calcule `nota1 + nota2 + nota3` e guarde o resultado com o nome `soma`". A seta `<-` se lê **"recebe"**.
- `escreva media` significa "mostre o valor guardado em `media`".

> **Dica:** os nomes `nota1`, `soma` e `media` não têm acento nem espaço. Esse hábito vai ser obrigatório quando você começar a programar no Portugol Studio, então vale começar agora.

Ainda não se preocupe com as regras exatas do pseudocódigo. A partir do capítulo 2, você vai escrever no Portugol Studio, que tem regras bem parecidas e um programa que confere se você escreveu certo.

---

## 1.5 Fluxogramas

O **fluxograma** é o algoritmo desenhado. Cada tipo de passo tem um símbolo, e setas mostram a ordem.

| Símbolo | Nome | Para que serve |
| --- | --- | --- |
| Retângulo de cantos arredondados (oval) | Terminal | Marca o **início** e o **fim** |
| Paralelogramo | Entrada/Saída | **Ler** um dado ou **mostrar** um resultado |
| Retângulo | Processamento | Fazer uma **conta** ou guardar um valor |
| Losango | Decisão | Fazer uma **pergunta** de sim ou não |
| Seta | Fluxo | Indica **qual é o próximo passo** |

**Exemplo 3 – Média do bimestre (fluxograma)**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler nota1, nota2, nota3/]
    B --> C["soma <- nota1 + nota2 + nota3"]
    C --> D["media <- soma / 3"]
    D --> E[/Mostrar media/]
    E --> F([Fim])
```

Para ler um fluxograma, coloque o dedo no **Início** e siga as setas. Cada símbolo por onde o dedo passa é um passo executado.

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

Se a média for 8.0, o dedo vai do losango para a seta **Sim**. Se for 5.5, vai para a seta **Não**. Só um dos dois caminhos é percorrido em cada execução.

> **Atenção:** todo fluxograma tem **exatamente um** Início, e todas as setas precisam chegar ao Fim. Se algum caminho "fica pendurado", sem chegar ao Fim, o algoritmo está incompleto.

---

## 1.6 Teste de mesa sem computador: seguindo um fluxograma

Como saber se um algoritmo está certo antes de transformá-lo em programa? Fazendo um **teste de mesa**: você finge ser o computador e executa cada passo com lápis e papel, anotando o valor de cada nome em uma tabela.

Com um fluxograma, o teste de mesa fica assim:

1. Escolha valores de entrada que você consegue conferir de cabeça (por exemplo, notas cuja média você já sabe).
2. Monte uma tabela com uma coluna para o passo, uma para o símbolo do fluxograma, uma para cada nome usado (`nota1`, `soma`, `media`...) e uma para o que aparece na tela.
3. Coloque o dedo no **Início** e siga as setas. A cada símbolo, escreva uma nova linha na tabela.
4. Num **retângulo**, calcule o valor e anote na coluna do nome que recebe o resultado.
5. Num **losango**, responda à pergunta com os valores que estão na tabela naquele momento e siga a seta **Sim** ou **Não**.
6. Num **paralelogramo de saída**, copie para a coluna "Saída na tela" o que seria mostrado.
7. Ao chegar ao **Fim**, compare a saída com o resultado que você esperava.

> **Atenção:** um nome guarda sempre o **último** valor que recebeu. Quando um passo usa `soma`, use o valor que está na linha mais recente da tabela, não um valor antigo.

Mais adiante, na seção **Testes de mesa**, você vai ver esse roteiro aplicado aos fluxogramas dos Exemplos 3 e 4.

---

## 1.7 Do algoritmo ao programa

O computador não entende português, nem pseudocódigo, nem fluxograma. Lá dentro, tudo vira **0 e 1** (a chamada **linguagem de máquina**). Escrever diretamente em 0 e 1 seria impossível para nós, então criamos as **linguagens de programação**: conjuntos de palavras e regras que uma pessoa consegue ler e que um programa tradutor consegue converter para a linguagem de máquina.

Uma linguagem de programação tem, como o português:

| No português | Na programação |
| --- | --- |
| **Vocabulário:** as palavras que existem ("comer", "andar") | **Comandos:** `escreva`, `leia`, `se` |
| **Gramática:** a ordem e a pontuação certas | **Sintaxe:** onde vão os parênteses, as chaves, as aspas |
| **Sentido:** "O teclado almoçou a tela" está gramaticalmente certo, mas não faz sentido | **Semântica:** o programa pode estar escrito certo e mesmo assim fazer a coisa errada |

Neste livro você vai usar duas linguagens:

- **Portugol**, com comandos em português, no **Portugol Studio** (capítulos 2 a 15). É uma linguagem feita para quem está aprendendo.
- **JavaScript**, uma das linguagens mais usadas no mundo, presente em praticamente todo site (capítulos 16 a 20).

Só para matar a curiosidade, veja como fica o início do algoritmo da média no Portugol Studio. Você vai aprender cada palavra deste código nos próximos capítulos, então não se preocupe em entendê-lo agora.

```portugol
programa
{
	funcao inicio()
	{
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
| `programa` e a primeira `{` | Abrem o programa. Tudo que o Portugol Studio vai executar fica dentro dessas chaves. |
| `funcao inicio()` e a segunda `{` | Marcam o ponto de partida: o computador começa a executar daqui. |
| `// Por enquanto...` | Um **comentário**: texto para quem lê o código. O computador ignora. |
| `real nota1 = 6.5, nota2 = 8.0, nota3 = 9.5` | Cria três "gavetas" chamadas `nota1`, `nota2` e `nota3`, que guardam números com vírgula (`real`), e coloca as notas nelas. Faz o papel da **entrada**. |
| `real media = (nota1 + nota2 + nota3) / 3` | Soma as três notas, divide por 3 e guarda o resultado em `media`. É o **processamento**. Os parênteses fazem a soma acontecer antes da divisão. |
| `escreva("A média da Bia é ", media, "\n")` | Mostra o texto, depois o valor de `media`, e pula uma linha (`\n`). É a **saída**. |
| `}` e `}` | Fecham, na ordem, a função `inicio` e o programa. |

Ao executar, o Portugol Studio mostra no console:

```text
A média da Bia é 8.0
```

Compare com o pseudocódigo do Exemplo 2: a ideia é a mesma, só mudou a forma de escrever. **A lógica vem antes da linguagem.** É por isso que este capítulo não teve nenhum programa de verdade.

> **Curiosidade:** o Portugol Studio foi criado na Universidade do Vale do Itajaí (Univali), em Santa Catarina, justamente para ensinar programação em português a iniciantes.

---

## Testes de mesa

### Teste 1 – Fluxograma da média (Exemplo 3)

Notas da Bia: **6.5, 8.0 e 9.5**. Resultado esperado: 8.0.

| Passo | Símbolo do fluxograma | nota1 | nota2 | nota3 | soma | media | Saída na tela |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Início | | | | | | |
| 2 | Ler nota1, nota2, nota3 | 6.5 | 8.0 | 9.5 | | | |
| 3 | `soma <- nota1 + nota2 + nota3` | 6.5 | 8.0 | 9.5 | 24.0 | | |
| 4 | `media <- soma / 3` | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | |
| 5 | Mostrar media | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | 8.0 |
| 6 | Fim | | | | | | |

A saída foi **8.0**, igual ao esperado. O algoritmo passou no teste. O pseudocódigo do Exemplo 2 daria a mesma tabela, porque é o mesmo algoritmo escrito de outro jeito.

### Teste 2 – Fluxograma "aprovado ou não" (Exemplo 4)

Num fluxograma com decisão, vale testar **um valor para cada caminho**. Vamos executar duas vezes: com média 8.0 (deve sair pela seta **Sim**) e com média 5.5 (deve sair pela seta **Não**).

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

Repare que cada execução passou por **cinco** símbolos, e não por todos os seis: o paralelogramo do outro caminho ficou de fora. É assim que uma decisão funciona.

> **Dica:** além de um valor para cada caminho, teste o **valor de fronteira**, aquele que fica exatamente no limite da pergunta. Aqui, é a média 7.0. Ela deve dar "Aprovada", porque a pergunta é `media >= 7` (maior **ou igual**). O exercício 4 pede esse teste.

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

Uma média **17.67** numa escala de 0 a 10? Algo deu errado. Como na matemática, a divisão é feita antes da soma: o algoritmo calculou `6.5 + 8.0 + (9.5 / 3)`. O teste de mesa encontrou o erro sem precisar de computador. Você vai ver como corrigir isso com parênteses no capítulo 4.

> **Dica:** faça teste de mesa sempre com valores que você consegue conferir de cabeça. Se você já sabe que a resposta é 8.0, fica fácil perceber quando o algoritmo erra.

---

## Erros comuns

O Caio cometeu (quase) todos estes erros na primeira semana. Aprenda com ele.

**1. Pular passos "óbvios".**
O Caio escreveu: "1. Calcular a média. 2. Mostrar." Para o computador, "calcular a média" não é um passo, é o problema inteiro.
**Como corrigir:** pergunte a cada passo "uma pessoa que nunca fez isso conseguiria executar só com essa frase?". Se a resposta for não, quebre o passo em passos menores.

**2. Esquecer a entrada ou a saída.**
O algoritmo do Caio calculava a média, mas nunca dizia de onde vinham as notas, nem mostrava o resultado.
**Como corrigir:** antes de escrever, preencha a tabela **Entrada / Processamento / Saída**. Se alguma coluna ficar vazia, falta algo.

**3. Passos fora de ordem.**
"1. Dividir a soma por 3. 2. Somar as notas." Não dá para dividir uma soma que ainda não existe.
**Como corrigir:** faça o teste de mesa. Se um passo precisa de um valor que ainda está em branco na tabela, a ordem está errada.

**4. Instruções ambíguas.**
"Somar algumas notas", "repetir até ficar bom", "colocar um pouco".
**Como corrigir:** troque palavras vagas por quantidades e condições exatas: "somar as 3 notas", "repetir 5 vezes", "colocar 2 colheres".

**5. Algoritmo que não termina.**
"Enquanto o aluno estiver estudando, conferir as notas." E se ele nunca parar de estudar?
**Como corrigir:** garanta que existe uma situação que leva ao fim. No fluxograma, todo caminho precisa chegar ao símbolo **Fim**.

**6. Fluxograma com o símbolo errado.**
Usar retângulo para "Ler nota" ou paralelogramo para "soma <- nota1 + nota2".
**Como corrigir:** se o passo **recebe ou mostra** algo, é paralelogramo. Se **calcula ou guarda** algo, é retângulo. Se **pergunta** algo, é losango.

---

## Para pensar

A professora Helena mostrou este algoritmo no quadro e pediu que a turma dissesse **o que aparece na tela**, sem fazer nenhuma conta no caderno antes de responder.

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

> **Dica:** o segredo está na linha `b <- a - b`. Quando ela é executada, quanto vale `a`? Ainda é 5? (A resposta está no gabarito, exercício "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Quais das situações abaixo descrevem um algoritmo? Justifique cada resposta usando as características da seção 1.1.

a) Uma receita de miojo com o tempo de cozimento.
b) "Seja feliz."
c) As instruções de montagem de um guarda-roupa.
d) "Conte todos os números naturais."

**2.** Para cada problema, identifique a **entrada**, o **processamento** e a **saída**:

a) Calcular o troco de uma compra na cantina.
b) Converter uma temperatura de graus Celsius para Fahrenheit.
c) Descobrir quantos gols um time fez no campeonato, sabendo os gols de cada jogo.

**3.** Ligue cada símbolo do fluxograma à sua função:

| Símbolo | Função |
| --- | --- |
| a) Oval | ( ) Fazer uma pergunta de sim ou não |
| b) Paralelogramo | ( ) Calcular ou guardar um valor |
| c) Retângulo | ( ) Início ou fim |
| d) Losango | ( ) Receber ou mostrar um dado |

**4.** Faça o teste de mesa do fluxograma do **Exemplo 4** com média **7.0**. Por qual seta o dedo sai do losango? O que aparece na tela? Explique por que esse valor é importante de testar.

### Aplicação

**5.** Escreva, em descrição narrativa, um algoritmo para **comprar um salgado na cantina**, desde chegar na fila até sair com o salgado. Use pelo menos 6 passos e suponha que você tem dinheiro suficiente.

**6.** Aplique as quatro etapas do pensamento computacional (decomposição, padrões, abstração e algoritmo) ao problema: **"organizar a escalação de um time de futsal para o interclasse"**. Responda em uma tabela como a da seção 1.2.

**7.** Escreva em **pseudocódigo** um algoritmo que recebe o preço de um lanche e a quantia que o cliente entregou, calcula o troco e o mostra. Depois faça o **teste de mesa** com preço 7.50 e quantia entregue 10.00.

**8.** Desenhe o **fluxograma** do algoritmo do exercício 7. Você pode desenhar no caderno, usar uma ferramenta on-line de fluxogramas ou escrever no formato Mermaid usado neste capítulo.

**9.** No interclasse de futsal, cada vitória vale 3 pontos, cada empate vale 1 ponto e cada derrota vale 0 ponto. Escreva em pseudocódigo um algoritmo que recebe as vitórias, os empates e as derrotas da turma 1A e mostra o total de pontos. Faça o teste de mesa com 5 vitórias, 2 empates e 1 derrota.

### Desafio

**10.** O pseudocódigo abaixo deveria calcular a média de **duas** provas e mostrar o resultado, mas tem **dois** erros. Encontre-os usando um teste de mesa com as notas 6.0 e 8.0, e reescreva o algoritmo corrigido.

```text
algoritmo MediaDuasProvas
inicio
    leia p1
    media <- (p1 + p2) / 2
    leia p2
fim
```

**11.** Um jogo de celular dá uma **estrela** para cada fase concluída e um **bônus de 10 estrelas** quando o jogador termina as 3 fases de um mundo. Escreva um algoritmo em pseudocódigo que recebe quantas fases o jogador concluiu em um mundo (de 0 a 3) e mostra o total de estrelas. Desenhe também o fluxograma. (Dica: você vai precisar de um losango.)

**12.** O Caio diz que "algoritmo e programa são a mesma coisa". Escreva um parágrafo de 4 a 6 linhas concordando ou discordando dele, usando os termos **algoritmo**, **linguagem de programação**, **sintaxe** e **semântica**.

**13.** A professora Helena decidiu que a segunda prova vale mais: a nota final usa **peso 2** para a primeira prova e **peso 3** para a segunda, ou seja, (2 × P1 + 3 × P2) dividido por 5. Escreva o pseudocódigo e o fluxograma desse cálculo e faça o teste de mesa com P1 = 5.0 e P2 = 10.0. Depois responda: o que aconteceria se você esquecesse os parênteses?

---

## Problemas estilo olimpíada

Nas olimpíadas de programação, como a OBI (Olimpíada Brasileira de Informática), cada problema vem num formato fixo: uma história, a **tarefa**, a descrição exata da **entrada** e da **saída**, as **restrições** (os limites) e exemplos que a sua resposta precisa reproduzir **exatamente**. Repare que é o esquema entrada, processamento e saída da seção 1.3.

Como você ainda não programa, os dois primeiros problemas são **desafios de lógica**, como os da modalidade Iniciação da OBI: resolva no papel. O terceiro já pode ser resolvido em pseudocódigo. Em todos, confira os exemplos com um teste de mesa.

### Problema 1 – Travessia do rio

O Caio foi passar as férias no sítio do avô e precisa levar um **cachorro**, uma **galinha** e um **saco de milho** para a outra margem do rio. O barco é pequeno: cabe o Caio e **mais um** item por viagem, e só o Caio sabe remar. O problema é que, se o Caio não estiver por perto, o cachorro ataca a galinha, e a galinha come o milho. Cachorro e milho podem ficar juntos sem problema.

- **Tarefa:** escrever a sequência de travessias que leva os três itens para a outra margem, sem que nenhum par perigoso fique sozinho em uma margem, usando o **menor número possível** de travessias.
- **Entrada:** não há; a situação é sempre a descrita acima.
- **Saída:** uma travessia por linha, no formato `leva X` (Caio atravessa com o item X) ou `volta sozinho` / `traz X` (Caio volta para a margem de origem, sozinho ou com o item X).
- **Restrições:** no barco cabem o Caio e no máximo 1 item; o barco não atravessa sem o Caio; em nenhum momento cachorro e galinha, ou galinha e milho, podem ficar numa margem sem o Caio.

| Exemplo | Situação | Saída |
| --- | --- | --- |
| 1 | Só o cachorro | `leva cachorro` |
| 2 | Só a galinha e o milho | `leva galinha`<br>`volta sozinho`<br>`leva milho` |

> **Dica:** qual item é o "problemático", que não pode ficar sozinho com nenhum dos outros dois? Comece por ele. E lembre que o barco também pode **trazer** um item de volta.

### Problema 2 – A fila da cantina

Na hora do intervalo, cinco colegas da turma 1A ficaram em fila na cantina: **Ana, Bia, Caio, Davi e Eva**. A professora Helena não viu a ordem, mas ouviu estas pistas, todas verdadeiras:

1. O Caio é o último da fila.
2. O Davi está **logo à frente** da Bia (não há ninguém entre os dois).
3. A Ana não é a primeira e não está ao lado do Caio.
4. A Eva está em algum lugar à frente do Davi.

- **Tarefa:** descobrir a ordem da fila.
- **Entrada:** as pistas acima.
- **Saída:** os cinco nomes, do primeiro ao último da fila, separados por um espaço.
- **Restrições:** cada posição tem exatamente um aluno; todas as pistas são verdadeiras; existe uma única ordem possível.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | Alunos: Ana, Bia, Caio. Pistas: "O Caio está logo atrás da Ana"; "A Bia não é a última". | `Bia Ana Caio` |

> **Dica:** comece pela pista que fixa uma posição sem dúvida. Depois, use as outras para **eliminar** possibilidades, como num sudoku.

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

> **Dica:** antes de enviar uma solução numa olimpíada, confira **todos** os exemplos. Se um só falhar, a solução está errada.

---

## Resumo do capítulo

- Um **algoritmo** é uma sequência finita de passos bem definidos, em ordem, que resolve um problema. Receitas, rotas e regras de fila são algoritmos do cotidiano.
- O computador segue instruções **ao pé da letra**: um algoritmo computacional não pode pular passos nem ter ambiguidade.
- O **pensamento computacional** organiza a solução em quatro etapas: **decomposição**, **reconhecimento de padrões**, **abstração** e **algoritmo**.
- Quase todo algoritmo tem **entrada**, **processamento** e **saída**, nessa ordem.
- Um algoritmo pode ser escrito em **descrição narrativa** (português comum), em **pseudocódigo** (português com regras) ou em **fluxograma** (desenho com símbolos).
- No fluxograma: **oval** para início e fim, **paralelogramo** para entrada e saída, **retângulo** para processamento, **losango** para decisão.
- O **teste de mesa** executa o algoritmo no papel, passo a passo, e encontra erros antes de existir um programa.
- Uma **linguagem de programação** tem vocabulário (comandos), sintaxe (regras de escrita) e semântica (significado). Neste livro, você vai usar **Portugol** e depois **JavaScript**.
- **A lógica vem antes da linguagem:** o mesmo algoritmo pode ser escrito em qualquer linguagem.
- No teste de mesa de um fluxograma com decisão, teste **um valor para cada caminho** e o **valor de fronteira**.
- Problemas de **olimpíada** descrevem com exatidão a tarefa, a entrada, a saída, as restrições e os exemplos. Uma solução só está certa se acertar **todos** os exemplos.

---

## Gabarito comentado

**Para pensar.** A tela mostra **8 e 5**. Teste de mesa:

| Passo | Instrução | a | b |
| --- | --- | --- | --- |
| 1 | `a <- 5` | 5 | |
| 2 | `b <- 3` | 5 | 3 |
| 3 | `a <- a + b` | 8 | 3 |
| 4 | `b <- a - b` | 8 | 5 |
| 5 | `escreva a, b` | 8 | 5 |

Quem respondeu "8 e 2" usou o valor antigo de `a` (5) no passo 4. Mas no passo 3 o `a` já passou a valer 8. Um nome guarda **só o último valor** que recebeu. Repare também que os valores de `a` e `b` foram **trocados** (5 e 3 viraram 8 e 5, e um passo `a <- a - b` completaria a troca: `a` voltaria a 3). Guarde essa ideia: ela volta quando você estudar variáveis, no capítulo 3.

**1.** a) **Sim**: passos finitos, bem definidos e com resultado (o miojo pronto). b) **Não**: não diz quais passos seguir; não é bem definido. c) **Sim**: passos ordenados com um resultado (o móvel montado). d) **Não**: os números naturais não acabam, então o algoritmo nunca terminaria; não é finito.

**2.**

| Problema | Entrada | Processamento | Saída |
| --- | --- | --- | --- |
| a) Troco | Preço e valor pago | troco = valor pago − preço | Troco |
| b) Celsius → Fahrenheit | Temperatura em °C | F = C × 1,8 + 32 | Temperatura em °F |
| c) Gols no campeonato | Gols de cada jogo | Somar os gols de todos os jogos | Total de gols |

**3.** a) Início ou fim. b) Receber ou mostrar um dado. c) Calcular ou guardar um valor. d) Fazer uma pergunta de sim ou não.

**4.** O dedo sai pela seta **Sim**, porque 7.0 é maior **ou igual** a 7. A tela mostra **Aprovada**.

| Passo | Símbolo do fluxograma | media | media >= 7? | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | Início | | | |
| 2 | Ler media | 7.0 | | |
| 3 | Losango `media >= 7?` | 7.0 | Sim | |
| 4 | Mostrar 'Aprovada' | 7.0 | | Aprovada |
| 5 | Fim | | | |

Comentário: 7.0 é o **valor de fronteira**. Se o fluxograma tivesse `media > 7` por engano, a Bia com 7.0 iria para a recuperação. Esse tipo de erro só aparece quando se testa exatamente o limite.

**5.** Resposta possível:
1. Entrar no fim da fila.
2. Esperar até ser a sua vez.
3. Escolher o salgado no cardápio.
4. Pedir o salgado ao atendente.
5. Ouvir o preço.
6. Entregar o dinheiro.
7. Receber o troco, se houver.
8. Receber o salgado.
9. Sair da fila.

Comentário: confira se nenhum passo depende de algo que ainda não aconteceu (por exemplo, pagar antes de saber o preço).

**6.** Resposta possível:

| Etapa | Escalação do time de futsal |
| --- | --- |
| Decomposição | Ver quem está disponível, escolher o goleiro, escolher os 4 jogadores de linha, definir os reservas. |
| Padrões | Para cada posição, o critério é parecido: escolher quem joga melhor naquela posição entre os disponíveis. |
| Abstração | Não importam o nome do tênis nem a cor da camisa; importam disponibilidade e posição. |
| Algoritmo | 1. Listar quem está disponível. 2. Escolher 1 goleiro. 3. Escolher 4 jogadores de linha. 4. Os demais ficam como reservas. 5. Divulgar a escalação. |

**7.**

```text
algoritmo Troco
inicio
    leia preco
    leia valorPago
    troco <- valorPago - preco
    escreva troco
fim
```

| Passo | Instrução | preco | valorPago | troco | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `leia preco` | 7.50 | | | |
| 2 | `leia valorPago` | 7.50 | 10.00 | | |
| 3 | `troco <- valorPago - preco` | 7.50 | 10.00 | 2.50 | |
| 4 | `escreva troco` | 7.50 | 10.00 | 2.50 | 2.50 |

Comentário: um erro comum é escrever `preco - valorPago`, que dá −2.50. O teste de mesa mostra o problema na hora.

**8.**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler preco, valorPago/]
    B --> C["troco <- valorPago - preco"]
    C --> D[/Mostrar troco/]
    D --> E([Fim])
```

**9.**

```text
algoritmo PontosInterclasse
inicio
    leia vitorias
    leia empates
    leia derrotas
    pontos <- 3 * vitorias + empates
    escreva pontos
fim
```

| Passo | Instrução | vitorias | empates | derrotas | pontos | Saída |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia vitorias` | 5 | | | | |
| 2 | `leia empates` | 5 | 2 | | | |
| 3 | `leia derrotas` | 5 | 2 | 1 | | |
| 4 | `pontos <- 3 * vitorias + empates` | 5 | 2 | 1 | 17 | |
| 5 | `escreva pontos` | 5 | 2 | 1 | 17 | 17 |

Comentário: `derrotas` é lido mas não entra na conta, porque derrota vale 0. Isso é **abstração** (seção 1.2): o dado existe, mas não muda o resultado.

**10.** Os dois erros: (1) a média é calculada **antes** de ler `p2`, então `p2` ainda está vazio no cálculo; (2) o algoritmo **nunca mostra** a média (falta a saída). No teste de mesa, ao chegar em `media <- (p1 + p2) / 2`, a coluna `p2` está em branco. Versão corrigida:

```text
algoritmo MediaDuasProvas
inicio
    leia p1
    leia p2
    media <- (p1 + p2) / 2
    escreva media
fim
```

Com 6.0 e 8.0, a saída é 7.0.

**11.** Resposta possível:

```text
algoritmo Estrelas
inicio
    leia fases
    estrelas <- fases
    se fases = 3 entao
        estrelas <- estrelas + 10
    fimse
    escreva estrelas
fim
```

```mermaid
flowchart TD
    A([Início]) --> B[/Ler fases/]
    B --> C["estrelas <- fases"]
    C --> D{fases = 3?}
    D -- Sim --> E["estrelas <- estrelas + 10"]
    D -- Não --> F[/Mostrar estrelas/]
    E --> F
    F --> G([Fim])
```

Conferência: com 2 fases, a saída é 2; com 3 fases, é 13. Comentário: o `se ... entao ... fimse` aqui é só pseudocódigo. A forma exata no Portugol Studio aparece no capítulo 6.

**12.** Resposta esperada: discordar. Um **algoritmo** é a sequência de passos que resolve o problema, e pode ser escrito em português, em pseudocódigo ou em fluxograma. Um **programa** é esse algoritmo escrito em uma **linguagem de programação**, seguindo a **sintaxe** dela, para que o computador consiga executá-lo. O mesmo algoritmo pode virar programas diferentes em Portugol ou em JavaScript. E um programa pode estar com a sintaxe certa e a **semântica** errada, quando o algoritmo por trás dele está errado (como a média de 17.67 do Caio).

**13.**

```text
algoritmo NotaComPeso
inicio
    leia p1
    leia p2
    final <- (2 * p1 + 3 * p2) / 5
    escreva final
fim
```

```mermaid
flowchart TD
    A([Início]) --> B[/Ler p1, p2/]
    B --> C["final <- (2 * p1 + 3 * p2) / 5"]
    C --> D[/Mostrar final/]
    D --> E([Fim])
```

| Passo | Instrução | p1 | p2 | final | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `leia p1` | 5.0 | | | |
| 2 | `leia p2` | 5.0 | 10.0 | | |
| 3 | `final <- (2 * p1 + 3 * p2) / 5` | 5.0 | 10.0 | 8.0 | |
| 4 | `escreva final` | 5.0 | 10.0 | 8.0 | 8.0 |

Sem os parênteses, o algoritmo calcularia `2 * p1 + (3 * p2 / 5)` = 10 + 6 = 16.0, uma nota impossível. É o mesmo erro do Caio no Teste 3.

### Problemas estilo olimpíada

**Problema 1.** São necessárias **7 travessias**:

```text
leva galinha
volta sozinho
leva cachorro
traz galinha
leva milho
volta sozinho
leva galinha
```

Teste de mesa (C = cachorro, G = galinha, M = milho):

| Passo | Travessia | Margem de origem | Margem de destino | Algum par perigoso sozinho? |
| --- | --- | --- | --- | --- |
| 0 | (situação inicial) | Caio, C, G, M | | Não |
| 1 | `leva galinha` | C, M | Caio, G | Não (cachorro e milho podem ficar juntos) |
| 2 | `volta sozinho` | Caio, C, M | G | Não |
| 3 | `leva cachorro` | M | Caio, C, G | Não (o Caio está com eles) |
| 4 | `traz galinha` | Caio, G, M | C | Não (o Caio está com eles) |
| 5 | `leva milho` | G | Caio, C, M | Não |
| 6 | `volta sozinho` | Caio, G | C, M | Não |
| 7 | `leva galinha` | | Caio, C, G, M | Não |

Comentário: a galinha é o item problemático, porque não pode ficar sozinha com nenhum dos outros. Por isso ela vai primeiro e volta no passo 4. Por que não dá com menos? São pelo menos 3 idas com item e 2 voltas entre elas, ou seja, 5 travessias. Mas a primeira ida tem que levar a galinha (qualquer outra escolha deixa um par perigoso sozinho), e a segunda ida, com o cachorro ou com o milho, deixa esse item com a galinha na margem de destino assim que o Caio voltar. Por isso o Caio precisa **trazer** a galinha de volta, o que soma mais 2 travessias: 7 ao todo. A ideia de "desfazer um passo para conseguir avançar" volta em vários problemas de olimpíada.

**Problema 2.** A ordem é **`Eva Ana Davi Bia Caio`**.

Teste de mesa (posição 1 = primeiro da fila):

| Passo | Pista usada | O que se conclui | Posições ainda livres |
| --- | --- | --- | --- |
| 1 | Pista 1 | Caio está na posição 5. | 1, 2, 3, 4 |
| 2 | Pista 3 | Ana não está na 1 nem na 4 (ao lado do Caio). Ana está na 2 ou na 3. | 1, 2, 3, 4 |
| 3 | Pista 4 | Eva está à frente do Davi, então o Davi não é o primeiro. Pela pista 2, Davi e Bia ocupam 2-3 ou 3-4. | 1, 2, 3, 4 |
| 4 | Pistas 2 e 3 | Se Davi e Bia ficassem em 2-3, sobrariam 1 e 4 para Ana e Eva, mas Ana não pode ficar em nenhuma das duas. Então Davi está na 3 e Bia na 4. | 1, 2 |
| 5 | Pista 3 | Ana não é a primeira, então Ana está na 2. | 1 |
| 6 | (sobrou) | Eva está na 1. Confere com a pista 4: Eva (1) está à frente de Davi (3). | nenhuma |

Exemplo 1 do enunciado: com Ana logo à frente do Caio, as opções são Ana-Caio nas posições 1-2 (Bia seria a última, o que é proibido) ou 2-3 (Bia na 1). Saída: `Bia Ana Caio`.

**Problema 3.**

```text
algoritmo Figurinhas
inicio
    leia F
    leia P
    total <- F + 5 * P
    escreva total
fim
```

Teste de mesa do exemplo 1:

| Passo | Instrução | F | P | total | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `leia F` | 12 | | | |
| 2 | `leia P` | 12 | 3 | | |
| 3 | `total <- F + 5 * P` | 12 | 3 | 27 | |
| 4 | `escreva total` | 12 | 3 | 27 | 27 |

Os exemplos 2 e 3 dão 0 e 200. O exemplo 2 testa o caso de **limite** (nada a somar), um tipo de exemplo que as olimpíadas adoram. Repare que a multiplicação é feita antes da soma, como na matemática. Quando você aprender `leia` no capítulo 5, vai transformar este pseudocódigo num programa que pode ser enviado a um juiz de olimpíada.
