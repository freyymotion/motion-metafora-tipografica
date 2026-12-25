# Movimento do XML do usuário

> XML simples passado pelo usuário, 1080x1920, 30fps, 6,4s, cinco formas arredondadas de 100px, uma por cena, todas passando pelo centro exato 540,960. Sem câmera, sem null, sem blur, sem bounce. O movimento é da própria parte. Não copiar forma nem cor; o que fica é a gramática de movimento abaixo.

## O que acontece cena a cena

### Cena 1, zoom in e out, 0 a 1265ms

- Escala 14,05 -> 1,73 e opacidade 0 -> 1 em cerca de 634ms, curva `cubic-bezier(0, 1, 0, 1)`.
- Depois escala 1,73 -> 0,005 e opacidade 1 -> 0 em cerca de 600ms, escala com `cubic-bezier(0.918, 0, 1, 0.146)` e opacidade com `cubic-bezier(1, 0, 1, 0)`.
- Entra gigante apagada, assenta rápido com cauda longa, depois encolhe até virar ponto acelerando.

### Cena 2, aproveita o zoom out anterior, zoom in e sai para a esquerda, 1233 a 2332ms

- Começa 32ms antes da cena 1 acabar. Quando a anterior vira ponto no centro, esta já está gigante e transparente no mesmo centro.
- Escala 14,59 -> 1 e opacidade 0 -> 1 em cerca de 667ms, curva `cubic-bezier(0, 1, 0, 1)`.
- A saída para a esquerda começa aos 1550ms, enquanto a escala ainda está assentando até 1917ms. Vai de x 540 até x -171 em cerca de 767ms, curva `cubic-bezier(0.755, 0, 0.196, 1)`.
- Quando a escala chega em 1, a forma já está no meio do caminho para fora. Nunca para no centro. Sem fade de saída.

### Cena 3, entra da direita e encolhe, 2033 a 3199ms

- Começa 299ms antes da cena 2 acabar, enquanto a anterior ainda sai para a esquerda.
- Entra de x 1251 até o centro x 540 em cerca de 1034ms, curva `cubic-bezier(0, 1, 0, 1)`. Por causa da curva, cerca de 96% do caminho acontece nos primeiros 300ms; o resto é deriva lenta até o centro.
- O encolhimento começa aos 2350ms, com a forma já quase no centro e ainda derivando. Escala 1 -> 0 em cerca de 833ms, curva `cubic-bezier(0.842, 0, 0.331, 1)`.
- Sem fade. Entra deslizando, já começa a encolher e vira ponto.

### Cena 4, zoom in e sai para baixo, 3000 a 4432ms

- Começa 199ms antes da cena 3 acabar.
- Escala 19,79 -> 1 e opacidade 0 -> 1 em cerca de 700ms, curva `cubic-bezier(0, 1, 0, 1)`.
- A saída para baixo começa aos 3483ms, enquanto a escala ainda assenta até 3716ms. Vai de y 960 até y 2130 em cerca de 867ms, curva `cubic-bezier(0.893, 0, 1, 0.167)`, acelerando.
- Fade de saída só no finalzinho do caminho para baixo.

### Cena 5, final, entra de cima e encolhe, 4400 a 6399ms

- Começa 32ms antes da cena 4 acabar.
- Entra de y -129 até o centro y 960 em cerca de 800ms, opacidade 0 -> 1 junto, curvas fortes de ease-out perto de `cubic-bezier(0, 1, 0, 1)`. Cerca de 99% do caminho nos primeiros 400ms.
- O encolhimento começa aos 4816ms, ainda na deriva final para o centro. Escala 1 -> 0,003 em cerca de 1567ms, curva `cubic-bezier(0.913, 0, 1, 1)`: fica quase no tamanho cheio por um tempo e só some acelerando no fim.
- Sem fade de saída.

## Gramática que fica para a skill

- **Centro é ponto de passagem, não de parada**: toda parte passa pelo centro exato, mas quase nunca para nele. Chegar e já estar saindo é o movimento.
- **Entrada zoom**: escala gigante, de 8 a 20 vezes o tamanho final conforme o elemento, encolhendo até o tamanho de leitura em 0,63 a 0,70s, opacidade 0 -> 1 sincronizada, curva assinatura `cubic-bezier(0, 1, 0, 1)`. Começo muito rápido e cauda longa de assentamento. É o contrário de pop que cresce do pequeno.
- **Entrada deslizando**: vem de fora da tela, do lado oposto ao da saída anterior, viajando na mesma direção que a anterior saiu. Curva `cubic-bezier(0, 1, 0, 1)`, quase todo o caminho no primeiro terço do tempo e deriva lenta no resto.
- **Saída começa antes da entrada acabar**: deslize de saída começa com a escala ainda assentando; encolhimento começa com a deriva para o centro ainda acontecendo. Sobreposição interna de movimento é regra, não exceção.
- **Saída encolhendo até ponto**: escala até perto de zero no centro, curva forte de ease-in perto de `cubic-bezier(0.9, 0, 1, 0.14)`, 0,6 a 0,85s nas partes comuns. Fica quase cheio no começo e some acelerando no fim.
- **Saída deslizando para fora**: esquerda ou baixo, acelerando, curvas perto de `cubic-bezier(0.76, 0, 0.2, 1)` na horizontal e `cubic-bezier(0.89, 0, 1, 0.17)` na vertical, 0,77 a 0,87s.
- **Direção encadeia**: saiu para a esquerda, a próxima entra da direita viajando para a esquerda. Saiu para baixo, a próxima entra de cima viajando para baixo. Encolheu até ponto, a próxima nasce gigante e transparente no mesmo centro.
- **Overlap entre cenas**: encolhimento até ponto entrega para entrada gigante com overlap de 0 a 50ms. Saída deslizando entrega para a próxima com overlap de 200 a 300ms, a próxima já entrando enquanto a anterior ainda sai.
- **Fade do jeito dele**: fade in sincronizado com a entrada zoom ou deslizando. Na saída, fade só no finalzinho ou nem aparece no XML; quem tira a parte de cena é encolher ou deslizar, não apagar. Manter o fade out sutil e tardio pedido pelo usuário, sem apagar a parte cedo.
- **Sem bounce, sem overshoot, sem câmera**: nada passa do tamanho final e volta, nada quica. Curva de entrada extrema e curva de saída extrema fazem o impacto.
- **Tempo de parte simples**: 1,1 a 1,43s por parte, fechamento perto de 2s. Parte com pill, dedo ou bolinhas pode esticar um pouco, mas mantendo a saída começando antes da entrada acabar.

## Tradução para texto e logo

- Bloco de texto entra com escala de 6 a 9 vezes, cortado e transparente no começo, assentando no tamanho contido de leitura dentro da safe zone. O gigante é passagem, o pouso é contido.
- Pill, ícone e símbolo da logo podem entrar com escala maior, de 10 a 14 vezes, porque aguentam virar massa de cor na tela.
- Acentos continuam: seta e underline desenham depois da palavra, dedo clica, bolinha entra em cascata. Eles acontecem durante a cauda de assentamento, antes da saída ganhar velocidade.
- Fechamento da logo segue a cena final do XML: entra de cima ou gigante, fica quase no tamanho cheio segurando a leitura do slogan e encolhe até ponto acelerando só no fim, se for loop. Se for parada final, segurar antes de encolher.

## Legibilidade manda no tempo da movi

Regra do usuário: tem várias animações de movimento e ele pode passar mais XMLs depois, cada um mostrando uma parte. Mas texto importante tem que ser legível. Cena curta demais com muita informação não dá para ler. A velocidade da movi depende da importância da cena, de quanta informação ela carrega, de para quem o vídeo vai e de como o roteiro chega.

### Cena importante anda mais lenta

- Cena importante é benefício principal, número ou preço, instrução e CTA, nome da marca, logo e slogan, bloco com muita palavra, ou qualquer texto que o público ainda não conhece.
- Entrada mais lenta: zoom ou deslize de 0,85 a 1,15s em vez de 0,63 a 0,70s, mantendo a curva assinatura. Como a curva entrega quase tudo no começo, o texto fica legível cedo e a cauda vira assentamento calmo.
- Segura legível um pouquinho: 0,6 a 1,2s de leitura conforme a quantidade de palavras, com movimento quase parado, deriva de poucos pixels ou escala de 1 para 0,97. Segurar não é congelar morto, é deixar ler.
- Saída vai devagar e depois de uma vez: encolhimento ou deslize de 0,8 a 1,1s com ease-in forte, primeira metade mexendo pouco e o fim acelerando de uma vez para fora ou até ponto.
- A próxima parte só começa a entrar depois que a leitura acabou, overlap curto de 100 a 200ms, para não roubar atenção do texto importante.

### Cena de passagem pode ser rápida

- Palavra curta, repetição, emoção, item simples de lista e transição usam a movi rápida do XML: parte de 1,1 a 1,43s, centro como passagem, saída começando antes da entrada acabar.
- Se a cena tem pouca informação, segurar ela mata o ritmo. Rápida nela, lenta na importante. O contraste é o ritmo.

### Como decidir o tempo de cada cena

- Contar a informação, não só as palavras: número, nome novo, instrução e benefício pesam mais que palavra conhecida.
- Referência de leitura em anúncio: bloco de 2 a 4 palavras conhecidas aguenta 1,1 a 1,43s. Bloco de 5 a 8 palavras ou com informação nova pede 1,8 a 2,6s. CTA, logo e slogan seguram mais que o resto.
- Com locução, o tempo da fala manda e a movi acompanha, com a cauda de saída depois da última palavra da parte. Sem locução, quem manda é o tempo de leitura.
- Público que não conhece o produto, público mais velho ou roteiro denso pedem movi mais lenta nas cenas importantes. Público acostumado com vídeo rápido e texto curto aguenta a movi rápida em mais cenas.
- Como o roteiro chega importa: quebra de linha, destaque, pausa marcada e ordem das informações dizem o que é importante. Se o roteiro não marca, inferir pela função de cada parte e não tratar tudo com o mesmo tempo.
- Nunca resolver cena cheia só acelerando. Se não cabe legível, quebra a informação em duas partes ou estica a cena. Legibilidade ganha de ritmo.
