# Apresentação

Este livro ensina a programar desde o começo. Ele foi escrito para quem nunca escreveu um programa: estudantes do ensino médio e técnico, calouros de cursos de computação e qualquer pessoa que queira entender como se ensina um computador a resolver um problema. Não é preciso saber nada de programação nem de matemática além das quatro operações.

A linguagem usada na maior parte do livro é o Portugol, com o Portugol Studio. Os comandos são palavras em português (`escreva`, `leia`, `se`, `enquanto`), então você gasta a energia aprendendo a pensar o programa, e não decorando palavras em inglês. Na última parte, a mesma lógica é levada para o JavaScript e termina numa página web que funciona no navegador.

Ao longo dos capítulos, você vai acompanhar a Turma 1A. A professora Helena propõe os problemas, a Bia costuma encontrar o caminho e o Caio comete os erros que quase todo iniciante comete. Muitos exemplos fazem parte de um mesmo projeto, o sistema de notas da turma, que cresce a cada capítulo.

## Como cada capítulo está organizado

Todos os capítulos seguem a mesma ordem, para que você saiba onde encontrar cada coisa:

- Objetivos de aprendizagem: o que você será capaz de fazer no fim do capítulo.
- Situação-problema: um problema da Turma 1A que o conteúdo do capítulo resolve.
- Explicação do conteúdo, em seções numeradas (9.1, 9.2...), com exemplos completos. Cada exemplo vem seguido da saída que ele mostra e de uma explicação das linhas mais importantes.
- Testes de mesa: tabelas que acompanham, passo a passo, o valor de cada variável e o que aparece na tela.
- Erros comuns: os enganos mais frequentes, quase sempre cometidos pelo Caio, e como corrigi-los.
- Para pensar: um programa curto para você prever o resultado antes de executar.
- Exercícios sugeridos, em três níveis: fixação, aplicação e desafio.
- Treino olímpico: problemas no formato da Olimpíada Brasileira de Informática (OBI).
- Resumo do capítulo, em tópicos, para revisar depois.

Os exercícios são numerados com o número do capítulo. O Exercício 9.3 é o terceiro exercício do capítulo 9. Exemplos, figuras e seções seguem a mesma regra.

## O caminho do livro

### Parte I – Primeiros passos

O capítulo 1 apresenta os algoritmos e o pensamento computacional. Você vai descrever a solução de um problema em linguagem natural, em pseudocódigo e em fluxograma, separar entrada, processamento e saída e entender o que é uma linguagem de programação.

O capítulo 2 instala o Portugol Studio (ou abre a versão web) e mostra a estrutura de todo programa. Os primeiros programas usam o `escreva` para mostrar textos organizados no console.

O capítulo 3 trata das variáveis, dos tipos de dados e das constantes. A analogia das gavetas da memória ajuda a entender o que acontece a cada atribuição, e o teste de mesa aparece pela primeira vez.

O capítulo 4 apresenta os operadores aritméticos e a ordem em que as contas são feitas. Ele dedica atenção especial à divisão entre inteiros e ao resto da divisão, que aparecem em muitos problemas.

O capítulo 5 traz o `leia`. A partir dele, os programas recebem dados digitados pelo usuário e ganham as três etapas completas: entrada, processamento e saída.

### Parte II – Tomando decisões

O capítulo 6 apresenta os operadores relacionais e a estrutura `se ... senao`, com que o programa escolhe entre dois caminhos.

O capítulo 7 encadeia e aninha decisões e combina condições com os operadores lógicos `e`, `ou` e `nao`, usando tabelas-verdade para testar cada combinação.

O capítulo 8 apresenta o `escolha`, usado para montar menus de opções, e mostra o que acontece quando se esquece o `pare`.

### Parte III – Repetindo tarefas

O capítulo 9 começa as repetições com o `enquanto`. Contadores, acumuladores, valores sentinela e flags resolvem problemas como a média de uma turma de qualquer tamanho.

O capítulo 10 apresenta o `faca-enquanto`, que executa o bloco pelo menos uma vez. Ele é usado para repetir menus e para pedir de novo um dado digitado errado.

O capítulo 11 apresenta o `para`, os laços aninhados e a busca do maior e do menor valor de uma série. No fim, você compara as três estruturas de repetição e escolhe a mais adequada a cada problema.

### Parte IV – Organizando dados e código

O capítulo 12 apresenta os vetores, que guardam muitos valores do mesmo tipo numa só variável. Com eles, dá para listar as notas acima da média, guardar nomes e notas lado a lado e contar frequências.

O capítulo 13 passa para as matrizes, que organizam dados em linhas e colunas, como o boletim da turma com as notas dos quatro bimestres.

O capítulo 14 apresenta as bibliotecas do Portugol Studio, com funções prontas de matemática, de texto, de sorteio e de conversão, e mostra como percorrer uma cadeia caractere por caractere.

O capítulo 15 divide os programas em funções, com e sem parâmetros e com e sem retorno. Ele também explica a diferença entre passagem por valor e por referência.

### Parte V – De Portugol para JavaScript

O capítulo 16 executa os primeiros programas em JavaScript, no console do navegador e no Node.js, e traduz para essa linguagem os programas sequenciais feitos em Portugol.

O capítulo 17 traduz as decisões e as repetições e explica por que, em JavaScript, se compara com `===`.

O capítulo 18 trata dos arrays, das matrizes como arrays de arrays e das funções, incluindo a sintaxe de seta.

O capítulo 19 leva o JavaScript para dentro de uma página HTML. O programa passa a ler campos de texto, responder a cliques e mostrar o resultado na própria página.

O capítulo 20 junta tudo num projeto final: o sistema de notas da turma é planejado em Portugol e construído, etapa por etapa, como uma página web.

Os apêndices servem de consulta rápida: a sintaxe do Portugol (A), a correspondência entre Portugol e JavaScript (B), as mensagens de erro mais comuns do Portugol Studio e o que elas querem dizer (C) e um roteiro de treino para a OBI (D).

## Convenções usadas no livro

O código aparece em fonte de largura fixa, sobre fundo cinza e com uma barra à esquerda:

```portugol
programa {
	funcao inicio() {
		escreva("Olá, Turma 1A!\n")
	}
}
```

O que o programa mostra no console aparece numa caixa branca com o rótulo Saída. Quando o programa lê dados do teclado, os valores digitados aparecem dentro da saída, como no console do Portugol Studio:

```saida
Olá, Turma 1A!
```

Alguns códigos têm erros de propósito, para você aprender a reconhecer a mensagem e corrigir o programa. O texto sempre avisa quando é esse o caso.

No meio das explicações, três tipos de destaque chamam a sua atenção:

> **Dica:** um atalho, uma boa prática ou um jeito mais simples de fazer a mesma coisa.

> **Atenção:** um erro fácil de cometer ou um detalhe que muda o resultado do programa.

> **Curiosidade:** uma informação a mais, que amplia o assunto mas não é necessária para seguir adiante.

## Como ler um problema de olimpíada

Os problemas do Treino olímpico seguem o formato da OBI. Cada um conta uma pequena história e depois diz, separadamente, a tarefa, a entrada (o que o programa lê e em que ordem), a saída (exatamente o que deve ser mostrado), as restrições (os limites dos valores) e alguns exemplos de entrada e saída.

Nesses problemas, o programa não mostra mensagens como "Digite um número": ele lê os valores e mostra só o que o enunciado pede, porque a correção é automática e compara a saída caractere por caractere. Antes de enviar uma solução, confira se ela produz exatamente a saída dos exemplos. Nos capítulos 1 a 4, que ainda não têm o `leia`, os problemas são desafios de lógica ou usam valores fixos no código.

## Códigos e respostas dos exercícios

As respostas dos exercícios sugeridos, do Para pensar e dos problemas do Treino olímpico não estão impressas no livro. Elas ficam num gabarito comentado, publicado à parte, com a solução, a explicação e um teste de mesa de cada problema olímpico. Os códigos dos exemplos, prontos para abrir no Portugol Studio (arquivos `.por`) e no navegador, ficam no mesmo endereço:

TROCAR: endereço definitivo dos códigos e do gabarito

Tente resolver cada exercício antes de consultar a resposta. Errar e descobrir o motivo do erro faz parte do aprendizado, e é exatamente o que o teste de mesa ajuda a fazer.
