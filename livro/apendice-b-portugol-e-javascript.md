# Apêndice B – Referência rápida Portugol × JavaScript

Os capítulos 16 a 20 traduziram, aos poucos, tudo o que você sabia em Portugol para JavaScript. Este apêndice junta essas traduções numa tabela só, na ordem dos capítulos de Portugol. Use-o quando estiver escrevendo em JavaScript e lembrar "em Portugol eu faria assim... e aqui?".

Os blocos de JavaScript foram executados no Node.js 22, com `prompt()` simulado, como nos capítulos 16 a 18.

---

## B.1 Tabela geral

| Ideia | Portugol | JavaScript | Capítulo |
| --- | --- | --- | --- |
| Estrutura | `programa { funcao inicio() { ... } }` | comandos soltos no arquivo | 16 |
| Fim de comando | fim da linha (`;` é erro) | fim da linha; neste livro, `;` | 16 |
| Comentário | `//` e `/* */` | `//` e `/* */` | 16 |
| Variável | `inteiro idade = 15` | `let idade = 15;` | 16 |
| Constante | `const real MEDIA = 6.0` | `const MEDIA = 6.0;` | 16 |
| Tipos numéricos | `inteiro`, `real` | `number` (um só) | 16 |
| Texto | `cadeia`, `caracter` | `string` (um só) | 16 |
| Lógico | `verdadeiro`, `falso` | `true`, `false` | 16 |
| Saída | `escreva("Média: ", m, "\n")` | `console.log("Média:", m);` | 16 |
| Entrada | `leia(nota)` | `nota = Number(prompt("Nota:"));` | 16 |
| Divisão | `7 / 2` é `3` entre inteiros | `7 / 2` é `3.5`; inteira: `Math.floor(7 / 2)` | 16 |
| Resto | `%` | `%` | 16 |
| Igualdade | `==`, `!=` | `===`, `!==` | 17 |
| Lógicos | `e`, `ou`, `nao` | `&&`, `\|\|`, `!` | 16 e 17 |
| Decisão | `se (c) { } senao se (d) { } senao { }` | `if (c) { } else if (d) { } else { }` | 17 |
| Escolha | `escolha (x) { caso 1: ... pare caso contrario: ... }` | `switch (x) { case 1: ... break; default: ... }` | 17 |
| Enquanto | `enquanto (c) { }` | `while (c) { }` | 17 |
| Faça-enquanto | `faca { } enquanto (c)` | `do { } while (c);` | 17 |
| Para | `para (inteiro i = 0; i < n; i++) { }` | `for (let i = 0; i < n; i++) { }` | 17 |
| Vetor | `real notas[4] = {8.0, 9.5, 5.0, 8.7}` | `const notas = [8.0, 9.5, 5.0, 8.7];` | 18 |
| Tamanho do vetor | `u.numero_elementos(notas)` | `notas.length` | 18 |
| Acrescentar no fim | não existe (tamanho fixo) | `notas.push(7.0);` | 18 |
| Matriz | `inteiro m[2][3]` | `Array.from({ length: 2 }, () => [0, 0, 0])` | 18 |
| Linhas e colunas | `u.numero_linhas(m)`, `u.numero_colunas(m)` | `m.length`, `m[0].length` | 18 |
| Função com retorno | `funcao real media(real a, real b) { retorne ... }` | `function media(a, b) { return ...; }` | 18 |
| Função sem retorno | `funcao mostrar(cadeia t) { }` | `function mostrar(t) { }` | 18 |
| Função de seta | não existe | `const dobro = (x) => x * 2;` | 18 |
| Por referência | `funcao trocar(inteiro &a, inteiro &b)` | não existe para números: devolva os valores (`[x, y] = [y, x]`) | 18 |

---

## B.2 Bibliotecas e funções prontas

| Portugol | JavaScript | Exemplo em JavaScript | Resultado |
| --- | --- | --- | --- |
| `mat.potencia(2.0, 10.0)` | `Math.pow(2, 10)` ou `2 ** 10` | `2 ** 10` | `1024` |
| `mat.raiz(16.0, 2.0)` | `Math.sqrt(16)` | `Math.sqrt(16)` | `4` |
| `mat.valor_absoluto(-3.0)` | `Math.abs(-3)` | `Math.abs(-3)` | `3` |
| `mat.maior_numero(7.0, 9.5)` | `Math.max(7, 9.5)` | `Math.max(7, 9.5)` | `9.5` |
| `mat.arredondar(6.625, 1)` | `Math.round(x * 10) / 10` | `Math.round(6.66 * 10) / 10` | `6.7` |
| (para mostrar com 1 casa) | `x.toFixed(1)` (devolve texto) | `(8).toFixed(1)` | `"8.0"` |
| `u.sorteia(1, 6)` | `Math.floor(Math.random() * 6) + 1` | | um inteiro de 1 a 6 |
| `tx.numero_caracteres(c)` | `c.length` | `"Bia".length` | `3` |
| `tx.caixa_alta(c)` | `c.toUpperCase()` | `"maria".toUpperCase()` | `"MARIA"` |
| `tx.caixa_baixa(c)` | `c.toLowerCase()` | `"CAIO".toLowerCase()` | `"caio"` |
| `tx.obter_caracter(c, i)` | `c[i]` | `"Caio"[0]` | `"C"` |
| `tx.extrair_subtexto(c, 0, 4)` | `c.slice(0, 4)` | `"Portugol".slice(0, 4)` | `"Port"` |
| `tx.posicao_texto("tu", c, 0)` | `c.indexOf("tu")` | `"Portugol".indexOf("tu")` | `3` |
| `tp.cadeia_para_inteiro("42", 10)` | `parseInt("42")` | `parseInt("42")` | `42` |
| `tp.cadeia_para_real("7.5")` | `Number("7.5")` | `Number("7.5")` | `7.5` |

> **Curiosidade:** em JavaScript, uma `string` aceita `c[i]` para **ler** um caractere, coisa que o Portugol Studio recusa. Mas não dá para **trocar** um caractere assim: `c[0] = "X"` não muda nada.

---

## B.3 O mesmo programa nas duas linguagens

O programa abaixo lê a quantidade de alunos e as notas, calcula a média da turma e conta quantos ficaram acima dela. Ele usa quase tudo: entrada, vetor, laço, função e decisão.

**Em Portugol:**

```portugol
programa
{
	funcao inicio()
	{
		inteiro n, acima = 0
		real notas[50]
		real m

		leia(n)
		para (inteiro i = 0; i < n; i++)
		{
			leia(notas[i])
		}

		m = media(notas, n)
		para (inteiro i = 0; i < n; i++)
		{
			se (notas[i] > m)
			{
				acima++
			}
		}
		escreva("Média: ", m, "\n")
		escreva("Acima da média: ", acima, "\n")
	}

	funcao real media(real v[], inteiro n)
	{
		real soma = 0.0
		para (inteiro i = 0; i < n; i++)
		{
			soma = soma + v[i]
		}
		retorne soma / n
	}
}
```

**Em JavaScript:**

```javascript
function media(v) {
  let soma = 0;
  for (const nota of v) {
    soma = soma + nota;
  }
  return soma / v.length;
}

const n = Number(prompt());
const notas = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt()));
}

const m = media(notas);
let acima = 0;
for (let i = 0; i < n; i++) {
  if (notas[i] > m) {
    acima++;
  }
}
console.log("Média:", m);
console.log("Acima da média:", acima);
```

Com a entrada `4`, `8.0`, `9.5`, `5.0`, `8.7`, as duas versões mostram a média `7.8` e `Acima da média: 3`.

| Diferença | Por quê |
| --- | --- |
| `real notas[50]` × `const notas = []` | O vetor do Portugol tem tamanho fixo; reservamos 50 lugares e usamos só `n`. O array do JavaScript cresce com `push`. |
| `media(notas, n)` × `media(notas)` | Em JavaScript, o array sabe o próprio tamanho (`v.length`). |
| `for (const nota of v)` | Percorre os valores sem índice. Em Portugol, só existe o `para` com índice. |
| A função antes do uso | Em JavaScript, a ordem é livre para `function`; neste livro, deixamos as funções no topo para facilitar a leitura. |

---

## B.4 As armadilhas de quem vem do Portugol

| Em Portugol | Em JavaScript | O que acontece |
| --- | --- | --- |
| `leia(nota)` já dá um número | `prompt()` devolve **texto** | `"7" + "8"` dá `"78"`. Converta com `Number(...)`. |
| `7 / 2` dá `3` | `7 / 2` dá `3.5` | Para divisão inteira, `Math.floor(7 / 2)`. |
| `==` compara | `==` converte tipos antes | `0 == ""` é `true`. Use sempre `===`. |
| Variável sem valor é erro de compilação | Variável sem valor vale `undefined` | O programa roda e mostra `NaN` ou `undefined` mais adiante. |
| Índice fora do vetor é erro | `v[10]` num array de 4 dá `undefined` | Nenhum erro aparece: o valor errado se espalha nas contas. |
| `escreva(8.0)` mostra `8.0` | `console.log(8.0)` mostra `8` | Para mostrar uma casa, `(8).toFixed(1)`. |

O bloco abaixo mostra quatro dessas armadilhas de uma vez:

```javascript
console.log("7" + "8", Number("7") + Number("8"));
console.log(7 / 2, Math.floor(7 / 2));
console.log(0 == "", 0 === "");
const v = [8, 9, 5, 8];
console.log(v[10], v[10] + 1);
```

Saída:

```text
78 15
3.5 3
true false
undefined NaN
```
