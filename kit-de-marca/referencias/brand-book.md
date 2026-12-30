# Brand book em HTML

Um arquivo só, que abre com dois cliques, sem internet e sem instalar nada. Deve parecer uma exposição da marca, não um documento.

## Capítulos
1. **Abertura:** símbolo, nome e uma animação de entrada discreta, feita com as peças do símbolo.
2. **Essência:** conceito, propósito, posicionamento, personalidade, valores, público, voz e a história do símbolo contada em passos.
3. **Manifesto e frases** (propostas).
4. **Sistema visual:** visualizador do logo por versão e fundo, construção com medidas, área livre, mínimos, usos errados, cores com clique para copiar, contraste, letra aplicada, ícones, grafismos.
5. **Aplicações**, um capítulo por grupo do kit escolhido.
6. **Fotografia:** faz, evita, tratamento, cenas.
7. **Arquivos:** tudo para baixar, separando **oficial** (logo, cores) de **proposta** (peças).

No kit essencial, fique com 1, 2, 4, uma página de aplicações e 7.

## Direção
- Cada capítulo com ritmo próprio: página inteira, texto grande, galeria, assimetria. Evite sequência de cartões iguais.
- Use as cores da marca como fundo de capítulos inteiros.
- Título grande, espaço vazio generoso, texto curto.
- Não copie o layout do exemplo do repositório. Ele mostra o funcionamento, não o estilo.

## Montagem com `scripts/montar.py`
```
python3 scripts/montar.py caminho/marca-<empresa>
```
Lê `marca.json`, `book/pecas.js` e `book/capitulos.html`. Gera `logo/*.svg`, os PNG (se houver Chrome ou Chromium), `contraste.md` e `brand-book.html`.

### marca.json
```json
{
  "nome": "Empresa", "slug": "empresa", "frase": "...",
  "cores": [
    {"id":"principal","nome":"...","hex":"#...","uso":"..."},
    {"id":"destaque","nome":"...","hex":"#...","uso":"..."},
    {"id":"texto","nome":"...","hex":"#...","uso":"..."},
    {"id":"fundo","nome":"...","hex":"#...","uso":"..."},
    {"id":"branco","nome":"Branco","hex":"#FFFFFF","uso":"..."}
  ],
  "letras": {
    "titulo": {"familia":"...","peso":800,"arquivo":"fontes/titulo.woff2"},
    "texto":  {"familia":"...","peso":400,"arquivo":"fontes/texto.woff2"}
  },
  "logo": {
    "simbolo": {"caixa":[0,0,100,100], "svg":"<path fill=\"{corpo}\" .../><path fill=\"{detalhe}\" .../>"},
    "nome":    {"caixa":[0,0,400,120], "svg":"<path fill=\"{nome}\" .../><path fill=\"{pingo}\" .../>"},
    "horizontal": {"escala_nome":0.6, "espaco":24, "ajuste_y":0},
    "vertical":   {"escala_nome":0.5, "espaco":24, "ajuste_x":0}
  },
  "tons": {
    "fundo":     {"corpo":"principal","detalhe":"destaque","nome":"texto","pingo":"destaque"},
    "principal": {"corpo":"branco","detalhe":"destaque","nome":"branco","pingo":"destaque"},
    "texto":     {"corpo":"branco","detalhe":"destaque","nome":"branco","pingo":"destaque"},
    "destaque":  {"corpo":"principal","detalhe":"texto","nome":"texto","pingo":"principal"}
  }
}
```
As cinco cores acima são obrigatórias; pode acrescentar outras. As chaves `{corpo}`, `{detalhe}`, `{nome}` e `{pingo}` são trocadas pela cor certa de cada fundo. `arquivo` da letra é opcional: com ele, a fonte vai embutida e a exportação em PNG sai com a letra certa. Só embuta fonte cuja licença permita.

### book/pecas.js
```js
peca('cartao-frente', {titulo:'Cartão · frente', grupo:'Papelaria', w:1063, h:591, tipo:'proposta',
  svg: () => fundo('principal',1063,591) + logo('horizontal',80,80,360,'principal')
           + texto(80,500,'Frase curta',{tam:44,cor:'branco'})});
```
Funções prontas: `cor(id)`, `fundo(cor,w,h)`, `logo(versao,x,y,largura,tom)` com versão `horizontal`, `vertical`, `simbolo` ou `nome`, `texto(x,y,conteudo,{tam,cor,peso,letra,ancora,espaco})`, `linhas(x,y,[...],{tam,altura,...})`. O resto é SVG normal. Use medidas finais: 90 × 50 mm em 300 dpi dá 1063 × 591.

### book/capitulos.html
```html
<section class="cap tom-principal" data-titulo="Papelaria">
  <h2>Papelaria</h2>
  <figure data-peca="cartao-frente"></figure>
</section>
```
Classes: `tom-fundo`, `tom-branco`, `tom-principal`, `tom-texto`, `tom-destaque`; `grade g2`, `g3`, `g4`; `cheio` (de borda a borda); `grande` (texto de abertura). Blocos prontos: `<div data-logo="horizontal" data-tom="principal">` (o logo oficial; use sempre este, nunca o nome digitado como título), `<div data-visor-logo>`, `<div data-cores>`, `<div data-contraste>` e `<div data-arquivos>`. Acrescente um `<style>` no arquivo para dar a direção própria do livro.

O modelo já traz índice, progresso, setas do teclado, ampliação, baixar PNG e SVG no tamanho final, ZIP com tudo, copiar cor, impressão e respeito a movimento reduzido.

## Revisão
Abra no navegador se puder e diga o que conferiu e o que não conferiu.
- Nenhum erro no console, nenhuma figura vazia, nenhum texto cortado ou encavalado.
- Funciona no celular e aberto direto do disco.
- Todo botão faz alguma coisa. Os arquivos baixados abrem no tamanho certo.
- Logo igual em todas as peças. Só cores da paleta.
- Português revisado, nenhum dado inventado, propostas identificadas.
