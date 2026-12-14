# Gabarito comentado – Capítulo 1 – Algoritmos e pensamento computacional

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
| b) Celsius → Fahrenheit | Temperatura em °C | F = C × 1,8 + 32 | Temperatura em °F |
| c) Gols no campeonato | Gols de cada jogo | Somar os gols de todos os jogos | Total de gols |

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
| 5 | Fim | | | |

Comentário: 7.0 é o valor de fronteira. Se o fluxograma tivesse `media > 7` por engano, a Bia com 7.0 iria para a recuperação. Esse tipo de erro só aparece quando se testa exatamente o limite.

**Exercício 1.5**

a) C.
b) I.
c) I.
d) I.
e) C.

Comentário: no item c, o interpretador executa as primeiras linhas normalmente e só para quando chega à linha com erro. No item e, o compilador confere o programa inteiro antes de gerar o executável, então um único erro impede tudo.

**Exercício 1.6** Resposta possível: o Portugol é uma pseudolinguagem porque é um pseudocódigo em português com regras exatas, criado para ensinar, e não para fazer programas profissionais. Vantagem: os comandos e as mensagens de erro estão em português, e a sintaxe é simples, então dá para se concentrar na lógica. O que ele não oferece: não é usado em empresas, não tem as bibliotecas de Python (para dados e inteligência artificial, por exemplo) e não roda dentro de uma página web, como o JavaScript.

Comentário: aceite outras vantagens e limitações, desde que coerentes com a seção 1.8.

**Exercício 1.7** Resposta possível:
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

**Exercício 1.8** Resposta possível:

| Etapa | Escalação do time de futsal |
| --- | --- |
| Decomposição | Ver quem está disponível, escolher o goleiro, escolher os 4 jogadores de linha, definir os reservas. |
| Padrões | Para cada posição, o critério é parecido: escolher quem joga melhor naquela posição entre os disponíveis. |
| Abstração | Não importam o nome do tênis nem a cor da camisa; importam disponibilidade e posição. |
| Algoritmo | 1. Listar quem está disponível. 2. Escolher 1 goleiro. 3. Escolher 4 jogadores de linha. 4. Os demais ficam como reservas. 5. Divulgar a escalação. |

**Exercício 1.9**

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

**Exercício 1.10**

```mermaid
flowchart TD
    A([Início]) --> B[/Ler preco, valorPago/]
    B --> C["troco <- valorPago - preco"]
    C --> D[/Mostrar troco/]
    D --> E([Fim])
```

**Exercício 1.11**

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

Comentário: `derrotas` é lido mas não entra na conta, porque derrota vale 0. Isso é abstração (seção 1.2): o dado existe, mas não muda o resultado.

**Exercício 1.12** Os dois erros: (1) a média é calculada antes de ler `p2`, então `p2` ainda está vazio no cálculo; (2) o algoritmo nunca mostra a média (falta a saída). No teste de mesa, ao chegar em `media <- (p1 + p2) / 2`, a coluna `p2` está em branco. Versão corrigida:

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

**Exercício 1.13** Resposta possível:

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

**Exercício 1.14** Resposta esperada: discordar. Um algoritmo é a sequência de passos que resolve o problema, e pode ser escrito em português, em pseudocódigo ou em fluxograma. Um programa é esse algoritmo escrito em uma linguagem de programação, seguindo a sintaxe dela, para que o computador consiga executá-lo. O mesmo algoritmo pode virar programas diferentes em Portugol ou em JavaScript. E um programa pode estar com a sintaxe certa e a semântica errada, quando o algoritmo por trás dele está errado (como a média de 17.67 do Caio).

**Exercício 1.15**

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

### Treino olímpico

**Problema 1.** São necessárias 7 travessias:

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

Os exemplos 2 e 3 dão 0 e 200. O exemplo 2 testa o caso de limite (nada a somar), um tipo de exemplo muito comum nas olimpíadas. Repare que a multiplicação é feita antes da soma, como na matemática. Quando você aprender `leia` no capítulo 5, vai transformar este pseudocódigo num programa que pode ser enviado a um juiz de olimpíada.
