# Motion Metáfora Tipográfica

Skill de motion vertical de anúncio: roteiro ou áudio entra, motion visual sincronizado sai.

Tipografia como personagem, metáfora visual simples, centro como palco, emenda conectada e legibilidade no celular. Sem SFX, sem trilha e sem legenda karaokê.

## O que ela faz

- Transforma roteiro ou locução em cenas curtas de motion tipográfico.
- Escolhe uma metáfora ou tese visual e faz ela voltar no CTA.
- Monta bloco de texto em dois níveis, com apoio pequeno encaixado na palavra-chave grande.
- Usa pouca cor: fundo sólido, texto neutro e uma cor de acento só.
- Conecta a saída de cada cena com a entrada da seguinte, variando a direção conforme o sentido.
- Segura texto importante legível e acelera cortando espera, não leitura.
- Quando um formato complexo não sai bem, cai para tipografia animada em vez de forçar dashboard fake.

## O que ela não faz

- Não adiciona nem sugere SFX, whoosh, clique sonoro, pop sonoro, riser ou trilha.
- Não escreve o roteiro no lugar do usuário.
- Não inventa preço, desconto, resultado, função ou número.
- Não força interface, catálogo, órbita ou card quando falta asset real ou a cena fica ilegível.

## Instalação no OpenCode

Clone este repositório direto para a pasta de skills do projeto:

```bash
git clone https://github.com/freyymotion/motion-metafora-tipografica.git .opencode/skills/motion-metafora-tipografica
```

A estrutura final no projeto fica assim:

```text
.opencode/skills/motion-metafora-tipografica/SKILL.md
.opencode/skills/motion-metafora-tipografica/references/
.opencode/skills/motion-metafora-tipografica/examples/
.opencode/skills/motion-metafora-tipografica/evals/
.opencode/skills/motion-metafora-tipografica/assets/
```

Para atualizar depois:

```bash
cd .opencode/skills/motion-metafora-tipografica
git pull
```

## Uso rápido

Mande o roteiro ou o áudio, e se tiver, logo, cores, prints e imagens de referência de tipografia. A skill extrai o sistema visual das referências sem copiar a arte.

Prompt curto:

```text
Use a skill Motion Metáfora Tipográfica. Vou mandar o roteiro ou o áudio, e posso mandar imagens de referência de tipografia para você extrair o sistema visual sem copiar a arte. Monte somente o motion visual sincronizado com a voz, cena a cena, com tempo, texto na tela, visual, entrada e transição. Não adicione SFX, não sugira SFX e não crie coluna de som. Se você não conseguir fazer algum formato direito, como dashboard, catálogo, órbita, chat ou card, não force: use só tipografia animada bem desenhada naquela cena e marque [fallback tipográfico]. Se faltar logo, cor ou print, use placeholder limpo e liste no final.
```

Para preview leve em celular, peça HTML único, sem instalar pacote pesado e sem Remotion. Remotion só quando o pedido for render, MP4 ou Remotion explicitamente.

## Estrutura

- `SKILL.md`: núcleo da skill, processo, regras absolutas, design, movimento, fallback e saída.
- `references/calibragem-frey.md`: calibragem de gosto e reprovações rápidas. Leia quando o resultado parecer bonito mas genérico, grande demais, parado demais ou PowerPoint.
- `references/`: detalhe de estruturas, sincronia, cor, safe zone, centro e escala, montagem de texto, movimento fluido, movimento do XML do usuário, catálogo de cenas, fallback e banco tipográfico.
- `examples/`: exemplos trabalhados e anti-exemplos.
- `evals/`: rubrica de nota e roteiros de teste fixos.
- `assets/modelo-cena.md`: modelo de entrega para copiar.

## Regras que reprovam rápido

- SFX ou sugestão de som.
- Várias cores nas letras ou visual colorido.
- Fundo mudando a cada cena.
- Bloco grande parado, encostado na borda ou sem respiro.
- Toda transição pra cima ou toda cena com o mesmo fade e scale.
- Cena assentando, parando morta e depois saindo.
- Fantasma nítido, fantasma descolado do grupo ou bolinha parada.
- Dashboard fake, card sem produto, número inventado ou logo errada.
- Texto importante que precisa ler duas vezes no celular.

Detalhe completo em `references/calibragem-frey.md`.

## Como melhorar a skill

1. Rode os roteiros de `evals/roteiros-teste.md` em conversa limpa.
2. Pontue com `evals/rubrica.md`, com evidência.
3. Anote cada correção do usuário palavra por palavra.
4. Correção repetida vira regra geral no arquivo certo. Nunca remendo de um roteiro só.
5. Mantenha o `SKILL.md` enxuto. Detalhe novo vai para `references/`.
6. Se a nota travar, teste remover instrução antes de adicionar outra.
7. Quando uma IA errar do mesmo jeito duas vezes, transforme o erro em anti-exemplo na calibragem.

## Privacidade

Não suba asset de cliente, roteiro confidencial, chave de API, print com dado sensível nem arquivo de outra pessoa sem permissão. Repositório público facilita clone e leitura por IA, mas qualquer pessoa pode copiar o conteúdo. Se surgir uma ideia renovadora que vire diferencial, volte o repositório para privado antes de subir essa parte.
