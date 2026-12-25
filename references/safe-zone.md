# Safe zone: grid do usuário

> Ler em toda cena vertical. Grid de Reels passado pelo usuário, com o motivo dele: texto pode sair da visualização e deixar de ser confortavelmente visível. Safe zone não é só fugir da interface do app, é respiro para ler sem esforço.

## Medidas em 1080x1920

- **Topo: 250px** livres. Título do Reels, câmera e interface moram aí.
- **Baixo: 420px** livres. Nome, legenda, áudio e botões moram aí.
- **Esquerda: 70px** livres.
- **Direita em cima: 55px** livres, só na parte alta.
- **Direita embaixo: 193px** livres, por causa da coluna de curtir, comentar, compartilhar e áudio.
- A faixa da direita aperta a partir de mais ou menos **865px do topo**. Acima disso a cena pode respirar mais para a direita, abaixo disso não.

Área útil de leitura: de x 70 até x 887 na parte de baixo, ou seja, **817px de largura máxima** para texto principal. Na parte alta, até x 1025. Altura útil: de y 250 até y 1500.

## Em porcentagem, para qualquer tamanho

- Esquerda 6,5% da largura. Direita 5,1% em cima e 17,9% embaixo.
- Topo 13% da altura. Baixo 21,9% da altura.
- Em 720x1280, exportação comum: esquerda 47, direita 37 em cima e 129 embaixo, topo 167, baixo 280.

## Regra de conforto, além do grid

- Texto de leitura **nunca encosta** na borda da safe zone. A borda é limite de emergência, não alvo. Respiro extra por dentro, principalmente na direita.
- Antes de animar, medir a **linha mais larga** da cena. Se passar de 817px em 1080 de largura, diminuir a fonte ou quebrar a linha. Nunca deixar a última letra vazar da tela.
- Conferir no **frame de maior escala**, não só no repouso. Zoom de câmera, pop e emenda aumentam o texto. Se no pico ele sai da safe zone, a cena está errada mesmo que parada pareça certa.
- Quem pode sangrar para fora: fundo, bolinha, forma decorativa e texto fantasma desfocado. Quem nunca sangra: texto principal, número, preço, logo, CTA e ícone que carrega o sentido.
- Palavra gigante de impacto é passagem de câmera, nunca pouso. No pouso ela cabe inteira e com folga, em escala contida. Ver `centro-escala.md`.
- Logo e slogan do fechamento ficam no **centro exato da tela**, centro geométrico mesmo, sem deslocar para a área útil. Logo não segue o degrau da direita porque nasce em tamanho moderado, longe das bordas. Se a logo precisa deslocar para caber, ela está grande demais.
- Card, dashboard e print também respeitam a safe zone. Interface falsa colada na borda denuncia o truque e briga com os botões do app.

## Erros reais que criaram esta regra

- "Histórico de cada mudança" com a última letra cortada na borda direita. Correção: fonte menor ou quebra que caiba em 817px.
- "Você controla quem acessa." vazando para a direita. Correção: idem, o ponto final também precisa caber com respiro.
- Nome da marca gigante cortado dos dois lados durante a emenda, competindo com a cena anterior ainda visível. Correção: sangria só no fantasma desfocado, nome principal pousa inteiro.

## Conferência rápida por cena

1. Linha mais larga cabe em 817px com respiro?
2. No maior zoom da cena, texto continua dentro?
3. Algo importante mora nos 250 de cima, 420 de baixo ou 193 da direita embaixo?
4. Só fundo e fantasma sangram?

Se qualquer resposta reprovar, ajustar fonte, quebra ou enquadramento antes de mexer no movimento.
