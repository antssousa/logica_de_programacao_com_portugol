// Junta os capítulos num único Markdown pronto para o Pandoc.
// - Ordem: livro/apresentacao.md, livro/capitulo-*, livro/apendice-*, textos/99-*. Os créditos
//   (textos/00-*) entram pelo gerar.sh, logo depois da folha de rosto.
//   (livro/00-sumario.md é o plano do livro e fica de fora.)
// - Troca cada bloco ```mermaid por uma imagem PNG gerada no Chromium.
// - Troca tabulação por 4 espaços dentro de blocos de código (os leitores de eBook
//   ignoram tab-size) e tira as marcas internas "erro", "infinito", "nao", "trecho".
// - Blocos ```saida (o que o programa mostra no console) saem com a classe
//   "saida", que o CSS desenha diferente do código, com o rótulo "Saída".
// - Blocos marcados "numerado" (```portugol erro numerado) saem com o número de
//   cada linha à esquerda, para o texto poder citar "linha 3".
// Uso: node publicacao/preparar.mjs   (na raiz do repositório)
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const raiz = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const pub = path.join(raiz, 'publicacao');
const build = path.join(pub, 'build');
const figs = path.join(build, 'figuras');
fs.mkdirSync(figs, { recursive: true });
// Figuras desenhadas (livro/figuras/*.svg e *.png): o Markdown aponta para
// figuras/<nome>, então basta copiá-las para build/figuras.
const figLivro = path.join(raiz, 'livro', 'figuras');
if (fs.existsSync(figLivro)) {
  for (const f of fs.readdirSync(figLivro)) fs.copyFileSync(path.join(figLivro, f), path.join(figs, f));
}

const livro = path.join(raiz, 'livro');
const lista = [
  path.join(livro, 'apresentacao.md'),
  ...fs.readdirSync(livro).filter(f => /^capitulo-\d+.*\.md$/.test(f)).sort().map(f => path.join(livro, f)),
  ...fs.readdirSync(livro).filter(f => /^apendice-.*\.md$/.test(f)).sort().map(f => path.join(livro, f)),
  ...fs.readdirSync(path.join(pub, 'textos')).filter(f => f.startsWith('99-')).map(f => path.join(pub, 'textos', f)),
];

// O Pandoc apaga os espaços do começo de um `código`. Numa tabela, isso
// entorta as saídas desenhadas linha a linha (`<br>`), como o troféu do
// cap. 2. Esses espaços viram espaços não separáveis, que o Pandoc mantém.
function espacosIniciais(l) {
  if (!l.startsWith('|')) return l;
  return l.split('`')
    .map((p, i) => (i % 2 ? p.replace(/^ +/, s => ' '.repeat(s.length)) : p))
    .join('`');
}

const diagramas = [];
let saida = '';
for (const arq of lista) {
  const nome = path.basename(arq, '.md');
  const linhas = fs.readFileSync(arq, 'utf8').split('\n');
  let dentro = null, buf = [], n = 0, numerado = false;
  const out = [];
  for (const l of linhas) {
    const m = l.match(/^```\s*([\w-]*)(.*)$/);
    if (!dentro && m && l.startsWith('```')) {
      dentro = m[1] || 'text'; buf = []; numerado = /\bnumerado\b/.test(m[2]); continue;
    }
    if (dentro && l.startsWith('```')) {
      if (dentro === 'mermaid') {
        n++;
        const id = `${nome}-fig${n}`;
        diagramas.push({ id, codigo: buf.join('\n') });
        out.push(`![](figuras/${id}.png){.diagrama}`);
      } else {
        const cls = dentro === 'text' ? '' : dentro;
        out.push('```' + cls);
        const w = String(buf.length).length;
        out.push(...buf.map((b, i) => (numerado ? String(i + 1).padStart(w) + ' │ ' : '') + b.replace(/\t/g, '    ')));
        out.push('```');
      }
      dentro = null; continue;
    }
    (dentro ? buf : out).push(dentro ? l : espacosIniciais(l));
  }
  saida += out.join('\n') + '\n\n';
}
fs.writeFileSync(path.join(build, 'livro.md'), saida);

// Renderiza os diagramas Mermaid em PNG (3x, nítido no papel e no eBook).
const browser = await chromium.launch();
const page = await browser.newPage({ deviceScaleFactor: 3 });
await page.setContent('<html><body style="margin:0;background:#fff"><div id="d"></div></body></html>');
await page.addScriptTag({ url: 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js' });
await page.evaluate(() => mermaid.initialize({ startOnLoad: false, theme: 'neutral', fontFamily: 'DejaVu Sans, sans-serif' }));
for (const { id, codigo } of diagramas) {
  await page.evaluate(async ([id, codigo]) => {
    const { svg } = await mermaid.render('m' + id.replace(/\W/g, ''), codigo);
    document.getElementById('d').innerHTML = svg;
  }, [id, codigo]);
  await page.locator('#d svg').screenshot({ path: path.join(figs, id + '.png') });
}
await browser.close();
console.log(`${lista.length} arquivos, ${diagramas.length} diagramas -> ${path.relative(raiz, build)}/livro.md`);
