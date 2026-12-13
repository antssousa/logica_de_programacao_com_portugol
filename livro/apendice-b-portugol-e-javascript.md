# Apêndice B – Referência rápida Portugol × JavaScript

Os capítulos 16 a 20 traduziram, aos poucos, tudo o que você sabia em Portugol para JavaScript. Este apêndice junta essas traduções numa tabela só, na ordem dos capítulos de Portugol. Use-o quando estiver escrevendo em JavaScript e lembrar "em Portugol eu faria assim... e aqui?".

Os blocos de JavaScript foram executados no Node.js 22, com `prompt()` simulado, como nos capítulos 16 a 18.

---

## B.1 Tabela geral

| Ideia (capítulo) | Linguagem | Como se escreve |
| --- | --- | --- |
| Estrutura (16) | Portugol | `programa {`<br>`  funcao inicio() { ... }`<br>`}` |
| | JavaScript | comandos soltos no arquivo |
| Fim de comando (16) | Portugol | fim da linha (`;` é erro) |
| | JavaScript | fim da linha (`;` opcional; neste livro, sem) |
| Comentário (16) | Portugol | `//` e `/* */` |
| | JavaScript | `//` e `/* */` |
| Variável (16) | Portugol | `inteiro idade = 15` |
| | JavaScript | `let idade = 15` |
| Constante (16) | Portugol | `const real MEDIA = 6.0` |
| | JavaScript | `const MEDIA = 6.0` |
| Tipos numéricos (16) | Portugol | `inteiro`, `real` |
| | JavaScript | `number` (um só) |
| Texto (16) | Portugol | `cadeia`, `caracter` |
| | JavaScript | `string` (um só) |
| Lógico (16) | Portugol | `verdadeiro`, `falso` |
| | JavaScript | `true`, `false` |
| Saída (16) | Portugol | `escreva("Média: ", m, "\n")` |
| | JavaScript | `console.log("Média:", m)` |
| Entrada (16) | Portugol | `leia(nota)` |
| | JavaScript | `nota = Number(prompt("Nota:"))` |
| Divisão (16) | Portugol | `7 / 2` é `3` entre inteiros |
| | JavaScript | `7 / 2` é `3.5`; inteira: `Math.floor(7 / 2)` |
| Resto (16) | Portugol | `%` |
| | JavaScript | `%` |
| Igualdade (17) | Portugol | `==`, `!=` |
| | JavaScript | `===`, `!==` |
| Lógicos (16 e 17) | Portugol | `e`, `ou`, `nao` |
| | JavaScript | `&&`, `\|\|`, `!` |
| Decisão (17) | Portugol | `se (c) { }`<br>`senao se (d) { }`<br>`senao { }` |
| | JavaScript | `if (c) { }`<br>`else if (d) { }`<br>`else { }` |
| Escolha (17) | Portugol | `escolha (x) {`<br>`  caso 1: ... pare`<br>`  caso contrario: ...`<br>`}` |
| | JavaScript | `switch (x) {`<br>`  case 1: ... break`<br>`  default: ...`<br>`}` |
| Enquanto (17) | Portugol | `enquanto (c) { }` |
| | JavaScript | `while (c) { }` |
| Faça-enquanto (17) | Portugol | `faca { } enquanto (c)` |
| | JavaScript | `do { } while (c)` |
| Para (17) | Portugol | `para (inteiro i = 0; i < n; i++) { }` |
| | JavaScript | `for (let i = 0; i < n; i++) { }` |
| Vetor (18) | Portugol | `real notas[4] = {8.0, 9.5, 5.0, 8.7}` |
| | JavaScript | `const notas = [8.0, 9.5, 5.0, 8.7]` |
| Tamanho do vetor (18) | Portugol | `u.numero_elementos(notas)` |
| | JavaScript | `notas.length` |
| Acrescentar no fim (18) | Portugol | não existe (tamanho fixo) |
| | JavaScript | `notas.push(7.0)` |
| Matriz (18) | Portugol | `inteiro m[2][3]` |
| | JavaScript | `Array.from({ length: 2 }, () => [0, 0, 0])` |
| Linhas e colunas (18) | Portugol | `u.numero_linhas(m)`, `u.numero_colunas(m)` |
| | JavaScript | `m.length`, `m[0].length` |
| Função com retorno (18) | Portugol | `funcao real media(real a, real b) {`<br>`  retorne ...`<br>`}` |
| | JavaScript | `function media(a, b) {`<br>`  return ...`<br>`}` |
| Função sem retorno (18) | Portugol | `funcao mostrar(cadeia t) { }` |
| | JavaScript | `function mostrar(t) { }` |
| Função de seta (18) | Portugol | não existe |
| | JavaScript | `const dobro = (x) => x * 2` |
| Por referência (18) | Portugol | `funcao trocar(inteiro &a, inteiro &b)` |
| | JavaScript | não existe para números: devolva os valores (`[x, y] = [y, x]`) |

---

## B.2 Bibliotecas e funções prontas

| Portugol | JavaScript | Resultado |
| --- | --- | --- |
| `mat.potencia(2.0, 10.0)` | `Math.pow(2, 10)` ou `2 ** 10` | `1024` |
| `mat.raiz(16.0, 2.0)` | `Math.sqrt(16)` | `4` |
| `mat.valor_absoluto(-3.0)` | `Math.abs(-3)` | `3` |
| `mat.maior_numero(7.0, 9.5)` | `Math.max(7, 9.5)` | `9.5` |
| `mat.arredondar(6.66, 1)` | `Math.round(6.66 * 10) / 10` | `6.7` |
| (para mostrar com 1 casa) | `(8).toFixed(1)` | `"8.0"` (texto) |
| `u.sorteia(1, 6)` | `Math.floor(Math.random() * 6) + 1` | um inteiro de 1 a 6 |
| `tx.numero_caracteres("Bia")` | `"Bia".length` | `3` |
| `tx.caixa_alta("maria")` | `"maria".toUpperCase()` | `"MARIA"` |
| `tx.caixa_baixa("CAIO")` | `"CAIO".toLowerCase()` | `"caio"` |
| `tx.obter_caracter("Caio", 0)` | `"Caio"[0]` | `"C"` |
| `tx.extrair_subtexto("Caio", 0, 2)` | `"Caio".slice(0, 2)` | `"Ca"` |
| `tx.posicao_texto("io", "Caio", 0)` | `"Caio".indexOf("io")` | `2` |
| `tp.cadeia_para_inteiro("42", 10)` | `parseInt("42")` | `42` |
| `tp.cadeia_para_real("7.5")` | `Number("7.5")` | `7.5` |

> **Curiosidade:** em JavaScript, uma `string` aceita `c[i]` para ler um caractere, coisa que o Portugol Studio recusa. Mas não dá para trocar um caractere assim: `c[0] = "X"` não muda nada.

---

## B.3 O mesmo programa nas duas linguagens

O programa abaixo lê a quantidade de alunos e as notas, calcula a média da turma e conta quantos ficaram acima dela. Ele usa quase tudo: entrada, vetor, laço, função e decisão.

**Em Portugol:**

```portugol
programa {
	funcao inicio() {
		inteiro n, acima = 0
		real notas[50]
		real m

		leia(n)
		para (inteiro i = 0; i < n; i++) {
			leia(notas[i])
		}

		m = media(notas, n)
		para (inteiro i = 0; i < n; i++) {
			se (notas[i] > m) {
				acima++
			}
		}
		escreva("Média: ", m, "\n")
		escreva("Acima da média: ", acima, "\n")
	}

	funcao real media(real v[], inteiro n) {
		real soma = 0.0
		para (inteiro i = 0; i < n; i++) {
			soma = soma + v[i]
		}
		retorne soma / n
	}
}
```

**Em JavaScript:**

```javascript
function media(v) {
  let soma = 0
  for (const nota of v) {
    soma = soma + nota
  }
  return soma / v.length
}

const n = Number(prompt())
const notas = []
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt()))
}

const m = media(notas)
let acima = 0
for (let i = 0; i < n; i++) {
  if (notas[i] > m) {
    acima++
  }
}
console.log("Média:", m)
console.log("Acima da média:", acima)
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
| `leia(nota)` já dá um número | `prompt()` devolve texto | `"7" + "8"` dá `"78"`. Converta com `Number(...)`. |
| `7 / 2` dá `3` | `7 / 2` dá `3.5` | Para divisão inteira, `Math.floor(7 / 2)`. |
| `==` compara | `==` converte tipos antes | `0 == ""` é `true`. Use sempre `===`. |
| Variável sem valor é erro de compilação | Variável sem valor vale `undefined` | O programa roda e mostra `NaN` ou `undefined` mais adiante. |
| Índice fora do vetor é erro | `v[10]` num array de 4 dá `undefined` | Nenhum erro aparece: o valor errado se espalha nas contas. |
| `escreva(8.0)` mostra `8.0` | `console.log(8.0)` mostra `8` | Para mostrar uma casa, `(8).toFixed(1)`. |

O bloco abaixo mostra quatro dessas armadilhas de uma vez:

```javascript
console.log("7" + "8", Number("7") + Number("8"))
console.log(7 / 2, Math.floor(7 / 2))
console.log(0 == "", 0 === "")
const v = [8, 9, 5, 8]
console.log(v[10], v[10] + 1)
```

Saída:

```text
78 15
3.5 3
true false
undefined NaN
```
