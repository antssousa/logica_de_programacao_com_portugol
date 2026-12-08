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

## 1.6 Do algoritmo ao programa

O computador não entende português, nem pseudocódigo, nem fluxograma. Lá dentro, tudo vira **0 e 1** (a chamada **linguagem de máquina**). Escrever diretamente em 0 e 1 seria impossível para nós, então criamos as **linguagens de programação**: conjuntos de palavras e regras que uma pessoa consegue ler e que um programa tradutor consegue converter para a linguagem de máquina.

Uma linguagem de programação tem, como o português:

| No português | Na programação |
| --- | --- |
| **Vocabulário:** as palavras que existem ("comer", "andar") | **Comandos:** `escreva`, `leia`, `se` |
| **Gramática:** a ordem e a pontuação certas | **Sintaxe:** onde vão os parênteses, as chaves, as aspas |
| **Sentido:** "O teclado almoçou a tela" está gramaticalmente certo, mas não faz sentido | **Semântica:** o programa pode estar escrito certo e mesmo assim fazer a coisa errada |

Neste livro você vai usar duas linguagens:

- **Portugol**, com comandos em português, no **Portugol Studio** (capítulos 2 a 15). É uma linguagem feita para quem está aprendendo.
- **JavaScript**, uma das linguagens mais usadas no mundo, presente em praticamente todo site (capítulos 16 a 18).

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

Ao executar, o Portugol Studio mostra no console:

```text
A média da Bia é 8.0
```

Compare com o pseudocódigo do Exemplo 2: a ideia é a mesma, só mudou a forma de escrever. **A lógica vem antes da linguagem.** É por isso que este capítulo não teve nenhum programa de verdade.

> **Curiosidade:** o Portugol Studio foi criado na Universidade do Vale do Itajaí (Univali), em Santa Catarina, justamente para ensinar programação em português a iniciantes.

---

## Teste de mesa

Como saber se um algoritmo está certo antes de transformá-lo em programa? Fazendo um **teste de mesa**: você finge ser o computador e executa cada passo com lápis e papel, anotando o valor de cada nome em uma tabela.

Vamos testar o pseudocódigo do **Exemplo 2** com as notas da Bia: **6.5, 8.0 e 9.5**.

| Passo | Instrução | nota1 | nota2 | nota3 | soma | media | Saída na tela |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `leia nota1` | 6.5 | | | | | |
| 2 | `leia nota2` | 6.5 | 8.0 | | | | |
| 3 | `leia nota3` | 6.5 | 8.0 | 9.5 | | | |
| 4 | `soma <- nota1 + nota2 + nota3` | 6.5 | 8.0 | 9.5 | 24.0 | | |
| 5 | `media <- soma / 3` | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | |
| 6 | `escreva media` | 6.5 | 8.0 | 9.5 | 24.0 | 8.0 | 8.0 |

Resultado: **8.0**, que é a média correta de 6.5, 8.0 e 9.5. O algoritmo passou no teste.

Agora o mesmo teste com uma versão **errada**, escrita pelo Caio:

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

## Exercícios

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

### Aplicação

**4.** Escreva, em descrição narrativa, um algoritmo para **comprar um salgado na cantina**, desde chegar na fila até sair com o salgado. Use pelo menos 6 passos e suponha que você tem dinheiro suficiente.

**5.** Aplique as quatro etapas do pensamento computacional (decomposição, padrões, abstração e algoritmo) ao problema: **"organizar a escalação de um time de futsal para o interclasse"**. Responda em uma tabela como a da seção 1.2.

**6.** Escreva em **pseudocódigo** um algoritmo que recebe o preço de um lanche e a quantia que o cliente entregou, calcula o troco e o mostra. Depois faça o **teste de mesa** com preço 7.50 e quantia entregue 10.00.

**7.** Desenhe o **fluxograma** do algoritmo do exercício 6. Você pode desenhar no caderno, usar uma ferramenta on-line de fluxogramas ou escrever no formato Mermaid usado neste capítulo.

### Desafio

**8.** O pseudocódigo abaixo deveria calcular a média de **duas** provas e mostrar o resultado, mas tem **dois** erros. Encontre-os usando um teste de mesa com as notas 6.0 e 8.0, e reescreva o algoritmo corrigido.

```text
algoritmo MediaDuasProvas
inicio
    leia p1
    media <- (p1 + p2) / 2
    leia p2
fim
```

**9.** Um jogo de celular dá uma **estrela** para cada fase concluída e um **bônus de 10 estrelas** quando o jogador termina as 3 fases de um mundo. Escreva um algoritmo em pseudocódigo que recebe quantas fases o jogador concluiu em um mundo (de 0 a 3) e mostra o total de estrelas. Desenhe também o fluxograma. (Dica: você vai precisar de um losango.)

**10.** O Caio diz que "algoritmo e programa são a mesma coisa". Escreva um parágrafo de 4 a 6 linhas concordando ou discordando dele, usando os termos **algoritmo**, **linguagem de programação**, **sintaxe** e **semântica**.

### Problemas no estilo olimpíada

Nas olimpíadas de programação (como a OBI, Olimpíada Brasileira de Informática), cada problema vem num formato fixo: uma história, a descrição exata da **entrada**, da **saída**, as **restrições** (os limites dos valores) e exemplos que o seu algoritmo precisa reproduzir **exatamente**. Repare que esse formato é o esquema entrada, processamento e saída da seção 1.3. Por enquanto, resolva em **pseudocódigo** e confira cada exemplo com um teste de mesa. Você vai voltar a estes problemas quando souber programar.

**11.** **Álbum de figurinhas**

A Bia coleciona figurinhas da Copa. Ela já tem algumas figurinhas soltas e vai comprar alguns pacotes. Cada pacote vem com exatamente 5 figurinhas. Quantas figurinhas ela terá no total?

- **Entrada:** dois números inteiros, *F* e *P*: a quantidade de figurinhas que a Bia já tem e a quantidade de pacotes que vai comprar.
- **Saída:** um único número inteiro, o total de figurinhas depois da compra.
- **Restrições:** 0 ≤ *F* ≤ 1000 e 0 ≤ *P* ≤ 100.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `12 3` | `27` |
| 2 | `0 0` | `0` |
| 3 | `100 20` | `200` |

**12.** **Tabela do interclasse**

No interclasse de futsal, cada vitória vale 3 pontos, cada empate vale 1 ponto e cada derrota vale 0 ponto. Dado o desempenho da turma 1A, calcule quantos pontos ela fez.

- **Entrada:** três números inteiros, *V*, *E* e *D*: vitórias, empates e derrotas.
- **Saída:** um único número inteiro, o total de pontos.
- **Restrições:** 0 ≤ *V*, *E*, *D* ≤ 20.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `5 2 1` | `17` |
| 2 | `0 4 4` | `4` |
| 3 | `0 0 0` | `0` |

**13.** **Nota com peso**

A professora Helena decidiu que a segunda prova vale mais: a nota final é calculada com **peso 2** para a primeira prova e **peso 3** para a segunda, ou seja, (2 × *P1* + 3 × *P2*) dividido por 5. Calcule a nota final de um aluno.

- **Entrada:** dois números reais, *P1* e *P2*, as notas das duas provas.
- **Saída:** um único número real, a nota final.
- **Restrições:** 0 ≤ *P1*, *P2* ≤ 10.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | `5.0 10.0` | `8.0` |
| 2 | `10.0 0.0` | `4.0` |
| 3 | `7.0 7.0` | `7.0` |

> **Dica:** antes de enviar uma solução numa olimpíada, rode **todos** os exemplos. Se um só falhar, a solução está errada. O teste de mesa é o jeito de fazer isso no papel.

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
- Problemas de **olimpíada** descrevem com exatidão a entrada, a saída, as restrições e os exemplos. Um algoritmo só está certo se acertar **todos** os exemplos.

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

**4.** Resposta possível:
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

**5.** Resposta possível:

| Etapa | Escalação do time de futsal |
| --- | --- |
| Decomposição | Ver quem está disponível, escolher o goleiro, escolher os 4 jogadores de linha, definir os reservas. |
| Padrões | Para cada posição, o critério é parecido: escolher quem joga melhor naquela posição entre os disponíveis. |
| Abstração | Não importam o nome do tênis nem a cor da camisa; importam disponibilidade e posição. |
| Algoritmo | 1. Listar quem está disponível. 2. Escolher 1 goleiro. 3. Escolher 4 jogadores de linha. 4. Os demais ficam como reservas. 5. Divulgar a escalação. |

**6.**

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

**7.**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler preco, valorPago/]
    B --> C["troco <- valorPago - preco"]
    C --> D[/Mostrar troco/]
    D --> E([Fim])
```

**8.** Os dois erros: (1) a média é calculada **antes** de ler `p2`, então `p2` ainda está vazio no cálculo; (2) o algoritmo **nunca mostra** a média (falta a saída). No teste de mesa, ao chegar em `media <- (p1 + p2) / 2`, a coluna `p2` está em branco. Versão corrigida:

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

**9.** Resposta possível:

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

**10.** Resposta esperada: discordar. Um **algoritmo** é a sequência de passos que resolve o problema, e pode ser escrito em português, em pseudocódigo ou em fluxograma. Um **programa** é esse algoritmo escrito em uma **linguagem de programação**, seguindo a **sintaxe** dela, para que o computador consiga executá-lo. O mesmo algoritmo pode virar programas diferentes em Portugol ou em JavaScript. E um programa pode estar com a sintaxe certa e a **semântica** errada, quando o algoritmo por trás dele está errado (como a média de 17.67 do Caio).

**11.**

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

Comentário: os exemplos 2 e 3 dão 0 e 200. O exemplo 2 testa o caso de **limite** (nada a somar), um tipo de exemplo que as olimpíadas adoram. Não esqueça que a multiplicação é feita antes da soma.

**12.**

```text
algoritmo Interclasse
inicio
    leia V
    leia E
    leia D
    pontos <- 3 * V + E
    escreva pontos
fim
```

Conferência: 3 × 5 + 2 = 17; 3 × 0 + 4 = 4; 0. Comentário: o valor de *D* é lido mas não entra na conta, porque derrota vale 0. Isso é **abstração** (seção 1.2): o dado existe na entrada, mas não importa para o resultado. Mesmo assim ele precisa ser lido, porque faz parte da entrada descrita no problema.

**13.**

```text
algoritmo NotaComPeso
inicio
    leia P1
    leia P2
    final <- (2 * P1 + 3 * P2) / 5
    escreva final
fim
```

Conferência: (10 + 30) / 5 = 8.0; (20 + 0) / 5 = 4.0; (14 + 21) / 5 = 7.0. Comentário: sem os parênteses, o algoritmo dividiria só o `3 * P2` por 5. É o mesmo erro do Caio no teste de mesa deste capítulo.
