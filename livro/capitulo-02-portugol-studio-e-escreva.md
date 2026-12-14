# Capítulo 2 – Conhecendo o Portugol Studio e o comando escreva

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. Instalar o Portugol Studio, ou abrir a versão web, e executar um programa.
2. Identificar as partes obrigatórias de um programa: `programa`, `funcao inicio()` e as chaves.
3. Escrever programas que mostram textos no console com `escreva`, usando `\n` e `\t` para organizar a saída.
4. Documentar um programa com comentários `//` e `/* */`.
5. Interpretar uma mensagem de erro de sintaxe e corrigir o código.

---

## Situação-problema: o cabeçalho do boletim

No capítulo 1, a turma 1A aprendeu a escrever o algoritmo da média no papel. Hoje a professora Helena chegou com uma novidade:

> — A partir de agora, o algoritmo de vocês vai virar programa de verdade. E o primeiro pedido é simples: quero que o computador mostre na tela o cabeçalho do boletim da turma, assim:

```saida
==============================
  BOLETIM ESCOLAR - TURMA 1A
==============================
Disciplina:     Lógica de Programação
Professora:     Helena
Bimestre:       1º
```

A Bia abriu o computador do laboratório e perguntou:

> — Professora, onde eu escrevo isso? No Word?

> — No Word, você escreve um documento para alguém ler. Hoje você vai escrever instruções, e o computador vai executá-las. Uma delas manda mostrar esse texto. Para isso, vamos usar o Portugol Studio.

O Caio, do lado, já digitou tudo numa linha só e clicou em vários botões. Apareceu uma mensagem vermelha. Ele olhou para a Bia:

> — Quebrei o computador?

Não quebrou. Neste capítulo, você vai aprender a instalar e usar o Portugol Studio, escrever o seu primeiro programa, organizar a saída em linhas e colunas e, principalmente, entender o que aquelas mensagens vermelhas querem dizer.

---

## 2.1 Instalando o Portugol Studio

O Portugol Studio é um ambiente de programação gratuito, feito na Universidade do Vale do Itajaí (Univali) para quem está aprendendo. Ele junta, num só programa, um editor (onde você escreve), um núcleo que confere, traduz e executa o que você escreveu (seção 1.8) e um console (onde aparece o resultado).

Você tem duas opções.

### Opção 1: instalar no computador

1. Acesse o site oficial: <https://univali-lite.github.io/Portugol-Studio/>. O botão Download baixa o instalador para Windows; o link Outras Versões leva à página de versões, <https://github.com/UNIVALI-LITE/Portugol-Studio/releases>. Use a versão mais recente (em dezembro de 2026, a 2.7.5).
2. **Windows:** baixe o arquivo `.exe`, execute-o e clique em Avançar até terminar.
3. **Linux:** baixe o arquivo `linux-x64.run.zip` (computadores de 64 bits) ou `linux.run.zip`, descompacte e execute o arquivo `.run` que estava dentro dele. As instruções de cada versão estão na página de versões.
4. **macOS:** baixe o arquivo `.dmg`, abra-o e arraste o Portugol Studio para a pasta Aplicativos. O próprio site avisa que versões recentes do macOS podem ter problemas; se o programa não abrir, use a versão web (opção 2).
5. Abra o Portugol Studio pelo menu de programas.

> **Atenção:** o Portugol Studio é feito em Java. Se, ao abrir, aparecer um aviso sobre o Java, peça ajuda ao professor ou ao técnico do laboratório, ou use a versão web enquanto isso.

### Opção 2: usar no navegador

Se você não pode instalar programas (no celular, num computador da biblioteca ou num Chromebook), use a versão web, o Portugol Webstudio: <https://portugol.dev/>. Ela usa a mesma linguagem, roda no navegador e não precisa de instalação. Na tela inicial, Novo arquivo abre o editor já com o esqueleto do programa que você vai conhecer na seção 2.3.

![Figura 2.1 – O Portugol Webstudio, no navegador: a tela inicial e o editor com um arquivo novo.](figuras/cap02-webstudio.png){.captura}

> **Dica:** na versão web, as abas abertas ficam guardadas só naquele navegador. Se você limpar os dados do navegador ou trocar de computador, elas somem. Por isso, no fim de cada aula, clique em Salvar: o programa vai para o seu computador como um arquivo `.por`. Na aula seguinte, Abrir arquivo traz o programa de volta.

> **Curiosidade:** os arquivos do Portugol Studio terminam em `.por`, e as duas versões abrem os mesmos arquivos. Os exemplos deste livro também estão disponíveis em arquivos `.por`; o endereço está na Apresentação.

---

## 2.2 Tour pela interface

Ao abrir o Portugol Studio, você vê a tela inicial, com botões para criar um arquivo novo, abrir um arquivo salvo, pedir ajuda e instalar plugins, e uma lista de exemplos prontos. Clique em Novo Arquivo (ou no + ao lado das abas) e o editor aparece com um programa pronto.

![Figura 2.2 – A tela inicial do Portugol Studio 2.7.5.](figuras/cap02-studio-inicio.png){.captura .meia}

![Figura 2.3 – A tela de programação do Portugol Studio, com as quatro áreas numeradas.](figuras/cap02-studio-editor.png){.captura}

A tela de programação tem quatro áreas principais:

| Área | Para que serve |
| --- | --- |
| 1. Editor | O espaço grande onde você escreve o código. As palavras da linguagem aparecem coloridas. |
| 2. Barra de botões | A coluna à esquerda: executar (o triângulo), depurar (executar passo a passo), parar, salvar, salvar como, abrir e ajuda. |
| 3. Console | A parte de baixo da tela. É aqui que aparece o que o programa mostra e onde o usuário vai digitar quando o programa pedir. |
| 4. Painel Utilitários | O painel à direita. Em cima, as bibliotecas (capítulo 14); embaixo, a árvore do programa, que lista funções, variáveis e constantes. Ainda vai ficar quase vazia, mas será útil a partir do capítulo 3. |

Mais dois detalhes que ajudam no dia a dia:

- Cada programa aberto fica numa aba, como num navegador. Se aparecer um `*` no nome da aba, o programa tem alterações não salvas.
- Ao lado da aba Console fica a aba Mensagens, onde o Portugol Studio avisa sobre erros no código (seção 2.7).

> **Dica:** salve o programa logo no início (botão Salvar) com um nome sem espaço e sem acento, como `cabecalho_boletim.por`. Depois, salve de novo a cada alteração importante.

---

## 2.3 A estrutura de um programa

Os programas deste capítulo têm todos o mesmo esqueleto. Ele já aparece pronto quando você cria um arquivo novo:

```portugol
programa {
	funcao inicio() {

	}
}
```

Pense numa escola:

- `programa { ... }` é o prédio inteiro. Tudo que faz parte do programa fica dentro dessas chaves.
- `funcao inicio() { ... }` é a sala onde a aula começa. Quando você clica em Executar, o computador vai direto para essa sala e executa, de cima para baixo, os comandos que estão dentro dela. A função `inicio` é o ponto de entrada do programa. No capítulo 15, você vai criar outras funções, e elas só serão executadas quando forem chamadas.

![Figura 2.4 – O esqueleto do programa: um bloco dentro do outro.](figuras/cap02-estrutura-programa.svg)

Nenhuma das partes abaixo pode faltar:

| Parte | O que significa |
| --- | --- |
| `programa` | Avisa que o arquivo é um programa em Portugol. |
| `{`  | Abre o bloco do programa. |
| `funcao` | Palavra que declara uma função (um bloco de comandos com nome). |
| `inicio` | Nome da função por onde a execução começa. Precisa ser exatamente `inicio`, sem acento. |
| `()` | Parênteses obrigatórios depois do nome de toda função. |
| `{`  | Abre o bloco da função. |
| `}`  | Fecha o bloco da função `inicio`. |
| `}`  | Fecha o bloco do programa. |

> **Atenção:** toda chave que abre `{` precisa de uma chave que fecha `}`. Repare na indentação (o recuo para a direita): o que está dentro de um bloco fica um passo mais para dentro. O computador não exige isso, mas a indentação mostra, só de olhar, onde cada bloco começa e termina. Neste livro, a chave que abre fica no fim da linha do comando (`programa {`, `funcao inicio() {`), e a chave que fecha fica sozinha, alinhada com o começo desse comando.

---

## 2.4 Seu primeiro programa: escreva

O comando `escreva` mostra informações no console. Neste capítulo, essas informações são textos. O texto vai entre aspas duplas, e as aspas vão entre parênteses. As aspas marcam onde o texto começa e termina; elas não aparecem na tela.

**Exemplo 2.1 – Olá, mundo!**

```portugol
programa {
	funcao inicio() {
		escreva("Olá, mundo!")
	}
}
```

Ao clicar em Executar, o console mostra:

```saida
Olá, mundo!
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `programa {` | Diz ao Portugol Studio que começa aqui um programa e abre o bloco dele. |
| `funcao inicio() {` | Declara a função `inicio`, o ponto de partida da execução, e abre o bloco dela. |
| `escreva("Olá, mundo!")` | Mostra no console exatamente o que está entre as aspas: `Olá, mundo!`. As aspas não aparecem. |
| `}` | Fecha a função `inicio`. Quando a execução chega aqui, o programa termina. |
| `}` | Fecha o programa. |

O texto entre aspas tem um nome: cadeia de caracteres (ou só cadeia). O `escreva` mostra a cadeia letra por letra, exatamente como está: com acentos, espaços, maiúsculas e minúsculas. A única exceção são as sequências de escape, que começam com uma barra invertida e você vai conhecer na seção 2.5.

> **Curiosidade:** "Olá, mundo!" é um exemplo tradicional em livros e cursos de programação, em muitas linguagens.

### Prática guiada: sua primeira execução

1. No Portugol Studio, clique em Novo Arquivo. No Webstudio, clique em Novo arquivo na tela inicial.
2. Apague o que estiver dentro de `funcao inicio()` e digite o Exemplo 2.1.
3. Clique em Executar e encontre a frase no console. No Webstudio, ela aparece no painel Saída, embaixo do editor.
4. Troque `Olá, mundo!` por `Olá, turma 1A!`. Antes de executar, escreva no caderno o que você acha que vai aparecer.
5. Execute de novo e compare com a sua previsão.
6. Salve o programa como `ola_mundo.por`. No Webstudio, o botão Salvar baixa o arquivo para o seu computador.

### Vários comandos escreva

Um programa pode ter quantos `escreva` você quiser. Eles são executados de cima para baixo, um depois do outro.

**Exemplo 2.2 – Três comandos escreva**

```portugol
programa {
	funcao inicio() {
		escreva("Turma 1A")
		escreva("Lógica de Programação")
		escreva("Professora Helena")
	}
}
```

O que você espera ver? Três linhas? Execute e veja:

```saida
Turma 1ALógica de ProgramaçãoProfessora Helena
```

Saiu tudo grudado numa linha só. O `escreva` mostra o texto e deixa o cursor parado logo depois da última letra. O próximo `escreva` continua escrevendo dali. Para pular de linha, você precisa pedir. É o assunto da próxima seção.

> **Dica:** o `escreva` também aceita vários textos separados por vírgula: `escreva("Turma ", "1A")` mostra `Turma 1A`. Isso vai ser muito útil a partir do capítulo 3, quando você quiser misturar textos com valores guardados na memória.

---

## 2.5 Quebra de linha `\n` e tabulação `\t`

Dentro das aspas, algumas combinações que começam com a barra invertida `\` são sequências de escape reconhecidas pela linguagem. A sequência não aparece na tela como está escrita: o `escreva` a troca pelo caractere que ela representa.

| Sequência | Nome | O que faz | Exemplo |
| --- | --- | --- | --- |
| `\n` | Quebra de linha (*new line*) | Leva o cursor para o começo da linha de baixo, como a tecla Enter. | `escreva("A\nB")` |
| `\t` | Tabulação (*tab*) | Leva o cursor até a próxima parada de tabulação, como a tecla Tab. | `escreva("Nome:\tBia")` |
| `\\` | Barra invertida | Mostra uma barra invertida `\`. | `escreva("\\")` |
| `\"` | Aspas duplas | Mostra aspas dentro da cadeia, sem fechá-la. | `escreva("Ela disse: \"Oi\"")` |

O último exemplo mostra `Ela disse: "Oi"`. Sem a barra, a segunda aspa fecharia a cadeia antes da hora.

Corrigindo o Exemplo 2.2:

**Exemplo 2.3 – Um texto por linha**

```portugol
programa {
	funcao inicio() {
		escreva("Turma 1A\n")
		escreva("Lógica de Programação\n")
		escreva("Professora Helena\n")
	}
}
```

```saida
Turma 1A
Lógica de Programação
Professora Helena
```

O `\n` pode aparecer em qualquer lugar da cadeia, quantas vezes você quiser. Este programa mostra exatamente a mesma coisa que o Exemplo 2.3, com um único `escreva`:

```portugol
programa {
	funcao inicio() {
		escreva("Turma 1A\nLógica de Programação\nProfessora Helena\n")
	}
}
```

Duas sequências podem vir uma logo depois da outra. Dois `\n` seguidos (`\n\n`), por exemplo, deixam uma linha em branco.

> **Atenção:** no Portugol Studio, uma barra invertida `\\` encostada num `\n` dentro da mesma cadeia sai errada: `escreva("/\\\n")` mostra os caracteres `/\n` e não pula de linha. A saída é colocar o `\n` como outro item, separado por vírgula: `escreva("/\\", "\n")`. Essa forma funciona nas duas versões.

### Alinhando com `\t`

Agora, o pedido da professora Helena. A Bia quer que os valores fiquem alinhados numa coluna, mesmo que os rótulos ("Disciplina:", "Bimestre:") tenham tamanhos diferentes. Para isso, ela vai usar o `\t`. O programa também traz comentários, anotações que o computador ignora; eles são o assunto da seção 2.6.

**Exemplo 2.4 – Cabeçalho do boletim**

```portugol
programa {
	/*
	 * Cabeçalho do boletim da turma 1A.
	 * Autora: Bia
	 */
	funcao inicio() {
		// Moldura de cima e título
		escreva("==============================\n")
		escreva("  BOLETIM ESCOLAR - TURMA 1A\n")
		escreva("==============================\n")

		// Rótulos e valores, alinhados com \t
		escreva("Disciplina:\tLógica de Programação\n")
		escreva("Professora:\tHelena\n")
		escreva("Bimestre:\t1º\n")
	}
}
```

```saida
==============================
  BOLETIM ESCOLAR - TURMA 1A
==============================
Disciplina:     Lógica de Programação
Professora:     Helena
Bimestre:       1º
```

**Explicação dos trechos principais:**

| Linha | O que faz |
| --- | --- |
| `/* ... */` | Comentário de várias linhas: diz o que o programa faz e quem escreveu. Não aparece na tela (seção 2.6). |
| `// Moldura de cima e título` | Comentário de uma linha, para organizar o código em partes. |
| `escreva("====...====\n")` | Mostra a linha de `=` e pula para a linha de baixo. |
| `escreva("  BOLETIM ESCOLAR - TURMA 1A\n")` | Os dois espaços no começo fazem parte da cadeia. O título tem 26 caracteres e a moldura, 30: sobram 4, dois de cada lado. |
| `escreva("Disciplina:\tLógica de Programação\n")` | Mostra `Disciplina:`, salta até a próxima parada de tabulação, mostra o nome da disciplina e pula de linha. |
| `escreva("Bimestre:\t1º\n")` | `Bimestre:` é mais curto que `Disciplina:`, mas, neste caso, o `\t` salta para a mesma parada. Por isso o `1º` fica alinhado com `Helena`. |

### Como o `\t` decide a coluna

O console tem paradas de tabulação em intervalos fixos. No console do Portugol Studio, elas ficam a cada 8 colunas: nas colunas 8, 16, 24 e assim por diante, contando a partir de zero. O `\t` leva o cursor até a próxima parada depois do ponto onde ele está.

No Exemplo 2.4, `Disciplina:` e `Professora:` têm 11 caracteres e `Bimestre:` tem 9. Depois de qualquer um deles, o cursor está entre as colunas 8 e 16, então o `\t` leva todos para a coluna 16, e os valores ficam alinhados. Agora veja um caso em que isso não acontece:

**Exemplo 2.5 – Rótulos em intervalos diferentes**

```portugol
programa {
	funcao inicio() {
		escreva("Nome:\tBia\n")
		escreva("Disciplina:\tLógica\n")
	}
}
```

```saida
Nome:   Bia
Disciplina:     Lógica
```

Depois de `Nome:`, o cursor está na coluna 5, e a próxima parada é a 8. Depois de `Disciplina:`, está na coluna 11, e a próxima parada é a 16. Os valores não ficam alinhados. Para alinhar, o rótulo curto precisaria de dois `\t` (`"Nome:\t\tBia\n"`), que o levam primeiro à coluna 8 e depois à 16.

> **Atenção:** o intervalo entre as paradas depende do console. No Portugol Studio, é de 8 colunas. No Portugol Webstudio, a saída usa o tamanho da tabulação escolhido nas configurações do editor, que vem com 2 e pode ser trocado para 4 ou 8. Com 2, o cabeçalho do Exemplo 2.4 sai desalinhado. As saídas impressas neste livro seguem o Portugol Studio. Quando a saída tem que ser exata, caractere por caractere, como nas olimpíadas, use espaços.

---

## 2.6 Comentários

Comentários são anotações para quem lê o código. O computador ignora tudo que está num comentário.

| Tipo | Como escrever | Até onde vale |
| --- | --- | --- |
| De uma linha | `// texto` | Do `//` até o fim da linha. |
| De várias linhas | `/* texto */` | Do `/*` até o `*/`, mesmo que ocupe muitas linhas. |

Para que servem:

- dizer o que o programa faz e quem escreveu (no topo do arquivo);
- separar o código em partes ("moldura", "dados do aluno");
- explicar um trecho difícil;
- "desligar" um comando para testar sem ele, sem precisar apagar.

```portugol
programa {
	funcao inicio() {
		escreva("Esta linha aparece.\n")
		// escreva("Esta linha NÃO aparece, porque está comentada.\n")
		escreva("Esta também aparece.\n") // comentário no fim da linha
	}
}
```

```saida
Esta linha aparece.
Esta também aparece.
```

> **Dica:** comente o porquê, não o óbvio. `// mostra o texto` em cima de um `escreva` não ajuda ninguém. `// três espaços para centralizar na moldura` ajuda.

---

## 2.7 Lendo mensagens de erro de sintaxe

Lembra da sintaxe (capítulo 1)? São as regras de escrita da linguagem. Quando você quebra uma regra, o Portugol Studio não executa o programa: ele mostra uma mensagem na aba Mensagens, ao lado do Console, e marca a linha do problema no editor.

Uma mensagem de erro costuma trazer duas informações:

1. Onde: o número da linha e da coluna em que o Portugol Studio percebeu o problema.
2. O quê: uma descrição curta do problema, às vezes com uma sugestão de correção.

> **Atenção:** a linha da mensagem é onde o Portugol Studio percebeu o erro, e não necessariamente onde ele está. Se você esquecer a chave que fecha a função `inicio` num programa de 5 linhas, a mensagem "O escopo do programa não foi fechado corretamente" aponta a linha 6, depois do fim do arquivo. Se a linha indicada parece certa, olhe as linhas de cima.

Veja o programa que o Caio digitou. Os números à esquerda só mostram a posição de cada linha; eles não fazem parte do código.

```portugol erro numerado
programa {
	funcao inicio() {
		escreva("Turma 1A\n"
		escreva("Professora Helena\n)
	}
}
```

Ele tem dois erros:

| Linha | Problema | Correção |
| --- | --- | --- |
| 3 | Falta fechar o parêntese depois da cadeia. | `escreva("Turma 1A\n")` |
| 4 | O parêntese ficou dentro das aspas, então a cadeia não foi fechada. | `escreva("Professora Helena\n")` |

Veja o que acontece quando o Caio executa o programa e corrige um problema por vez. As mensagens abaixo são as do Portugol Studio 2.7.5.

Na primeira execução, aparece uma única mensagem, que aponta a linha 3:

> A expressão não foi iniciada corretamente. Insira o caracter '(' para corrigir o problema.

A linha está certa, mas a sugestão confunde: o `(` está lá; o que falta é o `)`. Em geral, a linha ajuda mais do que a sugestão.

Na segunda execução, depois de fechar o parêntese da linha 3, aparecem duas mensagens, as duas na linha 4. A primeira é esta:

> A expressão `''"Professora Helena\n)\n\t}\n}\n''` não era esperada neste local, remova a expressão para corrigir o problema

Repare no trecho entre apóstrofos: ele começa na aspa da linha 4 e vai até o fim do arquivo (os `\n` e `\t` ali são as quebras de linha e os recuos do código). Como a aspa de fechamento não existe, o resto do programa virou parte da cadeia.

Na terceira execução, depois de trocar a linha 4 por `escreva("Professora Helena\n")`, o programa roda e mostra:

```saida
Turma 1A
Professora Helena
```

O primeiro erro escondeu o segundo: o Portugol Studio só apontou a linha 4 depois que a linha 3 foi corrigida. Por isso, corrigir um problema por vez e executar de novo é uma boa estratégia.

> **Dica:** o editor do Portugol Studio pinta as cadeias de uma cor diferente. Se, a partir de certo ponto, o resto do código ficou todo da cor das cadeias, é um indício de aspas não fechadas. Confirme olhando a linha e a mensagem.

### Roteiro para corrigir um erro

1. Leia a mensagem inteira, devagar. Anote a linha.
2. Vá até a linha indicada e confira: aspas abertas e fechadas? Parênteses abertos e fechados? Nome do comando escrito certo?
3. Se a linha estiver certa, confira as linhas de cima e as chaves do bloco.
4. Corrija um problema e execute de novo.
5. Quando não houver mais mensagens, confira se a saída é a esperada.

---

## Testes de mesa

Nos programas deste capítulo não há contas nem valores guardados. O que muda a cada comando é o que está no console e onde está o cursor. Por isso, o teste de mesa acompanha o console. Nas tabelas, o símbolo `▌` marca a posição do cursor.

### Teste 1 – Cabeçalho com `\n`

```portugol
programa {
	funcao inicio() {
		escreva("BOLETIM\n")
		escreva("Turma: ")
		escreva("1A\n")
		escreva("Fim")
	}
}
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("BOLETIM\n")` | `BOLETIM`<br>`▌` | Linha 2, início |
| 2 | `escreva("Turma: ")` | `BOLETIM`<br>`Turma: ▌` | Linha 2, depois do espaço |
| 3 | `escreva("1A\n")` | `BOLETIM`<br>`Turma: 1A`<br>`▌` | Linha 3, início |
| 4 | `escreva("Fim")` | `BOLETIM`<br>`Turma: 1A`<br>`Fim▌` | Linha 3, depois de `Fim` |

O passo 2 é o mais importante: como `"Turma: "` não termina com `\n`, o cursor fica na mesma linha, e o `1A` do passo 3 aparece ao lado de `Turma:`. Esse é o truque para montar uma linha com vários `escreva`.

### Teste 2 – O cabeçalho do Caio

O Caio esqueceu a quebra de linha depois de `BOLETIM`:

```portugol
programa {
	funcao inicio() {
		escreva("BOLETIM")
		escreva("Turma 1A")
		escreva("\n")
		escreva("Helena")
	}
}
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("BOLETIM")` | `BOLETIM▌` | Linha 1, depois de `BOLETIM` |
| 2 | `escreva("Turma 1A")` | `BOLETIMTurma 1A▌` | Linha 1, depois de `1A` |
| 3 | `escreva("\n")` | `BOLETIMTurma 1A`<br>`▌` | Linha 2, início |
| 4 | `escreva("Helena")` | `BOLETIMTurma 1A`<br>`Helena▌` | Linha 2, depois de `Helena` |

O teste mostra exatamente onde está o problema: depois do passo 1 o cursor ficou colado em `BOLETIM`. A correção é colocar `\n` no fim da cadeia do passo 1. Repare também que um `escreva("\n")` sozinho é válido: ele só pula de linha.

### Teste 3 – Linha em branco e tabulação

```portugol
programa {
	funcao inicio() {
		escreva("Nome:\tBia\n\n")
		escreva("Nota:\t9.5\n")
	}
}
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("Nome:\tBia\n\n")` | `Nome:   Bia`<br>(linha em branco)<br>`▌` | Linha 3, início |
| 2 | `escreva("Nota:\t9.5\n")` | `Nome:   Bia`<br>(linha em branco)<br>`Nota:   9.5`<br>`▌` | Linha 4, início |

O `\n\n` do passo 1 pulou duas vezes: a primeira termina a linha de `Bia`; a segunda deixa a linha 2 vazia. O `\t` levou `Bia` e `9.5` para a mesma coluna.

> **Dica:** quando a saída do seu programa não bate com o esperado, faça este teste de mesa comando por comando. Confira as quebras de linha, os espaços, as tabulações e o texto de cada cadeia.

---

## Erros comuns

**1. Esquecer as aspas, ou fechar só uma.**
`escreva(Olá)` ou `escreva("Olá)`. Sem aspas, o Portugol Studio tenta ler `Olá` como um nome e mostra, entre outras, a mensagem: A variável "Ol" não foi declarada neste escopo. O `á` nem entra no nome, porque nomes não aceitam acento. Com uma aspa só, a cadeia nunca termina.
**Como corrigir:** toda cadeia começa e termina com aspas duplas: `escreva("Olá")`.

**2. Esquecer o parêntese ou colocá-lo dentro das aspas.**
`escreva("Olá"` ou `escreva("Olá)`.
**Como corrigir:** a ordem é sempre `escreva` + `(` + `"texto"` + `)`.

**3. Escrever o comando errado.**
O Caio escreveu `Escreva`, `escreve`, `escrever` e até `escreval` (que é de outro programa, o VisuAlg). O Portugol Studio diferencia maiúsculas de minúsculas e só conhece `escreva`.
**Como corrigir:** `escreva`, tudo minúsculo, sem acento.

**4. Colocar acento nas palavras da linguagem.**
`função início()` não funciona.
**Como corrigir:** as palavras da linguagem têm grafia fixa, sem acento: `funcao inicio()`. Os nomes que você vai criar a partir do capítulo 3 também não aceitam acento. Já as cadeias (o texto entre aspas) e os comentários podem ter acentos à vontade.

**5. Usar a barra errada.**
`"Olá/n"` mostra `Olá/n` na tela, literalmente.
**Como corrigir:** as sequências de escape usam a barra invertida: `\n` e `\t`.

**6. Esquecer de fechar uma chave.**
O programa fica com `{` a mais, e o erro aparece lá no fim do arquivo.
**Como corrigir:** conte as chaves: o número de `{` precisa ser igual ao de `}`. Contar ajuda, mas não basta, porque as chaves também precisam fechar na ordem certa: a última que abriu é a primeira que fecha. A indentação ajuda a ver qual bloco ficou aberto. Na contagem, ignore as chaves que estão dentro de cadeias ou de comentários.

**7. Escrever comandos fora da função inicio.**
O Caio colocou o `escreva` entre `programa {` e `funcao inicio()`. O Portugol Studio não aceita, porque comandos como o `escreva` só podem ficar dentro de uma função. A mensagem, porém, fala de outra coisa: "O escopo do programa não foi fechado corretamente".
**Como corrigir:** todo `escreva` deste capítulo vai entre as chaves de `funcao inicio()`.

**8. Esperar que cada escreva pule de linha sozinho.**
É o erro do Teste 2.
**Como corrigir:** termine a cadeia com `\n` sempre que quiser que o próximo texto comece na linha de baixo.

---

## Para pensar

Sem executar, escreva no caderno exatamente o que este programa mostra, incluindo linhas em branco. Use um quadradinho para cada espaço, se precisar.

```portugol
programa {
	funcao inicio() {
		escreva("A\n")
		escreva("\nB")
		escreva("C\n")
		// escreva("D\n")
		escreva("E")
	}
}
```

Depois, faça o teste de mesa e, se puder, execute no Portugol Studio para conferir.

---

## Exercícios sugeridos

### Fixação

**Exercício 2.1** Complete as lacunas da estrutura de um programa no Portugol Studio:

```text
________ {
	________ ________() {
		escreva("Oi")
	}
___
```

**Exercício 2.2** Explique, com suas palavras, o que fazem os códigos `\n` e `\t`. Dê um exemplo de uso de cada um.

**Exercício 2.3** Quais destas linhas aparecem no console e quais são comentários? Justifique.

a) `escreva("Bom dia!\n")`
b) `// escreva("Boa tarde!\n")`
c) `/* escreva("Boa noite!\n") */`
d) `escreva("// isso não é comentário\n")`

**Exercício 2.4** Para cada linha, diga se está correta ou errada. Se estiver errada, corrija.

a) `escreva("Olá, turma!")`
b) `Escreva("Olá, turma!")`
c) `escreva("Olá, turma!)`
d) `escreva(Olá, turma!)`
e) `escreva("Olá, turma!\n")`

### Aplicação

**Exercício 2.5** Faça um programa que mostre, em três linhas: seu nome, sua turma e o nome da sua escola. Os dados são escritos no próprio código, dentro das aspas; o programa não pergunta nada ao usuário.

**Exercício 2.6** A cantina da escola quer um cardápio no console. Faça um programa que mostre a saída abaixo, com todos os preços alinhados na mesma coluna. Use um ou mais `\t` depois de cada nome (veja como o `\t` decide a coluna, na seção 2.5). Se o seu console mostrar as tabulações de outro jeito, use espaços. Os nomes e os preços são escritos no próprio código.

```saida
CARDÁPIO DA CANTINA
Coxinha         R$ 5,00
Suco            R$ 4,00
Pão de queijo   R$ 3,50
```

**Exercício 2.7** Reescreva o programa abaixo usando um único comando `escreva`, sem mudar o que aparece na tela.

```portugol
programa {
	funcao inicio() {
		escreva("Segunda: Matemática\n")
		escreva("Terça: Português\n")
		escreva("Quarta: Lógica de Programação\n")
	}
}
```

**Exercício 2.8** Pegue o programa do Exemplo 2.4 e faça o boletim da sua turma, nesta ordem:

a) Troque a turma, a disciplina e o nome do professor pelos da sua turma, ajustando os espaços do título para ele continuar centralizado na moldura.
b) Acrescente no topo um comentário de várias linhas que diga para que serve o programa e quem o escreveu.
c) Acrescente um comentário de uma linha que explique uma decisão de formatação, como os espaços do título ou o uso do `\t`. Não escreva comentários que só repetem o `escreva`.
d) Antes de executar, escreva no caderno a saída que você espera. Depois, execute e compare.
e) Apague de propósito uma aspa de fechamento, execute, anote a linha e a mensagem que aparecerem e corrija.
f) Salve o programa como `boletim_turma.por`.

**Exercício 2.9** Faça um programa que mostre o horário das aulas de segunda-feira da sua turma, com o horário de cada aula numa coluna e o nome da disciplina em outra. Os horários e as disciplinas são escritos no próprio código. Se você não tiver o horário à mão, invente um.

### Desafio

**Exercício 2.10** Faça um programa que mostre uma carteirinha de estudante com moldura, exatamente assim. Cada linha tem 28 caracteres e termina com uma quebra de linha, inclusive a última.

```saida
+--------------------------+
| CARTEIRINHA ESTUDANTIL   |
| Nome:  Bia               |
| Turma: 1A                |
+--------------------------+
```

**Exercício 2.11** O programa do Caio abaixo tem três problemas. Encontre os três, explique cada um e escreva o programa corrigido.

```portugol erro numerado
programa {
	funcao início() {
		escreva("Placar do interclasse\n")
		escreva("1A 3 x 2 1B\n)
		Escreva("Fim de jogo\n")
	}
}
```

**Exercício 2.12** Sem executar, faça o teste de mesa do programa abaixo e escreva a saída exata. Quantas quebras de linha o programa produz? Em que linha o cursor fica no fim?

```portugol
programa {
	funcao inicio() {
		escreva("\n")
		escreva("Bia")
		escreva("\tCaio\n\n")
		escreva("Helena\n")
	}
}
```

**Exercício 2.13** Desenhe uma casa com caracteres no console, usando só `escreva` e `\n`. A casa precisa ter telhado, paredes e uma porta.

> **Dica:** para o telhado você vai querer a barra invertida. Como vimos na seção 2.5, ela se escreve `\\` dentro das aspas. Se a barra invertida for o último caractere da linha, lembre-se do aviso daquela seção e coloque o `\n` como outro item: `escreva("/\\", "\n")`.

---

## Treino olímpico

Muitos problemas de olimpíada são corrigidos por um juiz automático: um programa que compara a saída do seu programa com a saída esperada. Cada juiz tem a sua regra de comparação; alguns ignoram espaços no fim da linha, outros não perdoam nada. Como você não sabe qual é a regra, siga exatamente a saída pedida no enunciado: uma letra maiúscula no lugar de minúscula, um espaço a mais ou um `\n` faltando podem bastar para a resposta ser considerada errada. Estes dois problemas treinam exatamente isso. A leitura de dados do teclado só aparece no capítulo 5, por isso eles não têm entrada: a saída é sempre a mesma.

### Problema 1 – Placar eletrônico

O ginásio da escola ganhou um placar eletrônico que mostra o resultado do jogo numa moldura. A final do interclasse terminou com a turma 1A vencendo a 1B por 3 a 2, e o professor de Educação Física pediu à Bia um programa que mostre o placar exatamente como no modelo.

- **Tarefa:** escrever um programa que mostre o placar abaixo.
- **Entrada:** não há.
- **Saída:** exatamente as 5 linhas do exemplo, cada uma terminada com quebra de linha. Não pode haver espaço depois do último caractere de cada linha.
- **Restrições:** use apenas o comando `escreva`; todas as linhas da moldura têm exatamente 22 caracteres.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | (nenhuma) | `+--------------------+`<br>`\|  INTERCLASSE 2026  \|`<br>`+--------------------+`<br>`\|  1A   3  x  2   1B \|`<br>`+--------------------+` |

> **Dica:** conte os espaços com cuidado. Uma estratégia segura é copiar cada linha do modelo para dentro das aspas, sem digitar de novo, e só depois acrescentar o `\n`.

### Problema 2 – Troféu em ASCII

Para comemorar o título, a turma quer imprimir um troféu feito só com caracteres do teclado (esse tipo de desenho se chama arte ASCII).

- **Tarefa:** escrever um programa que mostre o troféu abaixo.
- **Entrada:** não há.
- **Saída:** exatamente as 9 linhas do exemplo, cada uma terminada com quebra de linha. Os espaços do começo de cada linha fazem parte da saída; não pode haver espaço no fim das linhas.
- **Restrições:** use apenas o comando `escreva`, com no máximo 3 comandos no programa.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | (nenhuma) | `.-[========]-.`<br>`( \|        \| )`<br>` '\|   1A   \|'`<br>`   \|      \|`<br>`    '.__.'`<br>`      \|\|`<br>`     _\|\|_`<br>`    [____]`<br>`  [________]` |

> **Dica:** com no máximo 3 comandos, cada `escreva` precisa mostrar mais de uma linha. Coloque vários `\n` na mesma cadeia.

---

## Resumo do capítulo

- O Portugol Studio junta editor, um núcleo que confere e executa o programa, e console. Pode ser instalado (Windows, Linux, macOS) ou usado no navegador em <https://portugol.dev/>. Os arquivos terminam em `.por`; na versão web, salve o arquivo no computador no fim da aula.
- A interface tem editor, barra de botões (executar, parar, salvar), console e o painel Utilitários, onde fica a árvore do programa. Um `*` na aba indica alterações não salvas.
- Os programas deste capítulo têm a estrutura `programa { funcao inicio() { ... } }`. A execução começa em `inicio`, o ponto de entrada, e segue de cima para baixo.
- `escreva("texto")` mostra o texto entre aspas no console, exatamente como está, e deixa o cursor logo depois do último caractere.
- `\n` pula para a linha de baixo; `\n\n` deixa uma linha em branco; `\t` salta para a próxima parada de tabulação, e o intervalo entre as paradas depende do console; `\\` mostra uma barra invertida e `\"` mostra aspas.
- Comentários (`//` para uma linha, `/* */` para várias) são ignorados pelo computador e servem para explicar o código.
- Uma mensagem de erro informa a linha onde o problema foi percebido e uma descrição, que nem sempre acerta a causa. Se a linha parecer certa, olhe as de cima. Corrija um problema por vez e execute de novo.
- No teste de mesa de um programa só com `escreva`, acompanhe o console e a posição do cursor a cada comando.
- Em olimpíadas, a saída é conferida por um juiz automático. Siga exatamente o formato pedido: espaços, maiúsculas e quebras de linha podem contar.
