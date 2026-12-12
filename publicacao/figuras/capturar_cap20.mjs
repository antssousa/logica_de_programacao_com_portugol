// Tira a captura da página pronta do capítulo 20 (Exemplo 20.1) com os
// quatro alunos de teste lançados. Saída: livro/figuras/cap20-pagina-final.png
// Uso, na raiz do repositório:  node publicacao/figuras/capturar_cap20.mjs
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const raiz = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const md = fs.readFileSync(path.join(raiz, 'livro', 'capitulo-20-projeto-final-integrador.md'), 'utf8').split('\n');
const ini = md.indexOf('```html');
const fim = md.indexOf('```', ini + 1);
const html = path.join(os.tmpdir(), 'cap20-pagina.html');
fs.writeFileSync(html, md.slice(ini + 1, fim).join('\n'));

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 620, height: 400 }, deviceScaleFactor: 3 });
await page.goto('file://' + html);
const alunos = [['Ana', '8', '7', '9', '90'], ['Bia', '10', '9.5', '9', '100'],
                ['Caio', '6', '5', '4', '80'], ['Davi', '9', '9', '8', '60']];
for (const [nome, a, b, c, f] of alunos) {
  await page.fill('#nome', nome); await page.fill('#n1', a); await page.fill('#n2', b);
  await page.fill('#n3', c); await page.fill('#freq', f); await page.click('#lancar');
}
await page.screenshot({ path: path.join(raiz, 'livro', 'figuras', 'cap20-pagina-final.png'), fullPage: true });
await browser.close();
console.log('livro/figuras/cap20-pagina-final.png');
