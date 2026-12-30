# A skill da empresa

Escreva `skill/SKILL.md` com os valores finais. Nenhum campo vazio, nenhum "ver arquivo tal" para o que cabe no texto: a skill precisa funcionar sozinha, em qualquer conversa.

```markdown
---
name: marca-<empresa>
description: Aplica a marca da <Empresa> em posts, sites, propostas, apresentações e textos. Use sempre que o pedido for material da <Empresa>.
---
# Marca <Empresa>

**Frase da marca:** ...
**Ideia central:** ... e como ela aparece no símbolo.
**Fala com:** ...
**Traços e limites:** ...
**Nunca parecer:** ...

## Cores
| Nome | HEX | Usar em | Texto que pode ir por cima |
Proporção de uso: ...

## Letra
Título: família, peso, link. Texto: família, peso, link. Escala: ...

## Logo
SVG completo do horizontal e do símbolo.
Cor do logo em cada fundo. Área livre. Tamanho mínimo. O que nunca fazer.
Nunca escreva o nome em fonte no lugar do logo.

## Grafismos
O módulo em SVG, as estampas e quando usar cada uma.

## Voz
Fala assim / não fala assim. Palavras da casa. Palavras proibidas.

## Receitas
Post 1080 × 1350: ... Story: ... Proposta em PDF: ... Página de site: ...
(margem, tamanho do título, onde vai o logo, que grafismo usar)

## Se faltar informação
Pergunte antes de inventar preço, data, endereço, promoção ou depoimento.

## Antes de entregar
- Só cores da tabela, só pares permitidos.
- Logo inteiro, com área livre, na versão certa para o fundo.
- No máximo um ponto de destaque.
- Nenhuma palavra proibida.
- Quem cobrisse o logo ainda reconheceria a marca?
```

## Teste
Abra um pedido novo usando só a skill, por exemplo "faça um post avisando que sábado abrimos mais cedo". Compare com o brand book. Se sair diferente, corrija **a skill**, não só o post. Mostre o teste para a pessoa.

## Como a pessoa instala
Explique só para o aplicativo que ela usa. Os menus mudam: se puder pesquisar, confira o caminho atual antes de explicar.
- **Claude:** compacte a pasta `skill` em ZIP e adicione na área de skills, dentro das configurações.
- **Claude Code:** copie a pasta para `~/.claude/skills/marca-<empresa>/`.
- **ChatGPT e outros:** cole o texto nas instruções de um projeto ou de um GPT próprio e anexe os SVG.
