# Remotion: motor de render

> Ler quando for implementar ou renderizar o motion de verdade em projeto Remotion, ou quando o usuário citar Remotion. Fonte oficial: https://github.com/remotion-dev/skills, skill remotion-best-practices, que é um roteador para as sub-skills de criar, markup, studio, render, legendas e licença.

## Divisão de trabalho

- **Nossa skill decide**: metáfora, cenas, hierarquia, cor, rig, emenda conectada, ritmo e sincronia com a voz.
- **Remotion executa**: composição React quadro a quadro, preview no Studio e render do MP4.
- Remotion sozinho não tem gosto de anúncio. Nossa skill sozinha não renderiza MP4. Juntas fecham o ciclo.

## Regras de implementação que importam

- Animação nasce de `useCurrentFrame()` com `interpolate()`. CSS `transition` e `animation` não renderizam certo no Remotion.
- Curvas da nossa skill viram `Easing.bezier(...)` com os mesmos números. Pop elástico vira `Easing.spring(...)` só em elemento pequeno com momentum.
- Segundos viram frames com `fps` de `useVideoConfig()`, expressão no próprio nó, tipo `durationInFrames={2 * fps}`.
- Assets em `public/` com `staticFile()`. Logo e print reais entram por aí, nunca redesenhados.
- Render só quando o usuário pedir explicitamente MP4, export ou render. Antes disso, preview.

## Emenda conectada no Remotion

- `TransitionSeries` já faz as duas cenas tocarem juntas durante a transição, encurtando a timeline pelo overlap. É a base técnica da nossa emenda de 0,12 a 0,25s, ou seja, 4 a 8 frames a 30fps.
- Fade, slide e wipe prontos não bastam para o nosso rig. A apresentação da transição precisa ser customizada: câmera global única atravessando a troca, mesmo vetor, elemento ponte herdado na mesma posição e velocidade.
- `springTiming` para emenda com momentum de impacto, `linearTiming` com easing para emenda de deslize contínuo.
- Motion blur na transição existe e ajuda no impacto, com moderação para não borrar leitura.
- Cena grande ganha componente próprio. Pai mantém nome, timing e props de cada cena visíveis.

## HTML, prévia e MP4

- **Prévia no navegador: dá.** Studio abre no navegador e o `@remotion/player` toca a composição dentro de uma página React. É prévia de verdade, quadro a quadro, mas ainda não é arquivo.
- **MP4 direto da página: dá com limite.** O `@remotion/web-renderer` renderiza no navegador com WebCodecs, mas só um subconjunto de elementos e estilos é suportado. Ele reconstrói a cena num canvas, não é screenshot pixel a pixel. Blur de fantasma, glow, filtro e efeito podem sair diferentes da prévia ou quebrar.
- **MP4 garantido igual à prévia: Node mais Chrome headless.** `npx remotion render` em PC, servidor ou nuvem. É o caminho confiável para entrega.
- HTML isolado de prévia, sem Node por trás, não vira render confiável só colando Remotion. Botão de exportar no navegador é experimental para o nosso estilo.

## Licença

Remotion é grátis para indivíduo e organização de até 3 pessoas. Acima disso precisa de licença de empresa. Avisar se o contexto for equipe maior, sem travar o trabalho.

## Instalação citada pelo usuário

`npx skills add remotion-dev/skills --skill remotion-best-practices`

Dentro de projeto Remotion já criado, o caminho oficial é `npx remotion skills add`. Projeto novo pode nascer com skills usando `npx create-video@latest --skills`.
