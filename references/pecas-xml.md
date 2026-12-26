# XML de referência do usuário

Peças reais exportadas pelo usuário do AbsentMotion/Alight Motion.
A IA não inventa animação nova quando existe peça aqui que serve:
copia a estrutura, troca texto/cor e ajusta tempo pela direção em
`references/ritmo-e-sentido.md`.

## Como usar uma peça

O manifest `references/pecas.json` é a fonte da verdade da biblioteca:
id é o número do catálogo (identidade pela função e pelo conteúdo) e
`arquivo` é o XML real que contém aquela peça. Atenção: nas peças 02 a
09 o número do arquivo não bate com o número do catálogo, porque os
arquivos foram salvos rotacionados. Escolher sempre pelo manifest e
pelo conteúdo, nunca pelo nome do arquivo. Para conferir desencontro
entre catálogo, manifest e XMLs, rodar `python3 scripts/validar_pecas.py`
(somente leitura, não corrige nada sozinho).

1. Ler a ficha da peça neste arquivo e a entrada dela no manifest: função, energia, duração base, limites de
   velocidade, texto editável e transição de saída.
2. Copiar o `.xml` da peça como base. Não reescrever do zero.
3. Trocar só o que a ficha e o manifest marcam como editável, conferindo antes
   o encaixe de texto por quantidade de letras em
   `references/encaixe-de-texto.md`: razão até 1,15 encaixa
   direto, até 1,40 só com compensação de escala, acima disso
   dividir a cena, trocar de peça ou encurtar o texto da tela.
4. Ao juntar peças: deslocar `startTime`/`endTime` de cada peça,
   remapear `id` e `parent` para não repetir, e respeitar o overlap
   e a direção de saída da peça anterior.
5. Preservar estrutura estranha do export real (grupo, máscara, nulo,
   `kf t` fora de ordem ou maior que 1) até um teste de importação
   provar que pode limpar. Não "consertar" no chute.

## Catálogo

| Peça | Arquivo | Função | Energia | Duração base | Saída |
| --- | --- | --- | ---: | ---: | --- |
| 01 Marketing Start | `references/pecas/peca-01.xml` | Gancho, chamar o público pelo nome | 5 | 834ms | Sobe acelerando, blur volta, glow gira e apaga |
| 02 Estratégias que funcionam | `references/pecas/peca-04.xml` | Promessa em dois níveis | 4 | 2332ms | Fade do grupo |
| 03 CTA formulário e reunião | `references/pecas/peca-05.xml` | CTA em dois passos | 3 | 2133ms | Corte, próxima entra por cima |
| 04 Logo com benefício | `references/pecas/peca-06.xml` | Logo de passagem com benefício | 5 | 899ms | Encolhe até ponto no centro |
| 05 Categorias de público | `references/pecas/peca-07.xml` | Lista de públicos com ícone | 4 | 3132ms | Sobe, afasta em z e sobe acelerando |
| 06 Apresentamos em vetor | `references/pecas/peca-08.xml` | Palavra de apresentação, não editável | 5 | 665ms | Encolhe até ponto |
| 07 Benefício com logo | `references/pecas/peca-09.xml` | Frase de benefício com marca e sublinhado | 3 | 2799ms | Encolhe acelerando |
| 08 Espera com pills | `references/pecas/peca-02.xml` | Problema de espera com exemplos | 4 | 2000ms | Sobe acelerando com blur |
| 09 Dor em fundo branco | `references/pecas/peca-03.xml` | Dor ou frustração, fundo claro | 4 | 1499ms | Cresce um pouco e encolhe até ponto |
| 10 Desempenho com gráfico | `references/pecas/peca-10.xml` | Métrica, resultado, número subindo | 5 | 1399ms | Blur, bulge e zoom streaks, ícone segue na trilha |
| 11 Oportunidades partida | `references/pecas/peca-11.xml` | Palavra de promessa, transição | 4 | 899ms | Desliza pra esquerda com fade e blur |
| 12 Por causa de.. | `references/pecas/peca-12.xml` | Transição de causa, vetor | 4 | 532ms | Sobe com blur direcional vertical |
| 13 Hospedagem lenta | `references/pecas/peca-13.xml` | Dor com pill, vermelho | 4 | 1232ms | Bulge inverte e encolhe sugando |
| 14 Servidores equipados | `references/pecas/peca-14.xml` | Promessa com logo e fantasma | 3 | 1099ms | Blur direcional vertical e fade |
| 15 Rede de até 10 GB | `references/pecas/peca-15.xml` | Métrica com anéis | 4 | 1532ms | Encolhe até zero, wipe fecha |
| 16 Velocidade e Resposta | `references/pecas/peca-16.xml` | Promessa em dois atos | 4 | 3100ms | Desce pra fora com motion blur |
| 17 Demanda aumenta | `references/pecas/peca-17.xml` | Gancho de objeção, vetor | 4 | 1132ms | Encolhe até zero no centro |
| 18 Estrutura e Upgrade | `references/pecas/peca-18.xml` | Promessa de crescimento com seta | 3 | 1399ms | Fade do bloco, texto sobe |
| 19 CTA botão | `references/pecas/peca-19.xml` | CTA com pill e seta, final do usuário | 4 | 3532ms | Fade longo do grupo balançando |
| 20 CTA palavra-chave | `references/pecas/peca-20.xml` | CTA de comentário com balão | 3 | 2000ms | Sobe acelerando com fade |
| 21 CTA urgência | `references/pecas/peca-21.xml` | Número contando pra baixo | 4 | 1800ms | Encolhe, sobe, blur e fade |
| 22 CTA lateral | `references/pecas/peca-22.xml` | Frases se encontrando dos lados | 3 | 4765ms | Cada frase volta pro seu lado, cauda preta cortar |
| 23 Fechamento assinatura | `references/pecas/peca-23.xml` | Logo em círculo com slogan | 3 | 4632ms | Hold até 2,43s, depois fade longo |
| 24 Na frente das pessoas certas | `references/pecas/peca-24.xml` | Frase de posicionamento em dois níveis (inferida do texto) | não medida | 2099ms | não medida |
| 25 Venda realizada com notificação | `references/pecas/peca-25.xml` | Prova de resultado com notificação de venda e transferência (inferida do texto) | não medida | 2199ms | não medida |
| 26 Estratégia exclusiva com serviços | `references/pecas/peca-26.xml` | Promessa com lista de serviços (inferida do texto) | não medida | 2532ms | não medida |
| 27 Onde tudo é simples | `references/pecas/peca-27.xml` | Benefício de simplicidade em frases curtas (inferida do texto) | não medida | 2865ms | não medida |
| 28 Agendamento já está organizado | `references/pecas/peca-28.xml` | Benefício de agendamento com card de data e consulta (inferida do texto) | não medida | 2999ms | não medida |
| 29 Agenda on-line, você escolhe o horário | `references/pecas/peca-29.xml` | Benefício de agenda on-line (inferida do texto) | não medida | 3399ms | não medida |
| 30 Atendimento on-line sem sair de casa | `references/pecas/peca-30.xml` | Benefício de atendimento on-line (inferida do texto) | não medida | 2399ms | não medida |
| 31 Direto pela plataforma | `references/pecas/peca-31.xml` | Benefício de uso direto pela plataforma (inferida do texto) | não medida | 2032ms | não medida |

A peça 01 chegou duas vezes, a segunda cópia é idêntica e não
virou peça nova. A peça 10 chegou depois, por limite de envio,
e as peças 11 a 18 vieram no lote seguinte, nenhuma repetida.
As peças 19 a 23 nasceram de rascunhos da IA reeditados pelo
usuário. No lote das peças 20 a 23 ele reenviou o CTA botão
idêntico ao da peça 19, que não virou peça nova, e os outros
três fechamentos rascunhados não foram feitos.
As fichas 02 a 23 guardam o caminho do arquivo
real de cada peça em `references/pecas/` e a análise completa. Ao montar
XML a partir de uma peça, partir do arquivo real dela, indicado no
manifest e na ficha, não do número do arquivo.

---

# 01 Marketing Start

Export real do usuário, título `Marketing 2 - Start`.
Arquivo: `references/pecas/peca-01.xml`, cópia fiel do export recebido.

## Ficha da peça

- **Função**: gancho. Chamar o público pelo nome logo na abertura.
  Exemplo do export: `Dono de e-commerce`.
- **Energia**: 5 de 5. É abertura rápida, não cena de leitura longa.
- **Duração base**: 834ms.
- **Canvas**: 1440x2560, 30fps, fundo preto.
- **Texto que cabe**: frase curta de público, 2 a 4 palavras.
  `wrapWidth="640"` na cena interna de 722x1282.
- **Pode acelerar**: pouco. Abaixo de uns 650ms o foco do blur e a
  leitura brigam.
- **Pode desacelerar**: sim, esticando o miolo legível, não a
  entrada nem a saída. Ver tempos abaixo.
- **Saída**: grupo sobe acelerando, blur volta, glow gira e apaga.
  A próxima cena entra de baixo viajando para cima, ou nasce no
  centro enquanto esta desfoca.

## O que acontece no tempo

- **0 a 334ms**: grupo entra desfocado e foca.
  `absent.gaussianblur` strength `0.715 -> 0` até `t=0.400`.
- **0 a 417ms**: texto se revela pelo efeito
  `absent.texttransform`, propriedade `start` de `0` a `1` até
  `t=0.5005`, com `unit=1`, `alpha=-1`, `style=1`.
  Não trocar esses valores sem export novo mostrando outro ajuste.
- **0 a 834ms**: nulo pai traz o grupo em profundidade,
  location z de `-1193` até `0`, escala `0.85`, `speed=1.118705`,
  curva `cubicBezier 0.0707 0.721 0.126 1.0`.
  É aproximação contínua, a cena nunca fica totalmente parada.
- **334 a 600ms**: miolo legível. Blur em `0` até `t=0.719`.
  É aqui que estica quando o roteiro ou o áudio pedem mais lento.
- **367 a 834ms**: segundo nulo sobe o grupo de y `640` para `503`
  na cena interna, curva de aceleração
  `cubicBezier 0.898 0.0 0.818 0.324`. Começa devagar e sai de uma
  vez. É a transição, não um movimento qualquer.
- **600 a 834ms**: blur volta, strength `0 -> 0.315`, e a opacidade
  do grupo cai no fim.
- **Glow**: dois círculos `.circle` azul claro `#ff7eb2e7`, um em
  cada canto oposto, com `absent.blur` strength `300`,
  `iterations=3`. O grupo deles encolhe de escala `1.727` para
  `1.176`, gira de `0` para `-92` graus e apaga até `t=0.962`.
  É o fantasma desfocado colado no grupo, girando em volta.

## Estrutura que a IA precisa respeitar

- Tudo mora dentro de `embedScene` "Agrupar e máscara 1", escala
  `2.010937`, centro em `719,1279` no canvas 1440x2560.
- Cena interna de 722x1282. Coordenada interna vezes 2 é a posição
  no canvas final.
- Texto é filho do nulo, que é filho do segundo nulo. Não achatar.
- Retângulo `.rect` com `clippingMask="true"` mascara o texto.
  Não apagar.
- "Grupo 1" é `embedScene` vazio com `blending="mask"`. Preservar
  até teste provar que pode sair.
- Fonte `imported?name=CalSans-Regular.ttf`: fonte importada pode
  não viajar junto do XML. Ao editar, manter e avisar, ou trocar
  por fonte conhecida se o usuário não tiver o arquivo.
- `bookmark` vai até 34934ms mesmo com `totalTime=834`: resto do
  projeto inteiro de onde a peça foi cortada. Não usar bookmark
  como duração da peça.
- Export real tem `kf t` fora de ordem e maior que 1, por exemplo
  opacidade com `t=42.046768`. Isso derruba a regra antiga de que
  todo `kf t` fica entre 0 e 1 em ordem crescente. Em peça do
  usuário, preservar. Em XML gerado do zero, continuar escrevendo
  limpo.

## Editável

- `<content>` do texto: trocar a frase do público.
- Cor dos dois círculos do glow, mantendo os dois iguais.
- Duração do miolo legível, deslocando juntos o fim do blur de
  entrada, o começo da subida do nulo e o começo do blur de saída.

## Não editar sem export novo

- IDs, `parent`, máscara, ordem dos grupos.
- Valores do `absent.texttransform` e do `absent.blur`.
- Curvas dos nulos. São a assinatura do movimento.

---

# 02 Estratégias que funcionam

Export original: `references/pecas/peca-04.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 2332ms.

## Ficha

- **Função**: promessa ou benefício em dois níveis.
  Exemplo: `Com estratégias que` + `realmente funcionam`.
- **Energia**: 4. Rápida na entrada, com leitura no segundo nível.
- **Texto que cabe**: apoio de 3 a 5 palavras, palavra forte de
  2 a 3 palavras.
- **Acelerar**: até perto de 1800ms encurtando o hold final.
- **Desacelerar**: esticar depois que o segundo texto pousa,
  perto de 1900ms. Não esticar a revelação dos textos.

## Movimento

- Grupo entra desfocado, blur `1.005 -> 0` até 966ms.
- Texto de apoio PlusJakartaSans-Medium, escala `0.661`, revelado
  por `absent.texttransform` até 1128ms. Sobe de y `4.8` para
  `-36` entre 733 e 1433ms para abrir espaço.
- Palavra forte CalSans roxa `#FF9E03FF`, escala `0.914`, entra aos
  900ms. O `texttransform` traz as unidades de y `309` para `0`
  durante quase toda a vida da camada.
- Nulo aproxima em profundidade, z `-1245 -> 0`, escala
  `1.14 -> 1`, curva forte de ease-out. Nunca para seco.
- Retângulo com gradiente radial roxo para preto faz vinheta.
- Saída só fade do grupo nos últimos 300ms. Próxima cena nasce no
  centro ou entra enquanto esta apaga.

## Editável e cuidado

- Editável: os dois textos e a cor da palavra forte com a vinheta.
- Fontes importadas PlusJakartaSans-Medium e CalSans-Regular.
- Não mexer nos valores do `texttransform`, principalmente
  `position` y `309 -> 0` da palavra forte.

---

# 03 CTA formulário e reunião

Export original: `references/pecas/peca-05.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 2133ms.

## Ficha

- **Função**: CTA em dois passos.
  Exemplo: `Preencha seu formulário` + `e marque sua reunião`.
- **Energia**: 3. Instrução precisa ler.
- **Texto que cabe**: passo 1 com 3 a 4 palavras, passo 2 com
  3 a 5 palavras.
- **Acelerar**: pouco, até perto de 1800ms.
- **Desacelerar**: segurar depois do segundo passo pousar.
  CTA importante segura mais que cena comum.

## Movimento

- Nulo entra de y `920` para `640` na cena interna até 1034ms,
  curva `cubicBezier 0.076 0.766 0.021 1.0`, e encolhe de escala
  `1` para `0.88` durante a peça inteira.
- Passo 1 PlusJakartaSans-Medium escala `0.592`, revelado por
  `texttransform` com unidades vindo de y `347`. Depois sobe
  `32px` com easing `local elastic` para abrir espaço.
- Passo 2 CalSans entra aos 1067ms de baixo, sobe `61px` com
  `local elastic`, opacidade `0.15 -> 1` e blur `0.215 -> 0`.
- Sem fade de saída no export: a peça é cortada em 2133ms com a
  cena interna indo até 2333ms. Ao montar, a próxima cena entra
  por cima ou esta ganha saída da peça seguinte.

## Editável e cuidado

- Editável: os dois textos do CTA.
- Easing elástico aqui é do usuário, com valores próprios.
  Não trocar por bounce genérico.
- Fontes importadas. Cor do passo 2 vem `#FF446555` no export,
  conferir contraste antes de reusar.

---

# 04 Logo com benefício, encolhe até ponto

Export original: `references/pecas/peca-06.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 899ms.

## Ficha

- **Função**: logo ou marca com benefício curto, de passagem.
  Exemplo: bloco `LOGO` + `Com funil validado` +
  `Captando os leads certos`.
- **Energia**: 5. Entra, mostra e vira ponto.
- **Texto que cabe**: nome curto no bloco, benefício de 3 palavras,
  apoio de 4 palavras.
- **Acelerar**: quase nada, já é passagem.
- **Desacelerar**: só se for fechamento. Aí segurar antes do
  encolhimento começar, perto de 433ms. Como passagem, não esticar.

## Movimento

- Blur do grupo `0.28 -> 0` até 700ms.
- Nulo aproxima em profundidade, z `-1158 -> 0`, curva forte.
- Escala do nulo fica `1` até 433ms e depois encolhe até
  `0.00001` no fim, curva `cubicBezier 0.942 0.0 0.859 0.179`:
  fica quase cheio e some acelerando. Saída até ponto no centro.
- Logo é texto `LOGO` Unbounded-SemiBold branco dentro de
  `roundrect` roxo `#FFB959EF` com cópia em `blending="mask"`.
- Benefício CalSans e apoio PlusJakartaSans, sem efeito de texto:
  quem anima é o nulo.

## Editável e cuidado

- Editável: nome no bloco, benefício e apoio.
- Não apagar a cópia com `blending="mask"` do bloco da logo.
- Próxima cena nasce gigante e transparente no mesmo centro,
  aproveitando o ponto final desta.

---

# 05 Categorias de público em pilha

Export original: `references/pecas/peca-07.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 3132ms.

## Ficha

- **Função**: lista de públicos ou categorias, um por batida.
  Exemplo: `Pessoas físicas`, `Pessoas profissionais`,
  `Pessoas liderais`, `Pessoas autônomos`, `Empresas`.
- **Energia**: 4. Ritmo de lista, cerca de 633ms por item.
- **Texto que cabe**: categoria de 1 a 3 palavras por item.
- **Acelerar**: encurtar o intervalo entre itens se a fala listar
  rápido. Cada item pousa na palavra da categoria.
- **Desacelerar**: segurar o último item, não os do meio.

## Movimento

- Cada item é um grupo igual: círculo laranja `#FFEC6A2C` com ícone
  PNG por cima, nome em Kanit-ExtraBold laranja e o mesmo nome em
  Kanit-Regular cinza menor deslocado, como eco.
- Texto revelado por `texttransform` com `anchorTo=1`,
  `scaleBy=-1`, `easeIn=1`, `easeOut=-1`. Preservar esses valores.
- Itens entram de baixo em pilha, cada um deslocado em y, enquanto
  o nulo da câmera sobe e encolhe para escala `0.84`.
- Blur do grupo pulsa: foca até 527ms, desfoca até 2375ms e foca
  de novo no fim. É respiro de foco entre a lista e a saída.
- Saída com nulos encadeados: sobe, encolhe para `0.83`, afasta em
  z `+1957` e o último nulo sobe acelerando. Retângulo de máscara
  ganha opacidade no caminho.

## Editável e cuidado

- Editável: nome de cada categoria, nos dois textos do item, e a
  cor do círculo com o nome forte.
- Ícones são PNG com URI local do celular do usuário. Sem os
  arquivos, a peça abre com ícone faltando. Pedir os PNG ou trocar
  por símbolo de forma.
- Fontes importadas Kanit-ExtraBold e Kanit-Regular.

---

# 06 Apresentamos em vetor

Export original: `references/pecas/peca-08.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 665ms.

## Ficha

- **Função**: palavra de apresentação de passagem.
  Exemplo: `Apresentamos`.
- **Energia**: 5. É transição com palavra, não leitura.
- **Texto que cabe**: uma palavra só, e nem é texto editável.
- **Acelerar e desacelerar**: não mexer. Peça de 665ms com stagger
  de 34ms entre letras. Se o roteiro pede lento, usar outra peça.

## Movimento

- Cada letra é forma vetorial com `path` e `contour`, roxa
  `#FF5045DE`, opacidade `0.386`.
- Letras crescem em escala y de `0` para `2.066` com easing
  `elastic 0.343 1.0 0.233 0.728`, stagger de 34ms entre elas.
  Cresce da base, pivô embaixo.
- Barras com gradiente roxo e efeito `absent.wipe` passam por
  cima, `angle=90`, softness `16` e `7.8` em dois wipes por barra.
- Nulo aproxima em profundidade, z `-2500 -> 0`, e encolhe de
  escala `1` para `0.00001` a partir de 333ms. Sai até ponto
  enquanto as letras ainda assentam.

## Editável e cuidado

- Não editável como texto: trocar a palavra exige vetor novo.
  Reusar só quando a palavra for a mesma ou como referência de
  movimento para outra peça.
- Aprendido aqui: `path` com `contour exclude`, easing `elastic`
  sem `local`, efeito `absent.wipe` com start, end, angle,
  softness, feather e style.
- Próxima cena nasce no centro aproveitando o ponto final.

---

# 07 Benefício com logo e sublinhado desenhando

Export original: `references/pecas/peca-09.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 2799ms.

## Ficha

- **Função**: benefício em frase completa com marca junto.
  Exemplo: `Reduzindo totalmente a latência para seus usuários`.
- **Energia**: 3. Frase longa pede leitura.
- **Texto que cabe**: frase de 5 a 8 palavras em duas ou três
  linhas, `wrapWidth=712`.
- **Acelerar**: até perto de 2300ms se a fala for rápida.
- **Desacelerar**: segurar depois do sublinhado desenhar, perto de
  2400ms, antes do encolhimento final.

## Movimento

- Nulo entra de y `482` para `0` durante a peça, escala
  `0.95 -> 1.06`. Deriva contínua, sem parada morta.
- Texto em `googlefonts?name=Cal Sans`, escala `1.480`,
  `textspacing` linespacing `0.803`, revelado por
  `texttransform` com `overlap=10` até 1782ms.
- Logo é PNG com efeito `absent.solid` tingindo de roxo
  `#FF5045DE`, pop elástico de escala `0` para `0.720` até
  1143ms e rotação lenta de `5.49` para `-9.23` graus.
  Máscara de recorte com gradiente por cima da logo.
- Círculo com `path-stroke` desenha em volta, tamanho do traço
  `0 -> 22 -> 0`, blur fixo `0.72`.
- Sublinhado é forma com `absent.drawingprogress`: desenha de
  967 a 2401ms e apaga pelo `start` até o fim.
- Saída encolhendo: segundo nulo leva escala `1 -> 0.06` a partir
  de 2034ms, acelerando.

## Editável e cuidado

- Editável: frase do benefício e cor roxa nos três lugares,
  logo, círculo e sublinhado.
- Logo é PNG com URI local do celular. Sem o arquivo, trocar por
  bloco de logo de forma e texto.
- Aprendido aqui: `absent.solid`, `absent.textspacing`,
  `absent.drawingprogress`, `path-stroke` e fonte Cal Sans via
  googlefonts.

---

# 08 Espera com pills de exemplo orbitando

Export original: `references/pecas/peca-02.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 2000ms.

## Ficha

- **Função**: problema de espera com exemplos em pills.
  Exemplo: `Enquanto você espera por` + `Datas especiais` +
  pills `Ano novo`, `Natal`, `Halloween`.
- **Energia**: 4.
- **Texto que cabe**: apoio de 4 palavras, palavra forte de
  2 palavras, pills de 1 a 2 palavras.
- **Acelerar**: encurtar o stagger das pills se a fala listar
  rápido.
- **Desacelerar**: segurar depois da última pill pousar, perto de
  1270ms, antes da subida de saída.

## Movimento

- Grupo entra desfocado, foca até 434ms, segura e desfoca de novo
  a partir de 1767ms com fade no fim.
- Apoio PlusJakartaSans entra girando de `-45` graus e escala
  quase zero até `0.521`, assentando até 1134ms, revelado por
  `texttransform`.
- Palavra forte CalSans amarela `#FFFFE498` entra aos 934ms de
  cima com `local elastic`, blur `0.625 -> 0`.
- Pills são grupos `roundrect` com texto dentro, filhos de um
  círculo que gira de `-95.5` graus até `0`. Cada pill dá pop de
  escala com stagger, usando `absent.parenthelper` com
  `scaleMode=1` e `rotateMode=1` para não deformar com o pai.
- Vinheta radial verde lima para preto atrás.
- Nulo entra de y `303` para `0`. Saída sobe a partir de 1168ms
  acelerando, enquanto as pills ainda assentam.

## Editável e cuidado

- Editável: apoio, palavra forte, texto e cor de cada pill.
- Ao trocar pill, ajustar `size` do roundrect e `wrapWidth` do
  texto juntos, como nos três exemplos do export.
- Aprendido aqui: `absent.parenthelper` e pill orbitando em
  círculo pai.

---

# 09 Dor em fundo branco com rabisco

Export original: `references/pecas/peca-03.xml`
Canvas 1080x1920, 30fps, fundo branco, duração 1499ms.

## Ficha

- **Função**: dor ou frustração, virada de fundo claro.
  Exemplo: `Isso já devia` + `ter acabado`.
- **Energia**: 4.
- **Texto que cabe**: apoio de 3 palavras, palavra forte de
  2 palavras.
- **Acelerar**: até perto de 1250ms.
- **Desacelerar**: segurar depois da palavra forte pousar e antes
  do encolhimento, entre 1000 e 1266ms.

## Movimento

- Nulo entra da esquerda, x `-496` para `0`, girando de `-65.9`
  graus até `0`, durante a peça inteira com ease-out forte.
  Chega já saindo, sem parada no centro.
- Apoio Neo Sans cinza `#FF7F7F7F`, revelado por `texttransform`
  até 800ms.
- Palavra forte Neo Sans Bold amarela `#FFEAB902` entra aos
  700ms com pop elástico de escala `0` para `1.347`, pivô acima
  do texto.
- Rabisco amarelo por baixo desenha com
  `absent.drawingprogress`, traço `9`, e começa a apagar pelo
  `start` no fim.
- Segundo nulo sobe o grupo `21px` devagar. Terceiro nulo escala
  `1 -> 1.27` até 1266ms e depois encolhe até `0.00001`
  acelerando. Cresce um pouco e some de uma vez.

## Editável e cuidado

- Editável: apoio, palavra forte e cor amarela nos dois lugares,
  texto e rabisco.
- Fontes importadas Neo Sans Std Regular e Bold.
- Fundo branco é virada de narrativa. Não usar no meio de bloco
  escuro sem função de dor ou contraste.

---

# Peça 10:10 Desempenho com gráfico e contador

Export original: `references/pecas/peca-10.xml`
Canvas 1080x1920, 30fps, fundo preto, duração total 1399ms.
Chegou depois das 9 primeiras, por limite de envio.

## O que é

Peça de **métrica/resultado**: a palavra Desempenho em vetor com
gradiente roxo entra elástica em Y, um gráfico de linha se desenha
subindo com ponto brilhante seguindo o caminho, contador sobe até
400% e um ícone PNG percorre uma trilha torta com bend e squeeze.
Energia 5, é impacto rápido, não é cena de leitura.

## Estrutura (dois blocos sobrepostos)

- Bloco principal 0 a 532ms: grupo com máscara, escala externa
  0,678, localização perto do centro.
  - Palavra **Desempenho em vetor** (contornos, gradiente
    #FF8A81FF para #FF5045DE), scaleY de 0 com elástico
    `elastic 0.3164251 1.0 0.29170457 0.5193182`, rotação do grupo
    de -33,46 para 5,49 graus.
  - Contador **400%** Montserrat 500 com `countupdown`:
    add de -300 para 0, ou seja conta de 100 até 400, com máscara
    de gradiente por cima e opacidade baixa.
  - Linha do gráfico com `drawingprogress` 0 para 1, traço
    #FF4D42DD tamanho 27, ponto em gradiente roxo com blur
    seguindo via `movealongpath` progress 0,137 para 0,486.
  - Textinhos de apoio: `Hosting conection: OK` com
    texttransform overlap 10 e `Desempenho atualizado a 1min atrás`
    com textprogress. São detalhe de dashboard, opacidade ~0,6.
  - Câmera 3D: nulo vem de z -2500 para 0, rotação -5,77,
    motion blur na câmera. Saída do bloco: blur gaussiano até
    1,705, bulge -0,45, zoom streaks 0,74 e fade no fim.
- Bloco do ícone 0 a 1399ms: PNG 192x192 seguindo caminho torto
  com movealongpath, bend de -108,7 para 88,2, squeeze elástico,
  rastertransform girando e motion blur variando. Encolhe até
  sumir no fim. Continua depois que a palavra já saiu.

## Editável na cópia

- Contador: trocar o `<content>` (ex: 250%) e o add do
  countupdown na mesma proporção (começa em content + add).
- Textinhos de apoio: conteúdo livre, manter curto.
- Cores: gradiente da palavra, traço do gráfico, ponto e
  contador mapeiam pra paleta da marca.
- Tempo externo dos dois blocos, mantendo o desencontro:
  palavra sai cedo, ícone fica até o fim.

## Não editável / limites

- **Desempenho é vetor**: só serve quando o roteiro fala
  desempenho/performance, ou como batida visual de métrica.
  Não tentar trocar a palavra.
- Ícone é PNG do aparelho (`1000268545.png`): depende da mídia
  existir no celular, igual peça 05 e 07.
- Muito rápida: não esticar pra virar cena lenta. Se o trecho
  pede leitura, essa peça entra como impacto e outra segura.
- Keyframes fora de ordem e t maior que 1 fazem parte do export:
  preservar na cópia, não limpar.

---

# Peça 11:11 Oportunidades partida

Export original: `references/pecas/peca-11.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 899ms.

## O que é

Palavra de **promessa/transição**, energia 4. "Oportunidades"
quebrada em duas camadas de texto, "Oportu" descendo pra alinhar
com "nidades", sobre glow roxo expandindo.

## Movimento

Entra desfocado, círculo de glow #FF5045DE expande de escala ~0
pra 6,27, grupo sobe esmaecendo pra dentro. PNG pequeno pipoca
com escala elástica, dois PNGs rotacionados surgem deslizando
tingidos de roxo via `absent.solid`, anel roxo expande afinando
o traço e linha reta se desenha com `drawingprogress`.
Saída deslizando pra esquerda com fade e blur de volta.

## Editável / limites

- Texto editável, mas partido em 2 camadas Cal Sans tamanhos
  diferentes: trocar a palavra exige reajustar o alinhamento
  das duas metades.
- Cores do glow, anel, linha e solid trocáveis.
- 2 PNGs com `missing=true` no export: dependem da mídia no
  aparelho, viram silhueta roxa pelo solid.

---

# Peça 12:12 Por causa de.. em vetor

Export original: `references/pecas/peca-12.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 532ms.

## O que é

**Transição de causa**, energia 4. Frase vetorizada "Por causa
de.." em três shapes, uma por palavra. Serve pra ligar dor com
explicação: "por causa de.." e a próxima cena responde.

## Movimento

Palavras entram defasadas em 0, 33 e 66ms deslizando da direita
pro centro, surgindo em opacidade e mudando de roxo #FF5045DE
pra branco. Sem permanência: logo sobe, perde opacidade e sai
com blur direcional vertical forte (`absent.directionalblur`,
`absent.echo`).

## Editável / limites

- Frase é vetor, não troca. Só cor, posição, escala e tempo.
- Usar a frase original como ponte entre cenas, igual peça 06.
- Rapidíssima: não esticar, é passagem.

---

# Peça 13:13 Hospedagem lenta

Export original: `references/pecas/peca-13.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 1232ms.

## O que é

Peça de **dor**, energia 4. "hospedagem" em vermelho com pill
"lenta" elástica do lado, contorno arredondado se desenhando.
Vermelho/preto marca problema, diferente do roxo de promessa.

## Movimento

Tudo sobe pelo nulo, formas de mídia mascaradas escalam de 0
pra 1, contorno se desenha via `absent.radialwipe`, pill "lenta"
entra com escala e rotação elásticas (26 para -3,5 graus) e
"hospedagem" anima por texttransform. Bulge cresce deformando
o conjunto e na saída inverte pra -1 enquanto o nulo encolhe
até ~0, sugando a peça pra dentro.

## Editável / limites

- Textos "hospedagem" e "lenta" editáveis em Cal Sans; "lenta"
  existe duplicada em dois grupos, trocar nos dois.
- Cores vermelho #FFC50F0F, pill, contorno e solid trocáveis.
- PNG reutilizado 5x com `missing=true`: depende da mídia no
  aparelho. Pill e contorno têm tamanho fixo, texto novo tem
  que caber.

---

# Peça 14:14 Servidores equipados com logo

Export original: `references/pecas/peca-14.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 1099ms.

## O que é

**Promessa com logo**, energia 3. Logo PNG roxo em pop elástico
sobre círculo azul-marinho com anéis expandindo, texto fantasma
grande "Servidores equipados" atrás e legenda pequena igual
revelada por texttransform. Prima da peça 04, mas com fantasma.

## Movimento

Logo gira de -24 para 0 graus em pop, conjunto vem de z -2500,
anéis expandem, fantasma cresce em baixa opacidade. Bloco desce,
legenda aparece. Saída cedo, por volta de 500ms: blur direcional
vertical sobe forte e opacidade cai até sumir.

## Editável / limites

- Os 3 textos editáveis; fantasma e legenda devem dizer a
  mesma coisa, trocar os dois juntos.
- Roxo #FF5045DE dos textos, contornos e solid do logo trocável.
- Logo é PNG (`1000269076.png`) recolorido via solid: depende
  da mídia no aparelho.

---

# Peça 15:15 Rede de até 10 GB

Export original: `references/pecas/peca-15.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 1532ms.

## O que é

Peça de **métrica**, energia 4. "Rede de até" pequeno e "10 GB"
grande em roxo, com dois anéis de traço girando em radial wipe,
o maior borrado virando halo atrás do texto. Prima da peça 10
pela função, mas sem gráfico nem contador.

## Movimento

Grupo entra subindo de baixo com ease-out forte, "10 GB" sobe
junto. Anéis giram com `absent.radialwipe`. Na saída, a partir
de ~66%, grupo sobe um pouco e encolhe até ~0 enquanto o wipe
fecha.

## Editável / limites

- Textos editáveis em Cal Sans: trocar número e unidade é o
  uso natural (ex: "Rede de até 5 GB", "Plano de até 100 GB").
- Cor #FF5045DE do número e dos anéis trocável.
- Sem mídia e sem vetor desenhado: peça limpa pra copiar.

---

# Peça 16:16 Velocidade e Resposta

Export original: `references/pecas/peca-16.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 3100ms.

## O que é

**Promessa em dois atos**, energia 4, a maior do lote. Primeiro
"Velocidade" com apoio "Seus projetos ganham muito mais", depois
card roxo sobe com "Resposta" em vetor e balão de chat com três
pontinhos. Duas cenas dentro de uma peça só.

## Movimento

Zoom vindo de trás (z -2500 para 0): "Velo" desliza fechando o
letterspacing, letras vetoriais de "cidade" entram da direita
escalonadas, apoio entra por texttransform, mídia roxa gira
atrás. Aos 2000ms card roxo sobe cobrindo a cena, "Resposta"
sobe letra a letra com elástico, balão cinza dá pop com
pontinhos ciclando, linhas brancas se desenham. Saída com o
conjunto descendo pra fora da tela com motion blur de câmera.

## Editável / limites

- Textos "Velo", apoio e fantasmas editáveis; "cidade" e
  "Resposta" são vetor letra a letra, não trocam. Só serve
  quando o roteiro fala velocidade/resposta, ou trocando só
  o apoio e aceitando a palavra fixa.
- 3 PNGs `missing=true`, dois tingidos de roxo via solid:
  dependem da mídia no aparelho.
- Por ser dois atos, dá pra usar inteira como bloco de
  promessa ou cortar no card pros 1100ms finais.

---

# Peça 17:17 E quando a demanda aumenta..

Export original: `references/pecas/peca-17.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 1132ms.

## O que é

**Gancho de objeção**, energia 4. Frase vetorizada palavra a
palavra: "E quando a demanda aumenta.." Serve pra virar a
chave no meio do roteiro, levantando o problema seguinte.

## Movimento

Palavras entram em cascata (0, 33, 66, 100, 100ms) descendo
com elástico e opacidade. Nulo reduz escala de 1,14 pra 1,00
dando zoom-out contínuo. Saída encolhendo tudo até ~0 no
centro, igual assinatura das peças 04 e 06.

## Editável / limites

- Frase é vetor em 5 shapes, não troca. Só cor de fundo/grupo,
  tempo, posição e escala.
- Usar a frase original como ponte de objeção.
- Sem mídia e sem efeito absent: estrutura simples de copiar.

---

# Peça 18:18 Estrutura acompanha, Upgrade

Export original: `references/pecas/peca-18.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 1399ms.

## O que é

**Promessa de crescimento**, energia 3. "Estrutura acompanha"
com "Upgrade" deslizando, seta vetorial se desenhando pra cima
e barra arredondada crescendo, glow roxo atrás.

## Movimento

Texttransform nos dois textos, push de profundidade z -2500
para 0 com escala 1,1 para 1, "Upgrade" desliza da esquerda.
Seta se desenha com `drawingprogress`, barra cresce de 0 pra
444px, círculo com blur expande como glow. Saída em fade do
bloco inteiro, texto sobe e some.

## Editável / limites

- Os 3 textos editáveis em Cal Sans e cores trocáveis.
- Seta é contorno vetorial fixo, mas é desenho, não palavra:
  funciona com qualquer texto de crescimento.
- Sem mídia: peça limpa pra copiar. Mesma duração da peça 10,
  mas é outra peça, sem contador nem gráfico.

---

# Peça 19:19 CTA botão, versão final do usuário

Export original: `references/pecas/peca-19.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 3532ms.
Nasceu do rascunho `rascunho-cta1-botao.xml` reeditado pelo
usuário no AbsentMotion. Vale esta versão, não o rascunho.

## O que é

**CTA de botão**, energia 4. "Bora começar?" em cima, seta roxa
se desenhando e pill roxa grande "Chama no direct" caindo com
elástico e rotação. Primeira peça da biblioteca feita no fluxo
rascunho da IA, acabamento do usuário.

## O que o usuário mudou do rascunho

- Duração de 1800 pra 3532ms, com bookmarks de marcação.
- Entrada virou zoom-out gigante: grupo de escala 32,24 pra 1.
- Grupo da frase quica em Y com elástico
  `elastic 0.43197232 1.0 0.0 0.60552573`.
- Pill cai de y 912 pra 1072 com elástico e rotação de
  -19,83 pra 0 graus, tamanho final 777x154, raio 51,8.
- Seta entra aos 366ms com overshoot de escala 2,08 assentando
  em 1,01, desenho rápido.
- Dois nulos girando o conjunto: um até 9,94 graus, outro até
  -8,95 com elástico. A cena inteira balança de leve.
- Fonte trocada pra Cal Sans do Google Fonts.
- Saída é fade longo do grupo inteiro na segunda metade.

## Editável / limites

- Textos "Bora começar?" e "Chama no direct" editáveis.
  Pill é larga, cabe texto de botão maior que o rascunho.
- Roxo #FF5045DE da pill e da seta trocável.
- Cena interna tem 4265ms com retime off e o embed corta em
  3532ms: preservar essa estrutura na cópia, não "corrigir".
- Por ser longa pra CTA, em montagem rápida dá pra cortar o
  fade final e sair no overlap da próxima peça.

---

# Peça 20:20 CTA palavra-chave, versão final do usuário

Export original: `references/pecas/peca-20.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 2000ms.
Nasceu do rascunho `rascunho-cta2-palavra-chave.xml` reeditado
pelo usuário no AbsentMotion. Vale esta versão, não o rascunho.

## O que é

**CTA de comentário**, energia 3. Apoio cinza "Comenta aqui
embaixo" e balão cinza claro grande com "EU QUERO" escuro
dentro, entrando por texttransform overlap 10.

## O que o usuário mudou do rascunho

- Removeu os três pontinhos pulsando.
- Balão ficou maior: 733x220, raio 64.
- Balão e texto foram agrupados e o grupo cai de y 860 pra
  1022 com elástico `elastic 0.5 1.0 0.0 0.2497158`.
- Grupo do balão começa aos 466ms com `inTime="466"`, o que
  preserva a sincronia da cena interna.
- Fontes trocadas pra Google Fonts: Plus Jakarta Sans no apoio
  e Cal Sans na palavra-chave, escala 2,1.
- Saída sobe acelerando com fade no fim.

## Editável / limites

- Palavra-chave e apoio editáveis. Balão é largo, mas palavra
  muito maior que "EU QUERO" pede reduzir a escala do texto.
- Cor do balão e cor escura do texto trocáveis juntas pra manter
  contraste.
- Preservar `startTime="466"` e `inTime="466"` do grupo do
  balão na cópia, não zerar.

---

# Peça 21:21 CTA urgência, versão do usuário

Export original: `references/pecas/peca-21.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 1800ms.
Nasceu do rascunho `rascunho-cta3-urgencia.xml` exportado pelo
usuário no AbsentMotion. Vale esta versão, não o rascunho.

## O que é

**CTA de urgência**, energia 4. Número roxo grande contando pra
baixo de 10 até 3, com "vagas restantes" e "antes que acabe"
embaixo entrando por texttransform overlap 10.

## Estado da reedição

- Quase igual ao rascunho: usuário agrupou as camadas e as
  fontes viraram Google Fonts, Cal Sans no número e Plus
  Jakarta Sans nos apoios.
- Número entra com escala elástica até 2,2 e blur focando.
  `absent.countupdown` com `add` de 7 pra 0 em 0,7s.
- Saída encolhe, sobe um pouco, volta o blur e some.

## Editável / limites

- O `content` do número é o valor final e o `add` inicial é
  quanto ele soma no começo. Pra terminar em 5 começando em 10,
  content 5 e add inicial 5.
- Apoios editáveis, roxo #FF5045DE trocável.
- Os `kf t` desta peça estão em segundos, não normalizados.
  É export real do app: preservar na cópia, não converter no
  chute.

---

# Peça 22:22 CTA lateral, versão final do usuário

Export original: `references/pecas/peca-22.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 4765ms.
Nasceu do rascunho `rascunho-cta4-lateral.xml` reeditado pelo
usuário no AbsentMotion. Vale esta versão, não o rascunho.

## O que é

**CTA lateral**, energia 3. "Clica no link" branco entra da
esquerda com blur focando, "e garante a tua" roxo entra da
direita com texttransform overlap 10, linha roxa entre as duas.
Na saída cada frase volta pro seu lado.

## O que o usuário mudou do rascunho

- Duração esticada de 2000 pra 4765ms: entrada assentando por
  volta de 900ms, leitura segurada até uns 3,1s e saída lateral
  terminando por volta de 3,9s.
- Segunda frase agrupada sozinha, fontes em Google Fonts.
- Sobrou cauda de uns 865ms de tela preta depois que tudo já
  sumiu. Não é erro de importação, é tempo morto no fim.

## Editável / limites

- As duas frases editáveis, roxo #FF5045DE trocável.
- Em montagem, cortar a cauda preta final e sair por volta de
  3,9s, ou encurtar o hold se o áudio pedir ritmo rápido.
- A linha é roundrect preenchido com `drawingprogress`: não
  depender dela desenhar progressivamente, o fade dela é que
  garante a entrada.

---

# Peça 23:23 Fechamento assinatura, versão final do usuário

Export original: `references/pecas/peca-23.xml`
Canvas 1080x1920, 30fps, fundo preto, duração 4632ms.
Nasceu do rascunho `rascunho-fech1-assinatura-hold.xml`
reeditado pelo usuário no AbsentMotion. Vale esta versão, não
o rascunho.

## O que é

**Fechamento de assinatura**, energia 3. "LOGO" branco dando
pop elástico com rotação de -6 pra 0 graus sobre um círculo
azul, slogan cinza por texttransform overlap 10 e sublinhado
roxo se desenhando.

## O que o usuário mudou do rascunho

- Bloco roxo de logo virou círculo azul #FF3E63DD, filho do
  texto LOGO via `parent`, acompanhando a escala dele.
- Duração esticada de 2400 pra 4632ms. O conjunto assenta e
  segura até uns 2,43s, depois o grupo inteiro sai num fade
  longo até o fim.
- Fontes em Google Fonts: Cal Sans no LOGO, Plus Jakarta Sans
  no slogan.

## Editável / limites

- LOGO e slogan editáveis. Como o círculo é filho do texto,
  trocar tamanho do LOGO mexe junto no círculo.
- Não é hold até o último frame: pra assinatura segurada,
  cortar por volta de 2,4s. Pra fechar sumindo, usar o fade
  longo como saída.
- Círculo azul e sublinhado roxo são cores diferentes: ao
  trocar a cor da marca, trocar os dois se a ideia for uma cor
  só.

---

# Peça 24:24 Na frente das pessoas certas

Export original: `references/pecas/peca-24.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2099ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 1.xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (2 slots, ordem do XML): 'Ele só está na frente das '; 'pessoas certas'.
- **Fontes**: PlusJakartaSans-Medium.ttf, Boldstrom-z87Ml.ttf.
- **Mídia**: nenhuma.

---

# Peça 25:25 Venda realizada com notificação

Export original: `references/pecas/peca-25.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2199ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 2.xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (7 slots, ordem do XML): 'Quando eu entendi como o marketing realmente funciona'; 'Venda Realizada'; 'agora'; 'Você recebeu uma transferência de R$750'; 'Venda Realizada'; 'agora'; 'Você recebeu uma transferência de R$750'.
- **Fontes**: CalSans-Regular.ttf, PlusJakartaSans-Medium.ttf, PlusJakartaSans-Bold.ttf.
- **Mídia**: ED65EF5961B4509FF15A68C06804AA1E4F1E562F.PNG, F580B05EB552309C9C52C0DAB22FE2D44A2F0DE8.JPG.

---

# Peça 26:26 Estratégia exclusiva com serviços

Export original: `references/pecas/peca-26.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2532ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 3.xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (5 slots, ordem do XML): 'Você terá uma estratégia '; 'exclusiva para o seu mercado'; 'Marketing de Conteúdo'; 'Google Ads '; 'Automação'.
- **Fontes**: PlusJakartaSans-Medium.ttf, CalSans-Regular.ttf.
- **Mídia**: nenhuma.

---

# Peça 27:27 Onde tudo é simples

Export original: `references/pecas/peca-27.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2865ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 3 (1).xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (7 slots, ordem do XML): 'intuitiva '; 'Onde tudo é'; 'simples '; 'simples '; 'Direto ao ponto'; 'Direto ao ponto'; 'Direto ao ponto'.
- **Fontes**: Cal Sans.
- **Mídia**: nenhuma.

---

# Peça 28:28 Agendamento já está organizado

Export original: `references/pecas/peca-28.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2999ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 4.xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (11 slots, ordem do XML): 'Um minuto'; 'Seu'; 'Um minuto'; 'agendamento'; 'Agendamento '; '14 de Maio - 2026'; 'Oftalmologista '; 'JÁ ESTÁ'; 'Já '; 'está'; 'Organizado '.
- **Fontes**: Cal Sans, Montserrat, Montserrat.
- **Mídia**: 7E086A0613F45D7B59A033FAB297E1799CCA985B.png.

---

# Peça 29:29 Agenda on-line, você escolhe o horário

Export original: `references/pecas/peca-29.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 3399ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 4 (1).xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (9 slots, ordem do XML): 'Com o'; 'atendimento '; 'sendo..'; 'sendo..'; 'Agenda on-line '; 'Você escolhe o'; 'Você escolhe o'; 'Você escolhe o'; 'horário '.
- **Fontes**: Montserrat, Cal Sans.
- **Mídia**: B660C98091217799377F13C14784F30DA5A569BB.png.

---

# Peça 30:30 Atendimento on-line sem sair de casa

Export original: `references/pecas/peca-30.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2399ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 4 (2).xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (2 slots, ordem do XML): 'atendimento on-line '; 'Sem sair de casa '.
- **Fontes**: Montserrat, Cal Sans.
- **Mídia**: 38F19E574E6515B116BA7D48B69559E31369EF13.png, 7E086A0613F45D7B59A033FAB297E1799CCA985B.png, 8E111FC2D7F6864E37C7B55C137257CA2E5C0C48.png, 2FAFB41ABBE95A91B687F24D482446F46D364103.png.

---

# Peça 31:31 Direto pela plataforma

Export original: `references/pecas/peca-31.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2032ms.
Chegou no lote `projeto_xml.zip` como `projeto parte nao sei 4 (3).xml`, sem nome de peça. Nome e função acima são inferidos do texto, não do usuário.

## O que é

Peça nova, versão do usuário, ainda sem análise de movimento. Energia, saída e
limites de velocidade não foram medidos: ler o XML antes de montar.

## Conteúdo real do XML

- **Textos** (2 slots, ordem do XML): 'Direto pela '; 'plataforma '.
- **Fontes**: Montserrat, Cal Sans.
- **Mídia**: 8E111FC2D7F6864E37C7B55C137257CA2E5C0C48.png, 70CEEABA17CA2B97D8FEFB3353D89E256ABE4068.png, FD7C91A6F2818931E1B1BBD40CD8EE8ECB79676E.png, 405CE6E961DCFCEE94D142E0D6E548B03199C96E.jpg.
