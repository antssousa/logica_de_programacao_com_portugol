# Gabarito comentado – Capítulo 1 – Algoritmos e pensamento computacional

**Prática guiada (seção 1.6).**

a) Entrada: a quantidade de ingressos vendidos. Saída: o total arrecadado.

b) As lacunas são `quantidade` e `total`:

```text
algoritmo Ingressos
inicio
    leia quantidade
    total <- quantidade * 5.00
    escreva total
fim
```

c) A previsão é 20.00.

| Passo | Instrução | quantidade | total | Saída |
| --- | --- | --- | --- | --- |
| 1 | `leia quantidade` | 4 | | |
| 2 | `total <- quantidade * 5.00` | 4 | 20.00 | |
| 3 | `escreva total` | 4 | 20.00 | 20.00 |

d) Resposta possível:

```text
algoritmo IngressosDoisPrecos
inicio
    leia estudantes
    leia visitantes
    total <- estudantes * 5.00 + visitantes * 8.00
    escreva total
fim
```

| Passo | Instrução | estudantes | visitantes | total | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `leia estudantes` | 4 | | | |
| 2 | `leia visitantes` | 4 | 2 | | |
| 3 | `total <- ...` | 4 | 2 | 36.00 | |
| 4 | `escreva total` | 4 | 2 | 36.00 | 36.00 |

Conferência de cabeça: 4 × 5.00 = 20.00 e 2 × 8.00 = 16.00, total 36.00.

**Para pensar.** A tela mostra 8 e 5. Teste de mesa:

| Passo | Instrução | a | b |
| --- | --- | --- | --- |
| 1 | `a <- 5` | 5 | |
| 2 | `b <- 3` | 5 | 3 |
| 3 | `a <- a + b` | 8 | 3 |
| 4 | `b <- a - b` | 8 | 5 |
| 5 | `escreva a, b` | 8 | 5 |

Quem respondeu "8 e 2" usou o valor antigo de `a` (5) no passo 4. Mas no passo 3 o `a` já passou a valer 8. Um nome guarda só o último valor que recebeu. Repare também que os valores de `a` e `b` foram trocados (5 e 3 viraram 8 e 5, e um passo `a <- a - b` completaria a troca: `a` voltaria a 3). Guarde essa ideia: ela volta quando você estudar variáveis, no capítulo 3.

**Exercício 1.1**

a) Sim: passos finitos, bem definidos e com resultado (o miojo pronto).
b) Não: não diz quais passos seguir; não é bem definido.
c) Sim: passos ordenados com um resultado (o móvel montado).
d) Não: os números naturais não acabam, então o algoritmo nunca terminaria; não é finito.

**Exercício 1.2**

| Problema | Entrada | Processamento | Saída |
| --- | --- | --- | --- |
| a) Troco | Preço e valor pago | troco = valor pago − preço | Troco |
| b) Celsius → Fahrenheit | Temperatura em °C | F = C × 9 / 5 + 32 | Temperatura em °F |
| c) Gols no campeonato | Gols de cada jogo | Somar os gols de todos os jogos | Total de gols |

Comentário: no item c, o número de jogos pode mudar de um campeonato para outro. Somar uma quantidade variável de valores exige repetição, assunto do capítulo 9; por enquanto basta identificar as três partes.

**Exercício 1.3**

a) Início ou fim.
b) Receber ou mostrar um dado.
c) Calcular ou guardar um valor.
d) Fazer uma pergunta de sim ou não.

**Exercício 1.4** O dedo sai pela seta Sim, porque 7.0 é maior ou igual a 7. A tela mostra Aprovada.

| Passo | Símbolo do fluxograma | media | media >= 7? | Saída na tela |
| --- | --- | --- | --- | --- |
| 1 | Início | | | |
| 2 | Ler media | 7.0 | | |
| 3 | Losango `media >= 7?` | 7.0 | Sim | |
| 4 | Mostrar 'Aprovada' | 7.0 | | Aprovada |
| 5 | Fim | 7.0 | | |

Comentário: 7.0 é o valor de fronteira. Se o fluxograma tivesse `media > 7` por engano, a Bia com 7.0 iria para a recuperação. Esse tipo de erro só aparece quando se testa exatamente o limite.

**Exercício 1.5** Resposta possível: compilar é traduzir o código para outra representação, como linguagem de máquina, bytecode ou outra linguagem. Interpretar é executar as instruções de um programa, fazendo as contas e mostrando as mensagens que ele pede.

a) Um compilador pode gerar bytecode (como o do Java) ou código em outra linguagem, e o resultado pode ficar só na memória, sem virar um arquivo executável.
b) Muitos interpretadores analisam o programa inteiro antes de começar; nesse caso, um erro de escrita na última linha impede até a primeira de ser executada.
c) As duas estratégias costumam ser combinadas: o Java compila para bytecode e a JVM interpreta e compila trechos durante a execução; o Python traduz para bytecode e o interpreta.

Comentário: aceite respostas que mostrem que "compilada" e "interpretada" descrevem a ferramenta usada, e não uma propriedade fixa da linguagem.

**Exercício 1.6** Resposta possível: o Portugol é uma pseudolinguagem porque parece um pseudocódigo em português, mas tem regras exatas o bastante para ser executado. Vantagem: os comandos e as mensagens de erro estão em português e a sintaxe é simples, então dá para se concentrar na lógica. Diferença de finalidade: o Portugol foi criado para ensinar, enquanto Python e JavaScript são usados para construir sistemas reais (Python em ciência de dados e automação, JavaScript nas páginas web).

Comentário: aceite outras vantagens e diferenças, desde que coerentes com a seção 1.8.

**Exercício 1.7**

a) A linha de Python, `total = preco * quantidade`, porque usa palavras e uma conta escrita como na matemática. As outras duas exigem conhecer o processador.
b) Porque cada arquitetura de processador tem o seu próprio conjunto de instruções: a sequência de 0 e 1 que significa uma operação no x86 não significa a mesma coisa no ARM.
c) Resposta possível: o código é mais fácil de ler e de corrigir, e uma linha pode fazer o trabalho de muitas instruções de máquina. Outra resposta aceitável: o mesmo programa pode rodar em processadores diferentes, desde que exista uma ferramenta para cada um.

**Exercício 1.8** Resposta possível:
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

**Exercício 1.9** Resposta possível:

| Prática | Escalação do time de futsal |
| --- | --- |
| Decomposição | Separar os 9 inscritos em quem prefere o gol e quem prefere a linha, escolher o goleiro, escolher os 4 jogadores de linha, definir os reservas. |
| Reconhecimento de padrões | Escolher o goleiro e escolher os jogadores de linha são a mesma tarefa: olhar quem prefere aquela posição e escolher entre eles. |
| Abstração | Importam a posição preferida de cada aluno e se ele vai estar no jogo. O nome do tênis e a cor da camisa não mudam nada. |
| Elaboração do algoritmo | 1. Listar os inscritos que vão estar no jogo. 2. Separar quem prefere o gol. 3. Escolher 1 goleiro entre eles (se ninguém preferir, perguntar quem aceita). 4. Escolher 4 jogadores entre os que preferem a linha. 5. Os demais ficam como reservas. 6. Divulgar a escalação. |

Comentário: não há uma escalação "certa". Aceite qualquer plano que use as quatro práticas e justifique as escolhas (sorteio, revezamento, quem joga melhor). Um bom plano prevê o caso em que ninguém prefere o gol ou em que faltam jogadores de linha.

**Exercício 1.10**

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

Com preço e quantia iguais a 6.00:

| Passo | Instrução | preco | valorPago | troco | Saída |
| --- | --- | --- | --- | --- | --- |
| 1 | `leia preco` | 6.00 | | | |
| 2 | `leia valorPago` | 6.00 | 6.00 | | |
| 3 | `troco <- valorPago - preco` | 6.00 | 6.00 | 0.00 | |
| 4 | `escreva troco` | 6.00 | 6.00 | 0.00 | 0.00 |

Comentário: um erro comum é escrever `preco - valorPago`, que dá −2.50 no primeiro teste. O teste de mesa mostra o problema na hora. O segundo teste confere a fronteira: quem paga o valor exato recebe troco zero.

**Exercício 1.11**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler preco, valorPago/]
    B --> C["troco <- valorPago - preco"]
    C --> D[/Mostrar troco/]
    D --> E([Fim])
```

**Exercício 1.12**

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

Comentário: `derrotas` é lido mas não entra na conta, porque derrota vale 0. Isso é abstração (seção 1.2): o dado existe, mas não muda o resultado. Uma turma que ainda não jogou tem 0 vitórias, 0 empates e 0 derrotas, e o algoritmo mostra 0.

**Exercício 1.13** Os dois erros: (1) a média é calculada antes de ler `p2`; (2) o algoritmo nunca mostra a média (falta a saída). No teste de mesa, ao chegar em `media <- (p1 + p2) / 2`, a célula de `p2` está vazia: `p2` ainda não recebeu valor, e não dá para supor que ele valha zero. A conta não pode ser feita nesse passo. E ao chegar ao `fim`, a coluna Saída continua vazia. Versão corrigida:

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

**Exercício 1.14** Resposta possível:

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

Conferência: com 0, 1, 2 e 3 fases, a saída é 0, 1, 2 e 13. O bônus entra uma única vez, só quando `fases` vale 3. Comentário: o `se ... entao ... fimse` aqui é o pseudocódigo do quadro da seção 1.4. A forma exata no Portugol Studio aparece no capítulo 6.

**Exercício 1.15** Resposta esperada: discordar. Um algoritmo é a descrição da solução, e pode estar em português, em pseudocódigo ou num fluxograma. Um programa é a implementação de um ou mais algoritmos numa linguagem de programação, seguindo as regras dela, para que o computador consiga executá-lo. O mesmo algoritmo pode virar programas diferentes em Portugol ou em JavaScript. No algoritmo do Caio, `media <- nota1 + nota2 + nota3 / 3` não tem erro de sintaxe: está escrito dentro das regras e cada operação tem um significado bem definido. O erro é de lógica: a conta escrita não é a da média e dá 17.67. Um erro de sintaxe seria, por exemplo, abrir um parêntese e não fechar.

Comentário: avalie se o aluno distingue as ideias, e não se repete os termos. Aceite a resposta que concorda com o Caio só se ela trouxer argumentos e mostrar a diferença entre erro de sintaxe e erro de lógica.

**Exercício 1.16**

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

Sem os parênteses, o algoritmo calcularia `2 * p1 + (3 * p2 / 5)` = 10 + 6 = 16.0, uma nota impossível. É o mesmo erro do Caio no Teste 2.

### Treino olímpico

**Problema 1.** São necessárias 7 travessias. Uma solução:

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

Outra solução, também com 7 travessias, troca a ordem do cachorro e do milho: `leva galinha`, `volta sozinho`, `leva milho`, `traz galinha`, `leva cachorro`, `volta sozinho`, `leva galinha`. As duas estão certas.

Comentário: a galinha é o item problemático, porque não pode ficar sozinha com nenhum dos outros. Por isso ela vai primeiro e volta no passo 4. Por que não dá com menos? São pelo menos 3 idas com item e 2 voltas entre elas, ou seja, 5 travessias. Mas a primeira ida tem que levar a galinha (qualquer outra escolha deixa um par perigoso sozinho), e a segunda ida, com o cachorro ou com o milho, deixa esse item com a galinha na margem de destino assim que o Caio voltar. Por isso o Caio precisa trazer a galinha de volta, o que soma mais 2 travessias: 7 ao todo. A ideia de "desfazer um passo para conseguir avançar" volta em vários problemas de olimpíada.

**Problema 2.** A ordem é `Eva Ana Davi Bia Caio`.

Teste de mesa (posição 1 = primeiro da fila):

| Passo | Pista usada | O que se conclui | Posições ainda livres |
| --- | --- | --- | --- |
| 1 | Pista 1 | Caio está na posição 5. | 1, 2, 3, 4 |
| 2 | Pista 3 | Ana não está na 1 nem na 4 (ao lado do Caio). Ana está na 2 ou na 3. | 1, 2, 3, 4 |
| 3 | Pista 4 | Eva está à frente do Davi, então o Davi não é o primeiro. Pela pista 2, Davi e Bia ocupam 2-3 ou 3-4. | 1, 2, 3, 4 |
| 4 | Pistas 2 e 3 | Se Davi e Bia ficassem em 2-3, sobrariam 1 e 4 para Ana e Eva, mas Ana não pode ficar em nenhuma das duas. Então Davi está na 3 e Bia na 4. | 1, 2 |
| 5 | Pista 3 | Ana não é a primeira, então Ana está na 2. | 1 |
| 6 | (sobrou) | Eva está na 1. Confere com a pista 4: Eva (1) está à frente de Davi (3). | nenhuma |

Problema preparatório (exemplo 1): com Ana logo à frente do Caio, as opções são Ana-Caio nas posições 1-2 (Bia seria a última, o que é proibido) ou 2-3 (Bia na 1). Saída: `Bia Ana Caio`.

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

Os exemplos 2 e 3 dão 0 e 200, e o limite máximo, *F* = 1000 e *P* = 100, dá 1500. O exemplo 2 testa o caso de limite (nada a somar), um tipo de exemplo muito comum nas olimpíadas. Repare que a multiplicação é feita antes da soma, como na matemática. Quando você aprender `leia` no capítulo 5, vai transformar este pseudocódigo num programa que pode ser enviado a um juiz de olimpíada.
