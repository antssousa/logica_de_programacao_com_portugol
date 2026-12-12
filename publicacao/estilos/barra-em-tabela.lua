-- Em tabela Markdown, o "|" dentro de código precisa ser escrito "\|" para não
-- fechar a célula. O GitHub tira a barra, mas o Pandoc a mantém dentro da
-- crase, e o PDF mostrava `\|\|` no lugar de `||`. Este filtro tira a barra
-- do código que está dentro de tabelas.
local function sem_barra(el)
  el.text = el.text:gsub('\\|', '|')
  return el
end

function Table(tbl)
  return pandoc.walk_block(tbl, { Code = sem_barra })
end
