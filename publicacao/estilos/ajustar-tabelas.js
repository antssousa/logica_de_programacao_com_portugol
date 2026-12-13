// Ajuste das tabelas para o PDF impresso, rodado no Chromium por gerar_pdf.mjs.
// Regra: um comando de código dentro de uma célula de tabela nunca é partido
// em duas linhas. Para isso, cada `código` de célula fica numa linha só
// (white-space: pre). Se a tabela passar da largura da mancha:
//   1) o texto de saída (colunas Saída, Resultado...) e os trechos sem cara de
//      comando voltam a poder quebrar;
//   2) a fonte da tabela diminui aos poucos, até 0,70 em (cerca de 7,4 pt),
//      com menos espaço interno nas células;
//   3) só então os códigos mais longos voltam a poder quebrar. Isso é tratado
//      como aviso: a tabela deve ser reescrita no Markdown.
// Devolve a lista de avisos.
(() => {
  // Mede com a página na largura da mancha (16 cm - 2,0 - 2,3 cm = 117 mm),
  // dividida pela escala de impressão que gerar_pdf.mjs informa.
  const raiz = document.documentElement;
  raiz.style.width = window.LARGURA_MANCHA || '117mm';
  const W = document.body.clientWidth;
  const largura = t => t.getBoundingClientRect().width;
  const cabe = t => largura(t) <= W + 0.5;
  const pareceComando = s => /[()=<>{}\[\];+*\/%!]/.test(s);
  const colunaDeSaida = /Saída|Resultado|vê|Mensagem|textContent/i;
  const avisos = [];
  for (const t of document.querySelectorAll('table')) {
    const codigos = [...t.querySelectorAll('td code, th code')];
    codigos.forEach(c => { c.style.whiteSpace = 'pre'; });
    if (cabe(t)) continue;
    const cabecalho = [...t.querySelectorAll('thead th')].map(h => h.textContent);
    const ehSaida = c => colunaDeSaida.test(cabecalho[c.closest('td, th').cellIndex] || '');
    codigos.filter(c => ehSaida(c) || !pareceComando(c.textContent))
      .forEach(c => { c.style.whiteSpace = 'normal'; });
    const celulas = [...t.querySelectorAll('th, td')];
    let tam = 0.9;
    while (!cabe(t) && tam > 0.71) {
      tam -= 0.02;
      t.style.fontSize = tam.toFixed(2) + 'em';
      if (tam < 0.85) celulas.forEach(c => { c.style.paddingLeft = c.style.paddingRight = tam < 0.75 ? '0.2em' : '0.25em'; });
    }
    const longos = codigos.filter(c => c.style.whiteSpace === 'pre')
      .sort((a, b) => b.textContent.length - a.textContent.length);
    for (const c of longos) {
      if (cabe(t)) break;
      c.style.whiteSpace = 'normal';
    }
    const partidos = longos.filter(c => c.style.whiteSpace === 'normal' && c.getClientRects().length > 1);
    const cab = cabecalho.join(' | ');
    if (partidos.length) avisos.push(`código partido na tabela [${cab}]: ${partidos.map(c => c.textContent).join(' ; ')}`);
    if (!cabe(t)) avisos.push(`tabela mais larga que a mancha: [${cab}]`);
  }
  raiz.style.width = '';
  return avisos;
})()
