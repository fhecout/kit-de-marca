# Kit de marca

Uma skill que cria a marca de um negócio do zero. Ela **pergunta primeiro**, e só depois desenha: conceito, logo em SVG, cores, letra, tom de voz, aplicações, um brand book que abre no navegador e uma skill só da sua empresa.

![Exemplo: a marca da Ladeira](exemplo/capa.jpg)

## Como usar

**No Claude**
1. Baixe o [kit-de-marca.zip](kit-de-marca.zip).
2. Adicione o ZIP na área de skills, nas configurações do Claude.
3. Peça: `Use a skill kit-de-marca. Quero criar a marca da minha empresa.`

**No Claude Code**
Copie a pasta `kit-de-marca` para `~/.claude/skills/`.

**No ChatGPT ou em outra IA**
Abra o [PROMPT.md](PROMPT.md), copie tudo e cole em uma conversa nova.

## O que acontece

1. **Perguntas.** O que a empresa é, para quem vende, o que quer entregar, como fala, o que nunca pode parecer.
2. **Resumo.** Você confere antes de qualquer desenho.
3. **Três caminhos.** Com ideias diferentes. Você escolhe um ou mistura.
4. **Sistema.** Logo em todas as versões, cores com contraste medido, letra, estampas, voz e direção de foto.
5. **Aplicações.** As peças que fazem sentido para o seu ramo.
6. **Brand book.** Um HTML só, com os arquivos para baixar.
7. **A skill da sua empresa.** Depois dela, todo post, site ou proposta que você pedir já sai com a sua cara.

Se ficar em dúvida em qualquer etapa, ela pergunta antes de decidir.

Quanto mais detalhe você contar, melhor. Áudio transcrito, foto do lugar e print do Instagram ajudam muito.

## Exemplo

A **Ladeira** é uma oficina de bicicleta fictícia. Baixe [exemplo/marca-ladeira/brand-book.html](exemplo/marca-ladeira/brand-book.html) e abra no navegador. A [skill da empresa](exemplo/marca-ladeira/skill/SKILL.md) está na mesma pasta.

## Bom saber

- Confira o nome e o logo no INPI antes de usar.
- Foto realista depende de a sua IA gerar imagem. Sem isso, as cenas saem ilustradas, com a direção de foto pronta.
- O script `montar.py` só usa Python, sem instalar nada. Os PNG automáticos precisam do Chrome; sem ele, baixe os PNG pelo brand book.

Licença MIT. As fontes do exemplo, Familjen Grotesk e Figtree, seguem a SIL Open Font License.

Feito por [@versaonaofinalizada](https://www.instagram.com/versaonaofinalizada).
