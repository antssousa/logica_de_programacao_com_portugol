# Capítulo 2 – Conhecendo o Portugol Studio e o comando escreva

## Objetivos de aprendizagem

Ao final deste capítulo, você será capaz de:

1. **Instalar** o Portugol Studio, ou abrir a versão web, e **executar** um programa.
2. **Identificar** as partes obrigatórias de um programa: `programa`, `funcao inicio()` e as chaves.
3. **Escrever** programas que mostram textos no console com `escreva`, usando `\n` e `\t` para organizar a saída.
4. **Documentar** um programa com comentários `//` e `/* */`.
5. **Interpretar** uma mensagem de erro de sintaxe e **corrigir** o código.

---

## Situação-problema: o cabeçalho do boletim

No capítulo 1, a turma 1A aprendeu a escrever o algoritmo da média no papel. Hoje a professora Helena chegou com uma novidade:

> — A partir de agora, o algoritmo de vocês vai virar programa de verdade. E o primeiro pedido é simples: quero que o computador mostre na tela o **cabeçalho do boletim** da turma, assim:

```text
==============================
   BOLETIM ESCOLAR - TURMA 1A
==============================
Disciplina:     Lógica de Programação
Professora:     Helena
Bimestre:       1º
```

A Bia abriu o computador do laboratório e perguntou:

> — Professora, onde eu escrevo isso? No Word?

> — No Word, o computador só guarda o texto. Eu quero que ele **execute** instruções que **mostram** esse texto. Para isso, vamos usar o **Portugol Studio**.

O Caio, do lado, já digitou tudo numa linha só e clicou em vários botões. Apareceu uma mensagem vermelha. Ele olhou para a Bia:

> — Quebrei o computador?

Não quebrou. Neste capítulo, você vai aprender a instalar e usar o Portugol Studio, escrever o seu primeiro programa, organizar a saída em linhas e colunas e, principalmente, entender o que aquelas mensagens vermelhas querem dizer.

---

## 2.1 Instalando o Portugol Studio

O **Portugol Studio** é um ambiente de programação gratuito, feito na Universidade do Vale do Itajaí (Univali) para quem está aprendendo. Ele junta, num só programa, um **editor** (onde você escreve), um **interpretador** (que executa o que você escreveu) e um **console** (onde aparece o resultado).

Você tem duas opções.

### Opção 1: instalar no computador

1. Acesse o site oficial: <https://univali-lite.github.io/Portugol-Studio/>.
2. Clique em **Download** e escolha o instalador do seu sistema (Windows, Linux ou macOS). A página de versões fica em <https://github.com/UNIVALI-LITE/Portugol-Studio/releases>; use a versão mais recente.
3. **Windows:** execute o arquivo `.exe` e clique em **Avançar** até terminar.
4. **Linux:** baixe o pacote do seu sistema (por exemplo, `.deb` no Ubuntu e no Linux Mint) e abra-o com dois cliques, ou siga as instruções da página de download.
5. Abra o Portugol Studio pelo menu de programas.

> **Atenção:** o Portugol Studio precisa do **Java** para funcionar. Os instaladores atuais já trazem o que é necessário. Se aparecer um aviso sobre o Java, peça ajuda ao professor ou ao técnico do laboratório.

### Opção 2: usar no navegador

Se você não pode instalar programas (no celular, num computador da biblioteca ou num Chromebook), use a versão web: <https://portugol.dev/>. Ela usa a mesma linguagem, roda no navegador e não precisa de instalação.

> **Dica:** na versão web, os programas ficam no navegador. Para não perder o que você fez, use a opção de **salvar** ou **baixar** o arquivo no fim de cada aula.

> **Curiosidade:** os arquivos do Portugol Studio terminam em **`.por`**. Neste repositório você encontra dezenas deles, um para cada exemplo do livro.

---

## 2.2 Tour pela interface

Ao abrir o Portugol Studio, você vê a **tela inicial**, com botões para criar um programa novo, abrir um arquivo salvo, ver exemplos e pedir ajuda. Clique em **Programar** (ou no **+** de nova aba) e o editor aparece com um programa pronto.

> **[Figura 2.1 – Tela do editor do Portugol Studio, com as quatro áreas numeradas]**

A tela de programação tem quatro áreas principais:

| Área | Para que serve |
| --- | --- |
| **1. Editor** | O espaço grande onde você escreve o código. As palavras da linguagem aparecem coloridas. |
| **2. Barra de botões** | Executar (triângulo verde), depurar (executar passo a passo), parar, salvar, salvar como. |
| **3. Console** | A parte de baixo da tela. É aqui que aparece o que o programa **mostra** e onde o usuário vai **digitar** quando o programa pedir. |
| **4. Árvore de símbolos** (inspetor) | Painel lateral que lista as partes do programa: funções, variáveis, constantes. Ainda vai ficar quase vazio, mas será útil a partir do capítulo 3. |

Mais dois detalhes que ajudam no dia a dia:

- Cada programa aberto fica numa **aba**, como num navegador. Se aparecer um `*` no nome da aba, o programa tem alterações **não salvas**.
- Abaixo do console existe uma área de **mensagens**, onde o Portugol Studio avisa sobre erros no código (seção 2.7).

> **Dica:** salve o programa logo no início (botão **Salvar**) com um nome sem espaço e sem acento, como `cabecalho_boletim.por`. Depois, salve de novo a cada alteração importante.

---

## 2.3 A estrutura de um programa

Todo programa no Portugol Studio tem o mesmo esqueleto. Ele já aparece pronto quando você cria um arquivo novo:

```portugol
programa
{
	funcao inicio()
	{

	}
}
```

Pense numa **escola**:

- `programa { ... }` é o **prédio** inteiro. Tudo que faz parte do programa fica dentro dessas chaves.
- `funcao inicio() { ... }` é a **sala** onde a aula começa. Quando você clica em Executar, o computador vai direto para essa sala e executa, de cima para baixo, os comandos que estão dentro dela.

| Parte | O que significa | Pode faltar? |
| --- | --- | --- |
| `programa` | Avisa que o arquivo é um programa em Portugol. | Não |
| `{` depois de `programa` | Abre o bloco do programa. | Não |
| `funcao` | Palavra que declara uma **função** (um bloco de comandos com nome). | Não |
| `inicio` | Nome da função por onde a execução começa. Precisa ser exatamente `inicio`, sem acento. | Não |
| `()` | Parênteses obrigatórios depois do nome de toda função. | Não |
| `{` depois de `inicio()` | Abre o bloco da função. | Não |
| `}` e `}` | Fecham, nessa ordem, a função e o programa. | Não |

> **Atenção:** toda chave que abre `{` precisa de uma chave que fecha `}`. Repare na **indentação** (o recuo para a direita): o que está dentro de um bloco fica um passo mais para dentro. O computador não exige isso, mas a indentação mostra, só de olhar, onde cada bloco começa e termina.

---

## 2.4 Seu primeiro programa: escreva

O comando **`escreva`** mostra um texto no console. O texto vai entre **aspas duplas**, e as aspas vão entre **parênteses**.

**Exemplo 2.1 – Olá, mundo!**

```portugol
programa
{
	funcao inicio()
	{
		escreva("Olá, mundo!")
	}
}
```

Ao clicar em **Executar**, o console mostra:

```text
Olá, mundo!
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `programa` | Diz ao Portugol Studio que começa aqui um programa. |
| `{` | Abre o bloco do programa. |
| `funcao inicio()` | Declara a função `inicio`, o ponto de partida da execução. |
| `{` | Abre o bloco da função `inicio`. |
| `escreva("Olá, mundo!")` | Mostra no console exatamente o que está entre as aspas: `Olá, mundo!`. As aspas **não** aparecem. |
| `}` | Fecha a função `inicio`. Quando a execução chega aqui, o programa termina. |
| `}` | Fecha o programa. |

O texto entre aspas tem um nome: **cadeia de caracteres** (ou só **cadeia**). O `escreva` mostra a cadeia **letra por letra, exatamente como está**: com acentos, espaços, maiúsculas e minúsculas.

> **Curiosidade:** mostrar "Olá, mundo!" é uma tradição. Desde os anos 1970, quase todo livro de programação começa assim, em qualquer linguagem.

### Vários comandos escreva

Um programa pode ter quantos `escreva` você quiser. Eles são executados **de cima para baixo**, um depois do outro.

**Exemplo 2.2 – Três comandos escreva**

```portugol
programa
{
	funcao inicio()
	{
		escreva("Turma 1A")
		escreva("Lógica de Programação")
		escreva("Professora Helena")
	}
}
```

O que você espera ver? Três linhas? Execute e veja:

```text
Turma 1ALógica de ProgramaçãoProfessora Helena
```

Tudo grudado numa linha só! O `escreva` mostra o texto e **deixa o cursor parado logo depois da última letra**. O próximo `escreva` continua escrevendo dali. Para pular de linha, você precisa pedir. É o assunto da próxima seção.

> **Dica:** o `escreva` também aceita vários textos separados por vírgula: `escreva("Turma ", "1A")` mostra `Turma 1A`. Isso vai ser muito útil a partir do capítulo 3, quando você quiser misturar textos com valores guardados na memória.

---

## 2.5 Quebra de linha \n e tabulação \t

Dentro das aspas, a barra invertida `\` seguida de uma letra forma um **código especial**. Ela não aparece na tela: ela dá uma **ordem** ao console.

| Código | Nome | O que faz |
| --- | --- | --- |
| `\n` | Quebra de linha (*new line*) | Leva o cursor para o **começo da linha de baixo**, como a tecla Enter. |
| `\t` | Tabulação (*tab*) | Leva o cursor para a **próxima coluna de tabulação**, como a tecla Tab. Serve para alinhar colunas. |

Corrigindo o Exemplo 2.2:

**Exemplo 2.3 – Um texto por linha**

```portugol
programa
{
	funcao inicio()
	{
		escreva("Turma 1A\n")
		escreva("Lógica de Programação\n")
		escreva("Professora Helena\n")
	}
}
```

```text
Turma 1A
Lógica de Programação
Professora Helena
```

O `\n` pode aparecer em qualquer lugar da cadeia, quantas vezes você quiser. Este programa mostra exatamente a mesma coisa que o Exemplo 2.3, com um único `escreva`:

```portugol
programa
{
	funcao inicio()
	{
		escreva("Turma 1A\nLógica de Programação\nProfessora Helena\n")
	}
}
```

E dois `\n` seguidos (`\n\n`) deixam uma **linha em branco**.

### Alinhando com \t

Agora, o pedido da professora Helena. A Bia quer que os valores fiquem alinhados numa coluna, mesmo que os rótulos ("Disciplina:", "Bimestre:") tenham tamanhos diferentes. É para isso que serve o `\t`.

**Exemplo 2.4 – Cabeçalho do boletim**

```portugol
programa
{
	/*
	 * Cabeçalho do boletim da turma 1A.
	 * Autora: Bia
	 */
	funcao inicio()
	{
		// Moldura de cima e título
		escreva("==============================\n")
		escreva("   BOLETIM ESCOLAR - TURMA 1A\n")
		escreva("==============================\n")

		// Rótulos e valores, alinhados com \t
		escreva("Disciplina:\tLógica de Programação\n")
		escreva("Professora:\tHelena\n")
		escreva("Bimestre:\t1º\n")
	}
}
```

Saída:

```text
==============================
   BOLETIM ESCOLAR - TURMA 1A
==============================
Disciplina:     Lógica de Programação
Professora:     Helena
Bimestre:       1º
```

**Explicação linha a linha:**

| Linha | O que faz |
| --- | --- |
| `/* ... */` | Comentário de várias linhas: diz o que o programa faz e quem escreveu. Não aparece na tela (seção 2.6). |
| `// Moldura de cima e título` | Comentário de uma linha, para organizar o código em partes. |
| `escreva("====...====\n")` | Mostra a linha de `=` e pula para a linha de baixo. |
| `escreva("   BOLETIM ESCOLAR - TURMA 1A\n")` | Os três espaços no começo fazem parte da cadeia: são eles que "centralizam" o título dentro da moldura. |
| `escreva("Disciplina:\tLógica de Programação\n")` | Mostra `Disciplina:`, salta até a próxima coluna de tabulação, mostra o nome da disciplina e pula de linha. |
| `escreva("Bimestre:\t1º\n")` | `Bimestre:` é mais curto que `Disciplina:`, mas o `\t` salta para a **mesma coluna**. Por isso o `1º` fica alinhado com `Helena`. |

> **Atenção:** o tamanho do salto do `\t` depende do console (normalmente 4 ou 8 posições). Se um rótulo for maior que o salto, ele empurra o valor para a coluna seguinte e o alinhamento se perde. Quando a saída tem que ser **exata**, letra por letra (como nas olimpíadas), prefira espaços.

---

## 2.6 Comentários

**Comentários** são anotações para quem lê o código. O computador ignora tudo que está num comentário.

| Tipo | Como escrever | Até onde vale |
| --- | --- | --- |
| De uma linha | `// texto` | Do `//` até o fim da linha. |
| De várias linhas | `/* texto */` | Do `/*` até o `*/`, mesmo que ocupe muitas linhas. |

Para que servem:

- dizer **o que** o programa faz e **quem** escreveu (no topo do arquivo);
- separar o código em partes ("moldura", "dados do aluno");
- explicar um trecho difícil;
- "desligar" um comando para testar sem ele, sem precisar apagar.

```portugol
programa
{
	funcao inicio()
	{
		escreva("Esta linha aparece.\n")
		// escreva("Esta linha NÃO aparece, porque está comentada.\n")
		escreva("Esta também aparece.\n") // comentário no fim da linha
	}
}
```

```text
Esta linha aparece.
Esta também aparece.
```

> **Dica:** comente o **porquê**, não o óbvio. `// mostra o texto` em cima de um `escreva` não ajuda ninguém. `// três espaços para centralizar na moldura` ajuda.

---

## 2.7 Lendo mensagens de erro de sintaxe

Lembra da **sintaxe** (capítulo 1)? São as regras de escrita da linguagem. Quando você quebra uma regra, o Portugol Studio **não executa** o programa: ele mostra uma mensagem na área de mensagens, abaixo do console, e marca a linha do problema no editor.

Toda mensagem de erro traz duas informações valiosas:

1. **Onde:** o número da **linha** (e às vezes a coluna) em que o Portugol Studio percebeu o problema.
2. **O quê:** uma descrição curta, como "era esperado um `)`" ou "a cadeia não foi fechada".

> **Atenção:** a linha da mensagem é onde o Portugol Studio **percebeu** o erro, e não necessariamente onde ele está. Se você esqueceu de fechar uma chave na linha 5, o aviso pode aparecer só na última linha do arquivo. Se a linha indicada parece certa, olhe a linha **de cima**.

Veja o programa que o Caio digitou:

```portugol erro
programa
{
	funcao inicio()
	{
		escreva("Turma 1A\n"
		escreva("Professora Helena\n)
	}
}
```

Ele tem dois erros:

| Linha | Problema | Correção |
| --- | --- | --- |
| 5 | Falta fechar o parêntese depois da cadeia. | `escreva("Turma 1A\n")` |
| 6 | O parêntese ficou **dentro** das aspas, então a cadeia não foi fechada. | `escreva("Professora Helena\n")` |

O Portugol Studio mostra um erro por vez, na ordem em que encontra. Corrija o primeiro, execute de novo e veja se aparece outro.

> **Dica:** o editor do Portugol Studio pinta as cadeias de uma cor diferente. Se, a partir de certo ponto, **todo o resto** do código ficou da cor de texto, você esqueceu de fechar aspas.

### Roteiro para corrigir um erro

1. Leia a mensagem inteira, devagar. Anote a linha.
2. Vá até a linha indicada e confira: aspas abertas **e** fechadas? Parênteses abertos **e** fechados? Nome do comando escrito certo?
3. Se a linha estiver certa, confira a linha de cima e as chaves do bloco.
4. Corrija **um** erro e execute de novo.

---

## Testes de mesa

Nos programas deste capítulo não há contas nem valores guardados. O que muda a cada comando é **o que está no console** e **onde está o cursor**. Por isso, o teste de mesa acompanha o console. Nas tabelas, o símbolo `▌` marca a posição do cursor, e `<br>` separa as linhas da tela.

### Teste 1 – Cabeçalho com \n

```portugol
programa
{
	funcao inicio()
	{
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

O passo 2 é o mais importante: como `"Turma: "` não termina com `\n`, o cursor fica na mesma linha, e o `1A` do passo 3 aparece **ao lado** de `Turma:`. Esse é o truque para montar uma linha com vários `escreva`.

### Teste 2 – O cabeçalho do Caio

O Caio esqueceu os `\n`:

```portugol
programa
{
	funcao inicio()
	{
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
programa
{
	funcao inicio()
	{
		escreva("Nome:\tBia\n\n")
		escreva("Nota:\t9.5\n")
	}
}
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("Nome:\tBia\n\n")` | `Nome:   Bia`<br>(linha em branco)<br>`▌` | Linha 3, início |
| 2 | `escreva("Nota:\t9.5\n")` | `Nome:   Bia`<br>(linha em branco)<br>`Nota:   9.5`<br>`▌` | Linha 4, início |

O `\n\n` do passo 1 pulou **duas** vezes: a primeira termina a linha de `Bia`; a segunda deixa a linha 2 vazia. O `\t` levou `Bia` e `9.5` para a mesma coluna.

> **Dica:** quando a saída do seu programa não bate com o esperado, faça este teste de mesa comando por comando. Quase sempre o problema é um `\n` a mais ou a menos.

---

## Erros comuns

**1. Esquecer as aspas, ou fechar só uma.**
`escreva(Olá)` ou `escreva("Olá)`. Sem aspas, o Portugol Studio acha que `Olá` é um nome de algo que ele não conhece. Com uma aspa só, a cadeia nunca termina.
**Como corrigir:** toda cadeia começa **e** termina com aspas duplas: `escreva("Olá")`.

**2. Esquecer o parêntese ou colocá-lo dentro das aspas.**
`escreva("Olá"` ou `escreva("Olá)`.
**Como corrigir:** a ordem é sempre `escreva` + `(` + `"texto"` + `)`.

**3. Escrever o comando errado.**
O Caio escreveu `Escreva`, `escreve`, `escrever` e até `escreval` (que é de outro programa, o VisuAlg). O Portugol Studio diferencia maiúsculas de minúsculas e só conhece `escreva`.
**Como corrigir:** `escreva`, tudo minúsculo, sem acento.

**4. Colocar acento nas palavras da linguagem.**
`função início()` não funciona.
**Como corrigir:** as palavras da linguagem são sem acento: `funcao inicio()`. Acento só **dentro das aspas**, no texto que aparece na tela.

**5. Usar a barra errada.**
`"Olá/n"` mostra `Olá/n` na tela, literalmente.
**Como corrigir:** os códigos especiais usam a **barra invertida**: `\n` e `\t`.

**6. Esquecer de fechar uma chave.**
O programa fica com `{` a mais, e o erro aparece lá no fim do arquivo.
**Como corrigir:** conte as chaves: o número de `{` precisa ser igual ao de `}`. A indentação ajuda a ver qual bloco ficou aberto.

**7. Escrever comandos fora da função inicio.**
O Caio colocou o `escreva` entre `programa {` e `funcao inicio()`. O Portugol Studio reclama, porque comandos só podem ficar **dentro** de uma função.
**Como corrigir:** todo `escreva` deste capítulo vai entre as chaves de `funcao inicio()`.

**8. Esperar que cada escreva pule de linha sozinho.**
É o erro do Teste 2.
**Como corrigir:** termine a cadeia com `\n` sempre que quiser que o próximo texto comece na linha de baixo.

---

## Para pensar

Sem executar, escreva no caderno **exatamente** o que este programa mostra, incluindo linhas em branco. Use um quadradinho para cada espaço, se precisar.

```portugol
programa
{
	funcao inicio()
	{
		escreva("A\n")
		escreva("\nB")
		escreva("C\n")
		// escreva("D\n")
		escreva("E")
	}
}
```

Depois, faça o teste de mesa e, se puder, execute no Portugol Studio para conferir. (Resposta no gabarito, em "Para pensar".)

---

## Exercícios sugeridos

### Fixação

**1.** Complete as lacunas da estrutura de um programa no Portugol Studio:

```text
________
{
	________ ________()
	{
		escreva("Oi")
	}
___
```

**2.** Explique, com suas palavras, o que fazem os códigos `\n` e `\t`. Dê um exemplo de uso de cada um.

**3.** Quais destas linhas **aparecem** no console e quais são comentários? Justifique.

a) `escreva("Bom dia!\n")`
b) `// escreva("Boa tarde!\n")`
c) `/* escreva("Boa noite!\n") */`
d) `escreva("// isso não é comentário\n")`

**4.** Para cada linha, diga se está **correta** ou **errada**. Se estiver errada, corrija.

a) `escreva("Olá, turma!")`
b) `Escreva("Olá, turma!")`
c) `escreva("Olá, turma!)`
d) `escreva(Olá, turma!)`
e) `escreva("Olá, turma!\n")`

### Aplicação

**5.** Faça um programa que mostre, em três linhas: seu nome, sua turma e o nome da sua escola.

**6.** A cantina da escola quer um cardápio no console. Faça um programa que mostre a saída abaixo, usando `\t` para alinhar os preços:

```text
CARDÁPIO DA CANTINA
Coxinha         R$ 5,00
Suco            R$ 4,00
Pão de queijo   R$ 3,50
```

**7.** Reescreva o programa abaixo usando **um único** comando `escreva`, sem mudar o que aparece na tela.

```portugol
programa
{
	funcao inicio()
	{
		escreva("Segunda: Matemática\n")
		escreva("Terça: Português\n")
		escreva("Quarta: Lógica de Programação\n")
	}
}
```

**8.** Pegue o programa do exercício 5 e acrescente: um comentário de várias linhas no topo, dizendo o que o programa faz e quem escreveu; e um comentário de uma linha antes de cada `escreva`, explicando a informação mostrada.

**9.** Faça um programa que mostre o horário das aulas de segunda-feira da sua turma, com o horário de cada aula numa coluna e o nome da disciplina em outra.

### Desafio

**10.** Faça um programa que mostre uma **carteirinha de estudante** com moldura, exatamente assim:

```text
+--------------------------+
| CARTEIRINHA ESTUDANTIL   |
| Nome:  Bia               |
| Turma: 1A                |
+--------------------------+
```

**11.** O programa do Caio abaixo tem **três** erros de sintaxe. Encontre os três, explique cada um e escreva o programa corrigido.

```portugol erro
programa
{
	funcao início()
	{
		escreva("Placar do interclasse\n")
		escreva("1A 3 x 2 1B\n)
		Escreva("Fim de jogo\n")
	}
}
```

**12.** Sem executar, faça o teste de mesa do programa abaixo e escreva a saída exata. Quantas linhas aparecem no console, contando as linhas em branco?

```portugol
programa
{
	funcao inicio()
	{
		escreva("\n")
		escreva("Bia")
		escreva("\tCaio\n\n")
		escreva("Helena\n")
	}
}
```

**13.** Desenhe uma **casa** com caracteres no console, usando só `escreva` e `\n`. A casa precisa ter telhado, paredes e uma porta.

> **Dica:** para o telhado você vai querer a barra invertida `\`. Como ela começa os códigos especiais, para mostrar **uma** barra invertida na tela é preciso escrever **duas** dentro das aspas: `escreva("\\")` mostra `\`. Se a barra invertida for o último caractere da linha, coloque o `\n` como outro item: `escreva("/\\", "\n")`.

---

## Problemas estilo olimpíada

Muitos problemas de olimpíada são corrigidos por um **juiz automático**: um programa que compara a saída do seu programa com a saída esperada, **caractere por caractere**. Uma letra maiúscula no lugar de minúscula, um espaço a mais no fim da linha ou um `\n` faltando bastam para a resposta ser considerada errada. Estes dois problemas treinam exatamente isso. Como você ainda não sabe ler dados do teclado, eles não têm entrada: a saída é sempre a mesma.

### Problema 1 – Placar eletrônico

O ginásio da escola ganhou um placar eletrônico que mostra o resultado do jogo numa moldura. A final do interclasse terminou com a turma **1A** vencendo a **1B** por **3 a 2**, e o professor de Educação Física pediu à Bia um programa que mostre o placar exatamente como no modelo.

- **Tarefa:** escrever um programa que mostre o placar abaixo.
- **Entrada:** não há.
- **Saída:** exatamente as 5 linhas do exemplo, cada uma terminada com quebra de linha. Não pode haver espaço depois do último caractere de cada linha.
- **Restrições:** use apenas o comando `escreva`; todas as linhas da moldura têm exatamente 22 caracteres.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | (nenhuma) | `+--------------------+`<br>`\|  INTERCLASSE 2026  \|`<br>`+--------------------+`<br>`\|  1A   3  x  2   1B \|`<br>`+--------------------+` |

> **Dica:** conte os espaços com cuidado. Uma estratégia segura é copiar cada linha do modelo para dentro das aspas, sem digitar de novo, e só depois acrescentar o `\n`.

### Problema 2 – Troféu em ASCII

Para comemorar o título, a turma quer imprimir um troféu feito só com caracteres do teclado (esse tipo de desenho se chama **arte ASCII**).

- **Tarefa:** escrever um programa que mostre o troféu abaixo.
- **Entrada:** não há.
- **Saída:** exatamente as 7 linhas do exemplo, cada uma terminada com quebra de linha. Os espaços do começo de cada linha fazem parte da saída; não pode haver espaço no fim das linhas.
- **Restrições:** use apenas o comando `escreva`, com **no máximo 3** comandos no programa.

| Exemplo | Entrada | Saída |
| --- | --- | --- |
| 1 | (nenhuma) | ` [=======]`<br>`  \|     \|`<br>`  \| 1A  \|`<br>`  \|_____\|`<br>`    \| \|`<br>`   _\|_\|_`<br>`  [_____]` |

> **Dica:** com no máximo 3 comandos, cada `escreva` precisa mostrar mais de uma linha. Coloque vários `\n` na mesma cadeia.

---

## Resumo do capítulo

- O **Portugol Studio** junta editor, interpretador e console. Pode ser instalado (Windows, Linux, macOS) ou usado no navegador em <https://portugol.dev/>. Os arquivos terminam em `.por`.
- A interface tem **editor**, **barra de botões** (executar, parar, salvar), **console** e **árvore de símbolos**. Um `*` na aba indica alterações não salvas.
- Todo programa tem a estrutura `programa { funcao inicio() { ... } }`. A execução começa em `inicio` e segue de cima para baixo.
- `escreva("texto")` mostra o texto entre aspas no console, exatamente como está, e deixa o cursor logo depois do último caractere.
- `\n` pula para a linha de baixo; `\n\n` deixa uma linha em branco; `\t` salta para a próxima coluna de tabulação.
- Comentários (`//` para uma linha, `/* */` para várias) são ignorados pelo computador e servem para explicar o código.
- Uma **mensagem de erro** informa a linha onde o problema foi percebido e uma descrição. Se a linha parecer certa, olhe a de cima. Corrija um erro por vez.
- No teste de mesa de um programa só com `escreva`, acompanhe **o console e a posição do cursor** a cada comando.
- Em olimpíadas, a saída é conferida **caractere por caractere**: espaços, maiúsculas e quebras de linha contam.

---

## Gabarito comentado

**Para pensar.** A saída é:

```text
A

BC
E
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("A\n")` | `A`<br>`▌` | Linha 2, início |
| 2 | `escreva("\nB")` | `A`<br>(linha em branco)<br>`B▌` | Linha 3, depois de `B` |
| 3 | `escreva("C\n")` | `A`<br>(linha em branco)<br>`BC`<br>`▌` | Linha 4, início |
| 4 | `// escreva("D\n")` | (nada muda: é comentário) | Linha 4, início |
| 5 | `escreva("E")` | `A`<br>(linha em branco)<br>`BC`<br>`E▌` | Linha 4, depois de `E` |

O detalhe que engana: no passo 2, o `\n` vem **antes** do `B`. Como o cursor já estava no começo da linha 2, esse `\n` deixa a linha 2 em branco. E como `"\nB"` não termina com `\n`, o `C` aparece colado no `B`.

**1.**

```portugol
programa
{
	funcao inicio()
	{
		escreva("Oi")
	}
}
```

As lacunas são `programa`, `funcao`, `inicio` e a chave `}` que fecha o programa.

**2.** `\n` leva o cursor para o começo da linha de baixo, por exemplo `escreva("Linha 1\nLinha 2")`. `\t` leva o cursor até a próxima coluna de tabulação e serve para alinhar valores, por exemplo `escreva("Nome:\tBia")`. Nenhum dos dois aparece na tela como texto.

**3.** a) Aparece: `Bom dia!`. b) Não aparece: começa com `//`, é comentário. c) Não aparece: está entre `/*` e `*/`. d) **Aparece**, e mostra `// isso não é comentário`: o `//` está **dentro das aspas**, então faz parte da cadeia. Dentro de uma cadeia, `//` e `/*` são só texto.

**4.** a) Correta. b) Errada: `Escreva` com maiúscula; corrigindo, `escreva("Olá, turma!")`. c) Errada: falta fechar as aspas antes do parêntese; corrigindo, `escreva("Olá, turma!")`. d) Errada: faltam as aspas; corrigindo, `escreva("Olá, turma!")`. e) Correta, e ainda pula de linha no fim.

**5.** Resposta possível:

```portugol
programa
{
	funcao inicio()
	{
		escreva("Beatriz Souza\n")
		escreva("Turma 1A\n")
		escreva("Escola Técnica Estadual\n")
	}
}
```

Comentário: sem os `\n`, as três informações sairiam grudadas numa linha só.

**6.**

```portugol
programa
{
	funcao inicio()
	{
		escreva("CARDÁPIO DA CANTINA\n")
		escreva("Coxinha\t\tR$ 5,00\n")
		escreva("Suco\t\tR$ 4,00\n")
		escreva("Pão de queijo\tR$ 3,50\n")
	}
}
```

Comentário: `Coxinha` e `Suco` são curtos, e um `\t` só os levaria para uma coluna antes da de `Pão de queijo`. Por isso eles usam **dois** `\t`. Se no seu console a tabulação tiver outro tamanho, ajuste a quantidade de `\t` até alinhar. Repare também que o preço é escrito com vírgula: dentro das aspas é só texto, e não um número.

**7.**

```portugol
programa
{
	funcao inicio()
	{
		escreva("Segunda: Matemática\nTerça: Português\nQuarta: Lógica de Programação\n")
	}
}
```

**8.** Resposta possível:

```portugol
programa
{
	/*
	 * Mostra os dados de identificação de um aluno.
	 * Autora: Bia, turma 1A
	 */
	funcao inicio()
	{
		// nome completo do aluno
		escreva("Beatriz Souza\n")
		// turma
		escreva("Turma 1A\n")
		// escola
		escreva("Escola Técnica Estadual\n")
	}
}
```

**9.** Resposta possível:

```portugol
programa
{
	funcao inicio()
	{
		escreva("SEGUNDA-FEIRA - TURMA 1A\n\n")
		escreva("07:00\tMatemática\n")
		escreva("07:50\tPortuguês\n")
		escreva("08:40\tLógica de Programação\n")
		escreva("09:30\tIntervalo\n")
		escreva("09:50\tFísica\n")
	}
}
```

Comentário: os horários têm todos o mesmo tamanho (5 caracteres), então um único `\t` alinha a segunda coluna.

**10.**

```portugol
programa
{
	funcao inicio()
	{
		escreva("+--------------------------+\n")
		escreva("| CARTEIRINHA ESTUDANTIL   |\n")
		escreva("| Nome:  Bia               |\n")
		escreva("| Turma: 1A                |\n")
		escreva("+--------------------------+\n")
	}
}
```

Comentário: aqui não se usa `\t`, porque ele poderia desalinhar a borda da direita. Todas as linhas têm 28 caracteres; conte para conferir.

**11.** Os três erros:

| Linha | Erro | Correção |
| --- | --- | --- |
| 3 | `início` com acento | `funcao inicio()` |
| 6 | Parêntese dentro das aspas: a cadeia não fecha | `escreva("1A 3 x 2 1B\n")` |
| 7 | `Escreva` com maiúscula | `escreva("Fim de jogo\n")` |

Programa corrigido:

```portugol
programa
{
	funcao inicio()
	{
		escreva("Placar do interclasse\n")
		escreva("1A 3 x 2 1B\n")
		escreva("Fim de jogo\n")
	}
}
```

Comentário: o Portugol Studio provavelmente vai mostrar só um destes erros de cada vez. Corrija, execute e repita.

**12.** Aparecem **5 linhas**, sendo duas em branco:

```text

Bia     Caio

Helena
```

| Passo | Comando | Console depois do comando | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva("\n")` | (linha em branco)<br>`▌` | Linha 2, início |
| 2 | `escreva("Bia")` | (linha em branco)<br>`Bia▌` | Linha 2, depois de `Bia` |
| 3 | `escreva("\tCaio\n\n")` | (linha em branco)<br>`Bia     Caio`<br>(linha em branco)<br>`▌` | Linha 4, início |
| 4 | `escreva("Helena\n")` | (linha em branco)<br>`Bia     Caio`<br>(linha em branco)<br>`Helena`<br>`▌` | Linha 5, início |

As linhas são: 1 (em branco), 2 (`Bia` e `Caio`), 3 (em branco), 4 (`Helena`) e a linha 5, vazia, onde o cursor parou.

**13.** Resposta possível:

```portugol
programa
{
	funcao inicio()
	{
		escreva("     /\\", "\n")
		escreva("    /  \\", "\n")
		escreva("   /    \\", "\n")
		escreva("  +------+\n")
		escreva("  | +--+ |\n")
		escreva("  | |  | |\n")
		escreva("  +-+--+-+\n")
	}
}
```

Saída:

```text
     /\
    /  \
   /    \
  +------+
  | +--+ |
  | |  | |
  +-+--+-+
```

Comentário: para mostrar **uma** barra invertida, escreve-se **duas** dentro das aspas (`\\`). Repare que a quebra de linha foi para um item separado do `escreva` (`"     /\\", "\n"`). Isso não é enfeite: no Portugol Studio, uma `\\` encostada num `\n` dentro da mesma cadeia (`"/\\\n"`) é mal interpretada, e o console mostra os caracteres `\n` em vez de pular de linha. Separar os dois itens com vírgula resolve. Confira o desenho com um teste de mesa, linha por linha.

### Problemas estilo olimpíada

**Problema 1.**

```portugol
programa
{
	funcao inicio()
	{
		escreva("+--------------------+\n")
		escreva("|  INTERCLASSE 2026  |\n")
		escreva("+--------------------+\n")
		escreva("|  1A   3  x  2   1B |\n")
		escreva("+--------------------+\n")
	}
}
```

Teste de mesa (só a última linha do console de cada passo é mostrada):

| Passo | Comando | Linha mostrada | Caracteres na linha | Cursor |
| --- | --- | --- | --- | --- |
| 1 | `escreva("+----...----+\n")` | `+--------------------+` | 22 | Linha 2, início |
| 2 | `escreva("\|  INTERCLASSE 2026  \|\n")` | `\|  INTERCLASSE 2026  \|` | 22 | Linha 3, início |
| 3 | `escreva("+----...----+\n")` | `+--------------------+` | 22 | Linha 4, início |
| 4 | `escreva("\|  1A   3  x  2   1B \|\n")` | `\|  1A   3  x  2   1B \|` | 22 | Linha 5, início |
| 5 | `escreva("+----...----+\n")` | `+--------------------+` | 22 | Linha 6, início |

Comentário: a coluna "Caracteres na linha" é a conferência que um juiz automático faria. Se alguma linha tiver 21 ou 23 caracteres, a resposta seria considerada errada, mesmo que "pareça" igual.

**Problema 2.** Uma solução com 3 comandos:

```portugol
programa
{
	funcao inicio()
	{
		// taça
		escreva(" [=======]\n  |     |\n  | 1A  |\n  |_____|\n")
		// haste
		escreva("    | |\n")
		// base
		escreva("   _|_|_\n  [_____]\n")
	}
}
```

| Passo | Comando | Linhas acrescentadas ao console | Cursor |
| --- | --- | --- | --- |
| 1 | `escreva(" [=======]\n  \|     \|\n ...")` | ` [=======]`<br>`  \|     \|`<br>`  \| 1A  \|`<br>`  \|_____\|` | Linha 5, início |
| 2 | `escreva("    \| \|\n")` | `    \| \|` | Linha 6, início |
| 3 | `escreva("   _\|_\|_\n  [_____]\n")` | `   _\|_\|_`<br>`  [_____]` | Linha 8, início |

Comentário: o primeiro `escreva` mostra **quatro** linhas, porque a cadeia tem quatro `\n`. Os comentários `// taça`, `// haste` e `// base` não contam como comandos. Daria até para fazer com um único `escreva`, mas separar em partes deixa o código mais fácil de conferir.
