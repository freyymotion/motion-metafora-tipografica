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
| 24 Posicionamento com público certo | `references/pecas/peca-24.xml` | Promessa em dois níveis com ícones de pessoa | 3 | 2099ms | Sobe com blur e fade nos últimos ~370ms |
| 25 Notificação de venda | `references/pecas/peca-25.xml` | Prova: card de notificação de venda com frase de apoio | 4 | 2199ms | Encolhe até ponto enquanto desliza pra direita, fade nos últimos ~670ms |
| 26 Estratégia com serviços em pills | `references/pecas/peca-26.xml` | Promessa em dois níveis com lista de serviços em pills | 3 | 2532ms | Fade de ~200ms (2336 a 2533ms) com o bloco ainda subindo, sem movimento de saída |
| 27 Intuitiva, simples e direto ao ponto | `references/pecas/peca-27.xml` | Promessa em três batidas curtas | 5 | 2865ms | Texto vai pro lado encolhendo a 0,18 e se espreme até uma linha; fade final de ~230ms (2633 a 2866ms) |
| 28 Um minuto: agendamento organizado | `references/pecas/peca-28.xml` | Prova e UI: card de agendamento com frase em cinco atos | 5 | 2999ms | Câmera sobe e o círculo vermelho inunda; "Organizado" fecha e o grupo some em fade de ~230ms (2733 a 2966ms) |
| 29 Atendimento com agenda on-line | `references/pecas/peca-29.xml` | Promessa em dois atos: atendimento e agenda on-line | 4 | 3399ms | Bulge + blur + fade em ~1s (1634 a 2600ms locais, ~2,4 a 3,4s) |
| 30 Atendimento on-line com painel de barras | `references/pecas/peca-30.xml` | UI: painel com gráfico de barras animado e frase | 4 | 2399ms | Painel desce com flip em Y (rotY até -62,8°), blur e fade (1,6 a 2,4s) |
| 31 Direto pela plataforma | `references/pecas/peca-31.xml` | UI: mockup de telas deslizando com frase curta | 3 | 2032ms | Fade com blur de ~330ms (1699 a 2032ms); o flip já chegou plano |

A peça 01 chegou duas vezes, a segunda cópia é idêntica e não
virou peça nova. A peça 10 chegou depois, por limite de envio,
e as peças 11 a 18 vieram no lote seguinte, nenhuma repetida.
As peças 19 a 23 nasceram de rascunhos da IA reeditados pelo
usuário. No lote das peças 20 a 23 ele reenviou o CTA botão
idêntico ao da peça 19, que não virou peça nova, e os outros
três fechamentos rascunhados não foram feitos.
As peças 24 a 31 chegaram juntas no lote `projeto_xml.zip` e foram medidas só pelo XML. As fichas 02 a 31 guardam o caminho do arquivo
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

# Peça 24:24 Posicionamento com público certo

Export original: `references/pecas/peca-24.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2099ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: Promessa em dois níveis com ícones de pessoa.
- **Energia**: 3. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `apoio`: "Ele só está na frente das", 20 letras, encaixa direto de 13 a 23
  - `forte`: "pessoas certas", 13 letras, encaixa direto de 8 a 15
- **Acelerar**: não; a palavra forte só termina de assentar perto de 2069ms, colada na saída.
- **Desacelerar**: não esticar; faltaria hold e o texttransform da palavra forte é longo demais pra encurtar.
- **Fontes**: PlusJakartaSans-Medium.ttf (fora do repo), Boldstrom-z87Ml.ttf (fora do repo).
- **Mídia**: nenhuma.
- **Saída**: Sobe com blur e fade nos últimos ~370ms.

## Movimento

- **0 a 1100ms**: apoio "Ele só está na frente das" (PlusJakartaSans-Medium, escala 0,76) se revela por `texttransform` (start 0→1 até ~1100ms) e, entre 1033 e 1367ms, sobe de y -11,6 para -36 (curva `cubicBezier 0.375 0 0 1`) pra abrir espaço.
- **1133 a 2069ms**: palavra forte "pessoas certas" (Boldstrom-z87Ml, amarelo-limão `#E6F447`, escala 1,15) se revela por `texttransform` até 2069ms. Um retângulo da mesma cor por baixo desenha com `absent.wipe` (end -0,004→1, 1320 a 2067ms): marca-texto sob a palavra.
- **Ícones de pessoa**: três grupos de círculos com máscara (um círculo grande de ombros e um menor de cabeça, ordem de leitura do XML) dão pop de escala 0 para ~0,13 a 0,21: um lima `#C0CC3A` (0 a ~1100ms, gira de 135° para 0°) e dois índigo `#03008B` (1033 a 1567ms e 1233 a 1989ms). Leitura de forma feita pelo XML, sem render.
- **Câmera**: nulo pai entra deslizando da direita (x 601→0 interno, 0 a 2100ms) e cresce de 0,68 para 0,9 (767 a 1933ms), com respiro de escala 1,36→0,73→1,36 e giro até -27,7° no nulo dos ícones.
- **Saída**: nulos sobem o bloco (y 640→439 interno, 1633 a 2100ms), blur 0→0,57 a partir de 1733ms e opacidade 1→0 de 1933 a 2100ms. Não há hold: a palavra forte termina de se revelar quando a saída já começou.

## Editável e cuidado

- Editável: os dois textos e a cor `#E6F447` da palavra forte e do marca-texto (trocar juntas).
- Fontes **fora do repo**: `PlusJakartaSans-Medium.ttf` e `Boldstrom-z87Ml.ttf` (fonte de display incomum). Sem o arquivo, o app troca por padrão e a largura muda.
- Sem mídia. Sem texto em vetor. Os ícones de pessoa são formas, não trocam por logo.
- Parecida com a 02 (promessa em dois níveis), não repetida: aqui a entrada é lateral, com ícones e marca-texto, e não em profundidade.

---

# Peça 25:25 Notificação de venda

Export original: `references/pecas/peca-25.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2199ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: Prova: card de notificação de venda com frase de apoio.
- **Energia**: 4. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `apoio`: "Quando eu entendi como o marketing realmente funciona", 46 letras, encaixa direto de 30 a 53
  - `card_titulo`: "Venda Realizada", 14 letras, encaixa direto de 9 a 16
  - `card_hora`: "agora", 5 letras, encaixa direto de 3 a 6
  - `card_corpo`: "Você recebeu uma transferência de R$750", 33 letras, encaixa direto de 21 a 38
  - `card_titulo_copia`: "Venda Realizada", 14 letras, encaixa direto de 9 a 16
  - `card_hora_copia`: "agora", 5 letras, encaixa direto de 3 a 6
  - `card_corpo_copia`: "Você recebeu uma transferência de R$750", 33 letras, encaixa direto de 21 a 38
- **Acelerar**: pouco; a frase de apoio já entra em movimento contínuo (1,8s).
- **Desacelerar**: só se a locução pedir: o miolo legível é curto (~1000 a 1500ms), antes do encolhimento.
- **Fontes**: CalSans-Regular.ttf (fora do repo), PlusJakartaSans-Medium.ttf (fora do repo), PlusJakartaSans-Bold.ttf (fora do repo).
- **Mídia**: ED65EF5961B4509FF15A68C06804AA1E4F1E562F.PNG, F580B05EB552309C9C52C0DAB22FE2D44A2F0DE8.JPG.
- **Saída**: Encolhe até ponto enquanto desliza pra direita, fade nos últimos ~670ms.

## Movimento

- **0 a 966ms**: blur do grupo 0,54→0 (foco entrando).
- **0 a 2199ms**: frase de apoio "Quando eu entendi como o marketing realmente funciona" (CalSans, escala 0,61) entra por `texttransform` com `position` x de -1080 para 0, ou seja, vem da esquerda durante a peça inteira, com `textspacing`.
- **Card**: "Venda Realizada" + "agora" + "Você recebeu uma transferência de R$750" dentro de um retângulo arredondado, com ícone recolorido por `absent.solid` (mídia). Existe uma cópia maior e levemente desfocada (blur 0,135, escala 0,86) por trás do card (a "sombra" em eco). Os dois grupos são filhos do mesmo nulo.
- **Nulo da câmera**: x -130→336 interno (0 a 2200ms), deriva contínua pra direita; o ícone anda de x -203→24,6.
- **Saída**: de 1533 a 2200ms o nulo encolhe de 1,01 até ~0 (ponto) e a opacidade do grupo cai de 1 a 0 entre 1833 e 2200ms.

## Editável e cuidado

- Editável: frase de apoio e os 3 textos do card. **Os 3 textos do card existem duas vezes** (card e cópia desfocada), trocar nos dois.
- Valor "R$750" é do exemplo, trocar por valor real do roteiro.
- **Mídia**: 1 PNG e 1 JPG com caminho local do celular (`file:/data/user/0/app.absentmotion/...`). Sem eles o card abre com ícone e foto faltando.
- Fontes **fora do repo**: `CalSans-Regular.ttf`, `PlusJakartaSans-Medium.ttf`, `PlusJakartaSans-Bold.ttf`.
- Sem texto em vetor. É a única peça da biblioteca com card de notificação.
- Cor do texto do card `#7F7F7F`: conferir contraste com o fundo do card antes de reusar.

---

# Peça 26:26 Estratégia com serviços em pills

Export original: `references/pecas/peca-26.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2532ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: Promessa em dois níveis com lista de serviços em pills.
- **Energia**: 3. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `apoio`: "Você terá uma estratégia", 21 letras, encaixa direto de 14 a 24
  - `forte`: "exclusiva para o seu mercado", 24 letras, encaixa direto de 16 a 28
  - `pill`: "Marketing de Conteúdo", 19 letras, encaixa direto de 12 a 22
  - `pill`: "Google Ads", 9 letras, encaixa direto de 6 a 10
  - `pill`: "Automação", 9 letras, encaixa direto de 6 a 10
- **Acelerar**: pouco; as pills precisam de ~1,8s pra entrar.
- **Desacelerar**: sim, no fim: o bloco já está legível depois de ~1800ms e o fade só começa em 2336ms.
- **Fontes**: PlusJakartaSans-Medium.ttf (fora do repo), CalSans-Regular.ttf (fora do repo).
- **Mídia**: nenhuma.
- **Saída**: Fade de ~200ms (2336 a 2533ms) com o bloco ainda subindo, sem movimento de saída.

## Movimento

- **0 a 592ms**: blur 0,875→0 e opacidade 0→1 (0 a 296ms).
- **Fundo próprio**: retângulo `#547940` escala 3,6x6,4 cobre a tela inteira (verde-oliva) por cima do preto do canvas. Trocar o fundo = trocar esse retângulo.
- **Textos**: apoio "Você terá uma estratégia" (PlusJakartaSans-Medium, escala 0,68) e forte "exclusiva para o seu mercado" (CalSans, `#446555`, escala 0,74) sem efeito de texto; um retângulo `#446555` com `absent.wipe` (end -0,01→1 em ~2,5s) corre por baixo.
- **Pills inclinadas** entram em escala 0→cheia com easing elástico, em ordem "Automação" (0 a 934ms, -6,9°), "Google Ads" (234 a 1467ms, 14,3°) e "Marketing de Conteúdo" (667 a 1767ms, -9,2°). Cada pill é um retângulo arredondado `#446555` com texto dentro.
- **Nulo único**: sobe de y 1000→640 interno (0 a 2566ms) com escala 1→1,08, deriva contínua.
- **Saída**: só fade final; a peça não tem movimento de saída.

## Editável e cuidado

- Editável: apoio, forte e os 3 textos de pill. **Largura da pill é fixa**: texto novo maior que o original (21, 9 e 9 letras) pede ajustar o `size` do roundrect junto, como nas pills da peça 08.
- Fontes **fora do repo**: `PlusJakartaSans-Medium.ttf` e `CalSans-Regular.ttf`.
- Sem mídia, sem vetor. É a mais limpa de copiar do lote.
- Cor `#446555` (verde-azulado) é a mesma do passo 2 da peça 03: mapear pra cor da marca nos 5 lugares (forte, wipe, 3 pills) e o fundo `#547940`.

---

# Peça 27:27 Intuitiva, simples e direto ao ponto

Export original: `references/pecas/peca-27.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2865ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: Promessa em três batidas curtas.
- **Energia**: 5. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `forte_ato1`: "intuitiva", 9 letras, encaixa direto de 6 a 10
  - `apoio_ato2`: "Onde tudo é", 9 letras, encaixa direto de 6 a 10
  - `forte_ato2`: "simples", 7 letras, encaixa direto de 5 a 8
  - `forte_ato2_copia`: "simples", 7 letras, encaixa direto de 5 a 8
  - `forte_ato3`: "Direto ao ponto", 13 letras, encaixa direto de 8 a 15
  - `forte_ato3_copia`: "Direto ao ponto", 13 letras, encaixa direto de 8 a 15
  - `forte_ato3_copia_2`: "Direto ao ponto", 13 letras, encaixa direto de 8 a 15
- **Acelerar**: não; já são 3 atos em 2,9s, com 0,5 a 0,8s por ato.
- **Desacelerar**: não esticar. Se o roteiro pede lento, usar só um ato (cortar a peça por ato) ou trocar de peça.
- **Fontes**: Cal Sans (Google Fonts).
- **Mídia**: nenhuma.
- **Saída**: Texto vai pro lado encolhendo a 0,18 e se espreme até uma linha; fade final de ~230ms (2633 a 2866ms).

## Movimento

- **Ato 1, ~200 a 765ms**: "intuitiva" (CalSans, vermelho `#CD1D28`, size 32) sobe de baixo (y 318→23 interno) com squash vertical (escala 0,9x2,91→0,9x0,9) e `texttransform` 0→1 em 566ms. Três riscos vetoriais desenham em volta com `absent.drawingprogress`, e dois círculos (rosa `#B8738F` e roxo `#A53EE3`) abrem de ~0 para 3,2 e 6,1 com `absent.radialwipe`. Efeito `timequant` deixa o movimento em quadros travados.
- **Ato 2, ~766 a 1599ms**: "Onde tudo é" desliza da direita (x 304→-59 interno, 834ms) e "simples" (escala 4,16) entra girando de -20,8° para 0 esticando de 0,36x4,16 para 4,16, vindo de x 797→343. `timequant` cai de 32 para 23 fps. Fecha com íris (círculo `exclude` 8,9→0, ~1200 a 1599ms).
- **Ato 3, ~1600 a 2865ms**: "Direto ao ponto" aparece em três cópias fatiadas por `absent.wipe` que deslizam de x 250→0 interno com alpha 0→1 e piscam de opacidade (efeito glitch). Um disco vermelho encolhe de 3,29 para 0,49 e dois anéis claros (`#D4AEDB`, opacidade 0,29→0) expandem até 14,6x e 54,3x.
- **Em paralelo, 0 a 1599ms**: fundo lavanda `#A6B4E9` e um ponto com rastro (`movealongpath` + `echo`) correndo por um traço vetorial.
- **Saída**: nulo do texto vai pra direita encolhendo (x 0→184, escala 1→0,18, ~1533 a 2500ms), depois se espreme na horizontal até uma linha e sobe (~2557 a 2875ms); fade do grupo de 2633 a 2866ms.

## Editável e cuidado

- Editável: 3 frases e a cor vermelha `#CD1D28`. **"simples" existe 2x e "Direto ao ponto" 3x** (cópias do efeito glitch): trocar em todas.
- "Onde tudo é simples" e "intuitiva" são frases ligadas pelo sentido: texto novo tem que continuar fazendo sentido em 3 batidas.
- Sem mídia. Fontes Google Fonts (Cal Sans), sem arquivo no repo.
- 5 formas vetoriais (riscos, trilha, ponto) são desenho, não palavras.
- **Posição externa deslocada do centro** (embed em x 568,9, y 974,3 e escala 1,467): conferir o frame de pouso antes de montar.
- Mesmo motivo de risco da 28 (3 riscos com os mesmos tempos de desenho, rotação diferente).

---

# Peça 28:28 Um minuto: agendamento organizado

Export original: `references/pecas/peca-28.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2999ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: Prova e UI: card de agendamento com frase em cinco atos.
- **Energia**: 5. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `titulo_ato1`: "Um minuto", 8 letras, encaixa direto de 5 a 9
  - `apoio_ato1`: "Seu", 3 letras, encaixa direto de 2 a 3
  - `titulo_ato1_copia`: "Um minuto", 8 letras, encaixa direto de 5 a 9
  - `forte_ato1`: "agendamento", 11 letras, encaixa direto de 7 a 13
  - `card_titulo`: "Agendamento", 11 letras, encaixa direto de 7 a 13
  - `card_data`: "14 de Maio - 2026", 12 letras, encaixa direto de 8 a 14
  - `card_pill`: "Oftalmologista", 14 letras, encaixa direto de 9 a 16
  - `faixa_ato3`: "JÁ ESTÁ", 6 letras, encaixa direto de 4 a 7
  - `forte_ato3_a`: "Já", 2 letras, encaixa direto de 1 a 2
  - `forte_ato3_b`: "está", 4 letras, encaixa direto de 3 a 5
  - `forte_ato4`: "Organizado", 10 letras, encaixa direto de 6 a 12
- **Acelerar**: não; é a peça mais densa do lote (5 atos em 3s).
- **Desacelerar**: cortar por ato em vez de esticar: o ato 1 ("Um minuto / Seu agendamento") funciona sozinho em ~1,1s.
- **Fontes**: Cal Sans (Google Fonts), Montserrat (Google Fonts), Montserrat (Google Fonts).
- **Mídia**: 7E086A0613F45D7B59A033FAB297E1799CCA985B.png.
- **Saída**: Câmera sobe e o círculo vermelho inunda; "Organizado" fecha e o grupo some em fade de ~230ms (2733 a 2966ms).

## Movimento

- **0 a 632ms**: `absent.radialblur` zoom 0,38→0 e nulo em profundidade z -1090→0 (134 a 767ms): entrada vindo de trás.
- **134 a 566ms**: "Um minuto" (CalSans, `#CD1D28`) aparece com `absent.wipe` e uma cópia deslocada. De 567 a 1100ms entram "Seu" e "agendamento" em fade; os nulos deslocam o conjunto pra esquerda (x 0→-292, escala 1→0,72).
- **367 a ~1500ms**: card "Agendamento / 14 de Maio - 2026 / Oftalmologista" (retângulo arredondado vermelho, pill ciano `#5CF6F4` com "Oftalmologista" e um ícone recolorido por `absent.solid`) pipoca de escala 0 para 0,65 girando de 41,7° para 0, e o `absent.flip` inclina em 3D devagar (eixo 37°→319° até ~2950ms). Três riscos (`drawingprogress`) desenham em volta.
- **1067 a 2101ms**: faixa vermelha sobe (y 1580→749) com "JÁ ESTÁ" correndo; "Já" e "está" (size 80) sobem de y 450/699 para -84/82 e aparecem em fade (1200 a 1534ms). Círculo cresce de 2,17 para 17,7 (1500 a 2253ms) e inunda a tela. Um ponto com rastro (`movealongpath` + `echo`) percorre a cena.
- **1900 a 2999ms**: ato final em fundo `#B9AE89`: "Organizado" (escala 0→0,9, gira 7,7°→0, letterspacing -1,9→0) sobe de y 860→0, com anéis `radialwipe` vermelhos e outro ponto com rastro.
- **Câmera**: nulos sobem o conjunto ("tudo" y 0→-403 até 1958ms, nulo 6 y 0→-324 até 2560ms). Saída: opacidade 1→0 de 2733 a 2966ms.

## Editável e cuidado

- Editável: 11 textos. **"Um minuto" existe 2x. "JÁ ESTÁ" (faixa) e "Já" + "está" (size 80) dizem a mesma coisa**: trocar juntos.
- Card tem dados do exemplo (14 de Maio - 2026, Oftalmologista): trocar por dados do roteiro ou tirar.
- **Mídia**: 1 PNG 840x840 `blocked-am-internal` (`missing=true`), não viaja com o XML.
- Fontes Google Fonts (Cal Sans, Montserrat 500/600).
- 6 formas vetoriais (riscos, ícone, trilhas) são desenho; nenhum texto em vetor.
- Posição externa deslocada do centro (x 551,2; y 914,5): conferir o pouso.
- Mesmo motivo de risco da 27 e mesmo ponto com rastro das 27, 29 e 31.

---

# Peça 29:29 Atendimento com agenda on-line

Export original: `references/pecas/peca-29.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 3399ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: Promessa em dois atos: atendimento e agenda on-line.
- **Energia**: 4. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `apoio_ato1`: "Com o", 4 letras, encaixa direto de 3 a 5
  - `forte_ato1`: "atendimento", 11 letras, encaixa direto de 7 a 13
  - `eco_ato1`: "sendo..", 5 letras, encaixa direto de 3 a 6
  - `eco_ato1_copia`: "sendo..", 5 letras, encaixa direto de 3 a 6
  - `forte_ato2`: "Agenda on-line", 12 letras, encaixa direto de 8 a 14
  - `apoio_ato2`: "Você escolhe o", 12 letras, encaixa direto de 8 a 14
  - `apoio_ato2_copia`: "Você escolhe o", 12 letras, encaixa direto de 8 a 14
  - `apoio_ato2_copia_2`: "Você escolhe o", 12 letras, encaixa direto de 8 a 14
  - `forte_ato2_b`: "horário", 7 letras, encaixa direto de 5 a 8
- **Acelerar**: sim, o ato 2 tem ~1s de hold legível (aprox. 2,0 a 2,4s absolutos) que dá pra encurtar.
- **Desacelerar**: o ato 2 aguenta um hold maior antes do bulge de saída, sem esticar entrada nem saída.
- **Fontes**: Montserrat (Google Fonts), Cal Sans (Google Fonts).
- **Mídia**: B660C98091217799377F13C14784F30DA5A569BB.png.
- **Saída**: Bulge + blur + fade em ~1s (1634 a 2600ms locais, ~2,4 a 3,4s).

## Movimento

- **Ato 1, 0 a 932ms**: grupo em fade 0→1 (166ms) e nulo cai de y 376→640 interno. "Com o" (cinza, Montserrat) desliza pra esquerda com `rastertransform` e letterspacing 1,8→0. "atendimento" (CalSans, `#CD1D28`, escala 1,65) cai de y -153→41 esticando de 0,07x1,65 pra 1,65 com `texttransform`. "sendo.." (duas cópias cinza) entra a partir de 500ms deslizando pra direita. Um sublinhado dourado (`#D0B83A`) desenha parcialmente (0→0,3).
- **Transição ~800ms**: o nulo do ato 1 sai pra esquerda (x 0→-460, 269 a 933ms) e o ato 2 já entra por cima (overlap de ~130ms).
- **Ato 2, ~800 a 3399ms**: retângulo cinza `#EAEAEA` entra em fade (300ms), segura e some até 2567ms locais. "Agenda on-line" (CalSans) abre com `radialwipe` num retângulo arredondado e um ícone de rotação vermelho pipoca (escala 0→1→0). "Você escolhe o" cai em três fatias com `wipe` + `rastertransform` (y -347→0) e "horário" (vermelho) desce de y 568→617.
- **Ponto com rastro** (`movealongpath` + `echo`) cruza o ato 2.
- **Saída**: `bulge` 0→0,4 e 0→-1, blur 0→0,71 (a partir de ~2034ms locais) e fade do grupo de 2300 a 2600ms locais (~2,4 a 3,4s absolutos).

## Editável e cuidado

- Editável: 9 textos. **"sendo.." existe 2x e "Você escolhe o" 3x** (cópias do efeito de fatia): trocar em todas.
- "atendimento sendo.." é uma frase com reticências aberta pra outra frase: texto novo tem que ter essa abertura.
- **Mídia**: 1 PNG 1650x1650 `blocked-am-internal` (`missing=true`).
- Fontes Google Fonts (Montserrat 500, Cal Sans).
- Sem texto em vetor. Duas formas vetoriais (sublinhado e trilha).
- Parte de uma série (28 a 31) do mesmo projeto de agendamento on-line.

---

# Peça 30:30 Atendimento on-line com painel de barras

Export original: `references/pecas/peca-30.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2399ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: UI: painel com gráfico de barras animado e frase.
- **Energia**: 4. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `apoio`: "atendimento on-line", 17 letras, encaixa direto de 11 a 20
  - `forte`: "Sem sair de casa", 13 letras, encaixa direto de 8 a 15
- **Acelerar**: não; já sai a ~1,6s.
- **Desacelerar**: o painel fica legível de ~1,2 a 1,6s; dá pra segurar um pouco ali.
- **Fontes**: Montserrat (Google Fonts), Cal Sans (Google Fonts).
- **Mídia**: 38F19E574E6515B116BA7D48B69559E31369EF13.png, 7E086A0613F45D7B59A033FAB297E1799CCA985B.png, 8E111FC2D7F6864E37C7B55C137257CA2E5C0C48.png, 2FAFB41ABBE95A91B687F24D482446F46D364103.png.
- **Saída**: Painel desce com flip em Y (rotY até -62,8°), blur e fade (1,6 a 2,4s).

## Movimento

- **0 a 667ms**: nulo de câmera vem de z -551→0 (push-in); nulo de parallax z -518→397 até 1567ms.
- **Painel**: retângulo arredondado escuro `#141414` com botão vermelho (escala 0,70→0,97, fade 400 a 734ms), uma forma recolorida por `absent.solid` que cresce de 0 a 1,03 em ~1,1s e **barras `#4B8EA1` que crescem em Y** (0→0,91, 0 a 867ms) e "respiram" (nulos com escala Y 1→0,2→1 entre 499 e 1674ms). Forma `#8692C5` gira até 11° e o grupo todo gira até -38° (1634 a 2354ms).
- **Textos**: "atendimento on-line" (cinza, Montserrat) desliza de x -147→3 (634 a 1743ms) e encolhe pra metade ao sumir (1534 a 2322ms); "Sem sair de casa" (CalSans, vermelho) entra da direita (x 212→-3, 700 a 2334ms) com `texttransform`.
- **Anéis magenta `#CA43D9`** (opacidade 0,27) crescem de ~0,3 para 5,1 e 6,6 (500 a 2365ms).
- **Saída**: nulo desce (y 640→1080, 1167 a 2300ms), `absent.flip` rotY 0→-62,8° (1589 a 2367ms), blur 0→0,56 (1860 a 2367ms) e fade 1825 a 2367ms.

## Editável e cuidado

- Editável: só 2 textos (17 e 13 letras). O resto é painel visual fixo.
- **Mídia**: 4 PNG `blocked-am-internal` (512x512, 840x840, 3024x1905 e 597x77), todos `missing=true`. Sem eles o painel perde ícones, tela e barra. O 3024x1905 e o 840x840 são os mesmos arquivos das peças 31 e 28.
- Fontes Google Fonts (Montserrat 500, Cal Sans).
- Uma forma vetorial (trilha). Sem texto em vetor.
- Irmã da 31: mesma saída em flip + blur, mesma imagem de tela.

---

# Peça 31:31 Direto pela plataforma

Export original: `references/pecas/peca-31.xml`
Canvas 1080x1920, 30fps, fundo #ff000000, duração 2032ms.
Chegou no lote `projeto_xml.zip` sem nome de peça. Nome e função vêm da leitura do XML (keyframes, efeitos, camadas), **sem render no app**: formas e tempos são lidos do arquivo.

## Ficha

- **Função**: UI: mockup de telas deslizando com frase curta.
- **Energia**: 3. 
- **Texto que cabe** (razão 0,65 a 1,15 do original):
  - `apoio`: "Direto pela", 10 letras, encaixa direto de 6 a 12
  - `forte`: "plataforma", 10 letras, encaixa direto de 6 a 12
- **Acelerar**: não; o texto só tem ~1,5s depois do vazio inicial.
- **Desacelerar**: não esticar; se precisar, cortar os 500ms iniciais (a peça já nasce de 0,5s de ponto verde).
- **Fontes**: Montserrat (Google Fonts), Cal Sans (Google Fonts).
- **Mídia**: 8E111FC2D7F6864E37C7B55C137257CA2E5C0C48.png, 70CEEABA17CA2B97D8FEFB3353D89E256ABE4068.png, FD7C91A6F2818931E1B1BBD40CD8EE8ECB79676E.png, 405CE6E961DCFCEE94D142E0D6E548B03199C96E.jpg.
- **Saída**: Fade com blur de ~330ms (1699 a 2032ms); o flip já chegou plano.

## Movimento

- **0 a 500ms: vazio de texto**. O embed principal começa em 500ms; antes só aparecem o fundo verde `#3CA777` e o ponto com rastro (vermelho, escala 0→0,3→0 em 1633ms, `movealongpath` + `echo`).
- **500 a 2032ms**: o grupo entra com `absent.flip` rotY -55,6°→0 e blur 0,605→0 (até 1532ms), vindo de x 172→0 interno e escala 1→0,93. "Direto pela" (cinza, Montserrat) desliza de x 42→-83 (1034ms) e "plataforma" (CalSans, vermelho) fica ao lado. Telas (mídia) deslizam da direita pra esquerda (x 379→176).
- **Ondas verdes `#93CA54`** (opacidade 1→0) crescem de ~0 para 3,5x e 5,4x (500 a 2033ms).
- **Saída**: nulo sobe y 640→534 (915 a 1533ms), blur volta a 0,455 e opacidade 1→0 de 1699 a 2032ms.

## Editável e cuidado

- Editável: só "Direto pela" e "plataforma" (10 letras cada).
- **Mídia**: 4 arquivos `blocked-am-internal` (3024x1905, 1920x1080, 1326x2664 e 1168x2129), todos `missing=true`: são screenshots de telas. Sem eles sobra um card vazio.
- Fontes Google Fonts (Montserrat 500, Cal Sans).
- Um embed extra de 1545x2309 (as telas) e uma forma vetorial (trilha).
- Sem texto em vetor. Prioridade baixa: função de UI já coberta melhor pela 30.
