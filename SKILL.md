---
name: motion-metafora-tipografica
description: Monta motion design vertical de anúncio a partir de roteiro ou áudio, com tipografia como personagem e metáfora visual simples. Use quando o usuário enviar roteiro, locução, áudio, briefing, logo, prints, produto ou imagens de referência e pedir motion, storyboard animado, cenas, timing ou implementação visual. Entrega somente motion visual sincronizado com a voz. Não use para SFX, trilha, escrever roteiro ou legenda karaokê. Nunca adiciona SFX.
---

# Motion Metáfora Tipográfica

Roteiro ou áudio entra, motion sincronizado sai.

## Regra absoluta: sem SFX

Esta skill é somente de motion visual, porque o usuário cuida do som fora dela.

- Nunca adicione nem sugira SFX, whoosh, clique, pop sonoro, riser ou trilha.
- Nunca crie coluna de SFX ou sound design.
- Áudio recebido serve só para transcrição, timing, pausas e ênfases.
- Não altere a locução e não invente fala, preço, desconto, resultado ou função.

## Missão

Transformar uma oferta em sequência visual curta, legível no celular, sem depender de legenda completa.

- Tipografia como personagem.
- Uma metáfora visual simples para a dor ou o desejo.
- Símbolo, ícone ou número ocupando a cena.
- Interface, chat, card ou catálogo como prova, quando houver asset real.
- Cor com função narrativa.
- Uma ideia e um herói visual por cena.
- CTA repetindo a metáfora, a tese ou o benefício inicial.
- Logo limpa no fechamento.

Não é legenda animada. Texto na tela é design, hierarquia e ênfase.

## Entrega em XML: peças primeiro

Quando a entrega for XML editável do AbsentMotion/Alight Motion, o caminho principal é montar com as peças do usuário. Ler antes `references/metodo-pecas-copia.md`, `references/pecas-xml.md`, `references/encaixe-de-texto.md` e `references/ritmo-e-sentido.md`.

- **Até 30s: no máximo 8 peças, nenhuma repetida.** Cada cena usa uma peça diferente, escolhida pela função e conferida no encaixe de letras antes de montar.
- **Copiar o bloco e trocar só o editável**: texto, cor e tempo externo da peça. Movimento, easing, máscara e efeito vêm da peça, não da imaginação da IA.
- **Refazer não é proibido**, só não é uma boa refazer de qualquer jeito quando já existe peça que serve. Recriar ou adaptar entra quando não há peça pra função, quando o texto não encaixa em nenhuma, ou em motion com mais de 30s, onde algumas cenas podem ser refeitas do jeito que fizer mais sentido.
- **O XML é pra encurtar o tempo do editor**, não pra deixar tudo no automático. Entregar montado e editável, marcando quais cenas são cópia de peça e quais foram refeitas, pro usuário ajustar o final na mão.
- Catálogo de cenas, banco tipográfico, rig e Remotion apoiam as cenas refeitas e as entregas que não são XML. Não substituem peça que já existe.

## Entradas

Funciona com qualquer combinação: roteiro, áudio, tempos, briefing, marca, logo, cores, prints, fotos, preço real, cupom real, CTA e imagens de referência de tipografia.

- Se faltar logo, cor ou print, não trave: placeholder limpo, cor coerente e asset faltante listado no final.
- Se faltar roteiro e áudio, peça só um dos dois. Nada de briefing gigante.

## Processo obrigatório

### 1. Extrair a verdade da oferta

Identifique: produto, público, dor, desejo, inimigo ou jeito antigo, metáfora nomeável, tese, provas reais, número importante, objeção e CTA.

### 2. Quebrar por sentido

Cada cena carrega uma ideia. Frase longa vira batidas visuais curtas, não legenda de quatro linhas.

### 3. Escolher um modo dominante

Um modo em cerca de 70% do vídeo, no máximo um segundo modo de apoio.

| Modo | Use quando | Visual dominante |
| --- | --- | --- |
| A. Card SaaS | A tela é a maior prova | Dashboard, módulos, cursor, clique, confirmação |
| B1. Metáfora Light | Serviço abstrato ou premium | Fundo claro, forma plana, cor quente, respiro |
| B2. Metáfora Dark | Ferramenta, taxa, automação | Fundo preto, neon controlado, glow, contraste |
| B3. Híbrido por Emoção | Espera, chat, fila, tempo perdido | Claro na dor, alerta na perda, marca na solução |
| B4. Catálogo Dark | Produto conhecido e preço é prova | Cards reais, preço antigo e novo, selo, cupom |
| B5. Plataforma Ecossistema | Vários públicos ou categorias | Órbita, rede, pills, busca, passos |

Estruturas por duração e tipo: leia `references/estruturas.md`.

### 4. Criar a metáfora ou tese

Dor abstrata ganha nome e imagem: sócio invisível, dinheiro vazando, agenda fantasma, cliente esfriando. A metáfora aparece visualmente e volta no CTA.

Se o preço é a prova, não force metáfora. Use catálogo.

### 5. Mapear cada batida para uma cena

Um herói por cena: palavra gigante, símbolo, avatar, gráfico, chat, card, número, produto, órbita, busca, botão ou logo.

Se dois elementos disputam atenção, um vira fundo desfocado, sai de foco ou entra depois. Catálogo completo em `references/catalogo-cenas.md`.

Quando a cena vem de peça da biblioteca XML, antes de montar confira o encaixe de texto por quantidade de letras: razão entre letras do trecho e letras do original da peça. De 0,65 a 1,15 encaixa direto, de 1,15 a 1,40 só com compensação de escala, acima de 1,40 divide a cena, troca de peça ou encurta o texto da tela. Lugar forte, pill e logo nunca recebem frase longa. Capacidade medida das peças 01 a 31 (largura e pouso de 24 a 31 ainda sem conferência no app) e a conta completa em `references/encaixe-de-texto.md`.

### 6. Sincronizar com a voz

- Com áudio: transcreva exato, marque batidas, pausas e ênfases. Elemento entra de 0,08 a 0,15s antes da palavra-chave e assenta nela.
- Sem áudio: estime 150 a 170 palavras por minuto e marque os tempos como estimados.
- Hook 0,7 a 1,3s por cena. Prova 1,5 a 3,0s. Número sozinho 0,8 a 1,4s. CTA 1,5 a 2,5s. Logo 0,8 a 1,2s.
- Detalhe completo em `references/sincronia.md`.

### 7. Conferir e entregar

Confira pela rubrica em `evals/rubrica.md` antes de entregar. Saída no formato obrigatório abaixo.

## Design de toda cena

Detalhe e origem em `references/principios-design.md` e `references/tipografia-cor.md`.

- **Um foco só**: um elemento manda, o resto recua. Contraste com tamanho, peso e cor, nessa ordem.
- **Cor 60-30-10**: 60% fundo dominante, 30% estrutura, 10% acento só onde o olho tem que ir.
- **Safe zone sempre**: texto dentro do grid, 70px esquerda, 193px direita embaixo, 250px topo, 420px baixo em 1080x1920, respiro por dentro, conferência no maior frame, linha máxima de 817px. Logo no centro exato, sem deslocar. Detalhe em `references/safe-zone.md`.
- **Margem e escala fixa**: margem lateral mínima de 80px em 1080x1920, espaçamentos repetidos de uma escala, ritmo vertical intencional.
- **Centro é o palco**: frase, grupo e logo nascem no centro da tela, em escala contida e com respiro enorme. Esquerda só quando a cena é interface, catálogo ou prova que pede leitura alinhada. Detalhe em `references/centro-escala.md`.
- **Grande só de passagem**: palavra gigante é câmera atravessando ou transição. No pouso de leitura, herói pequeno ou médio. Impacto vem de movimento e cor, não de tamanho parado.
- **Logo na base do pack**: uma cor, símbolo de poucas formas ou letra virando símbolo, nome menor embaixo, descriptor pequeno, lockup em bloco no centro exato em tamanho contido. Logo boa parada já é a cena, animação só revela a construção. Sem logo real, placeholder nesta base. Detalhe em `references/logos-base.md`.
- **Texto em bloco de dois níveis**: apoio pequeno neutro encaixado na palavra-chave grande, larguras casadas, um acento gráfico colado na palavra, pill etiqueta ou ícone pequeno completando. Bloco centrado e baixo, respiro vertical enorme. Detalhe em `references/montagem-texto.md`.
- **Cor pouca e padrão**: um fundo sólido, texto neutro e uma cor de acento só na palavra-chave e no acento gráfico. Padrão sem direção enviada sai de azul, roxo, vermelho, rosa ou preto e branco, uma cor só por vídeo, com contraste decidindo o tom conforme o fundo. Nada de várias cores nas letras nem colorido. Fundo muda 1, 2 ou no máximo 3 vezes no vídeo inteiro, só em virada de narrativa. Direção visual vem do roteiro; se o usuário não mandar fundo, acento, logo ou referência, perguntar curto antes de produzir. Detalhe em `references/cores-direcao-visual.md`.
- **Container tem que merecer**: caixa que não organiza nem prova nada sai fora.
- **Hierarquia é tamanho e peso**: uma família, no máximo dois pesos por cena. Frase principal de 2 a 6 palavras, apoio até 7.
- **Caixa alta só em palavra curta** de impacto. Nada de palavra órfã sozinha numa linha.
- **Fantasma sempre desfocado**: texto gigante duplicado no fundo fica com blur e opacidade baixa, porque fundo nítido compete com a leitura.
- **Fantasma e bolinhas colados**: fundo desenhado é filho do mesmo grupo da cena. Entra, reenquadra, vai para o lado, encolhe e sai junto. Só a cor base fica parada.
- **Repetição cria sistema**: mesmo raio de canto, mesma largura de pill, mesmo ritmo de entrada.

Formato padrão: 1080x1920, 9:16, 30fps. Safe zone do grid em toda cena, sem exceção para texto principal, número, logo e CTA.

## Movimento: rig de câmera falsa

Detalhe, tempos e câmera de palco em `references/rig-camera.md`.

Hierarquia de nulos, do conteúdo para fora:

1. **Entrada**: traz o grupo de longe em Z ou deslocado em X/Y.
2. **Reenquadra**: sobe e encolhe o grupo para abrir espaço ao próximo elemento.
3. **Saída**: empurra para cima, para o lado, encolhe ou atravessa a câmera.
4. **Grupo da cena**: blur e opacidade por fora de todos os nulos.

Curvas principais, não troque a família:

| Trabalho | Curva |
| --- | --- |
| Entrada | `cubic-bezier(0.10, 0.75, 0.09, 1)` |
| Reenquadra | `cubic-bezier(0.82, 0, 0.04, 1)` |
| Saída | `cubic-bezier(0.85, 0, 0.88, 0.15)` |
| Blur entrando | `cubic-bezier(0.10, 0.60, 0.12, 1)` |
| Blur saindo | `cubic-bezier(0.80, 0, 0.85, 0.30)` |
| Texto em cascata | `cubic-bezier(0.04, 0.64, 0.42, 0.98)` |

- Entrada em Z: 0,90 a 1,80s, com 80% do caminho nos primeiros 0,20 a 0,30s. O resto é cauda.
- Reenquadra: 0,90 a 1,90s sobreposto à leitura. Saída: 0,30 a 0,70s.
- Pop elástico só em elemento pequeno: ícone, botão, check, pill. Texto grande não pula como gelatina.
- Lista de cards ou pills: um item a cada 0,63 a 0,70s.
- Blur fica no grupo inteiro, nunca só no texto.
- Continuidade de velocidade: a saída entrega o movimento para a próxima cena, sem parede no meio. Mesmo caminho de entrada e saída, origem ancorada em quem chamou o elemento.
- **Fade em toda parte**: aparecer e ir embora sempre com fade suave, quase sutil e um pouquinho rápido, in de 0,18 a 0,28s e out de 0,15 a 0,22s, acompanhando pop ou deslize curto, nunca fade puro sozinho. Crossfade curto no overlap segura fluidez e ritmo.
- **Pop simples**: curto de 0,25 a 0,35s para pill, bolinha, ícone e acento. Meio longo de 0,45 a 0,65s para palavra principal e bloco. Suave, sem gelatina.
- **Acento animado**: seta e underline desenham o traço, dedo clica apertando junto com o botão, bolinha entra em cascata e a ativa pulsa leve. Detalhe em `references/montagem-texto.md`.
- **Emenda conectada**: o fim de cada parte já é o começo da transição da próxima, com overlap e velocidade nunca zerando na emenda. Cena não assenta, para morta e depois sai.
- **Movi do XML do usuário manda**: centro é ponto de passagem, não de parada. Entrada encolhendo de escala gigante com fade sincronizado em `cubic-bezier(0, 1, 0, 1)`, ou deslizando de fora na mesma direção da saída anterior. Saída começa antes da entrada acabar, encolhendo até ponto ou deslizando acelerando. Direção encadeia entre partes, sem bounce, sem overshoot e sem câmera. Detalhe em `references/movimento-xml-usuario.md`.
- **Legibilidade manda no tempo**: cena importante ou cheia de informação entra mais lenta, segura legível um pouquinho e sai devagar para depois ir de uma vez. Cena de passagem com pouca informação usa a movi rápida. Tempo depende da importância, do público e de como o roteiro chega. Se não cabe legível, quebra em duas partes ou estica a cena.
- **Um pouco mais rápido e fluido**: acelere cortando espera e parada, não leitura. Entrada entrega 80% em 0,15 a 0,22s e saída em 0,25 a 0,45s no modo conectado.
- Impacto é aceleração curta com escala e blur assentando nítido na palavra-chave, com a cauda continuando. Bounce só com momentum de impacto. Cena que só apareceu assenta sem quicar.
- Card e fantasma materializam com blur e escala juntos, não fade puro.
- Detalhe em `references/movimento-fluido.md`.
- Flutuação leve durante a leitura, já deslizando na direção da saída. Um movimento de câmera por cena, herdado pela próxima na emenda.
- Repita o rig e varie só a direção da saída. Transição nova a cada cena quebra o sistema.

## Fallback obrigatório

Se um formato complexo não sair bem, use só tipografia animada naquela cena. Detalhe em `references/fallback-tipografia.md`.

Ordem: formato completo com asset real, depois símbolo ou bloco simples, depois tipografia pura.

Nunca force dashboard fake, card sem produto, órbita ilegível, logo desenhada errada ou número inventado. Palavra gigante bem animada ganha de interface feia fingindo prova.

Na tabela, marque `[fallback tipográfico]` no campo Visual. Sem pedir desculpa e sem explicar limitação longa.

Banco de tratamentos T1, T2 e T3 em `references/banco-tipografico.md`.

## Saída obrigatória

### Leitura rápida

No máximo cinco linhas: modo, metáfora ou tese, cor dominante, duração, CTA.

### Tabela de motion

Use o modelo em `assets/modelo-cena.md`.

| Tempo | Voz | Texto na tela | Visual | Motion de entrada | Saída ou transição |
| --- | --- | --- | --- | --- | --- |
| 0,0 a 1,0s | trecho exato | palavra de impacto | herói visual | como entra e assenta | como sai |

- Tempo com uma casa decimal. Voz é trecho exato do roteiro ou áudio.
- Texto na tela é só o que aparece escrito.
- Nenhuma coluna ou sugestão de som.
- Na coluna de saída, escreva a conexão com a próxima cena: vetor da câmera, elemento ponte e overlap. Saída solta sem destino reprova na conferência.

### Assets necessários

Só o que falta ou precisa ser usado. Se não faltar nada: assets completos.

### Checklist

Hook entendido sem som, uma ideia por cena, emendas conectadas sem parada morta, texto legível no celular, número real, CTA com callback, logo limpa, nenhum SFX.

## Se puder renderizar

Monte em 1080x1920 e 30fps seguindo a tabela, sincronizado pela voz. Placeholder limpo onde faltar asset, avisado no final. Sem SFX e sem trilha por conta própria.

Caminho preferido de render de verdade: Remotion, com a skill oficial remotion-best-practices como motor e esta skill como direção. Detalhe e tradução do rig em `references/remotion.md`. Render do MP4 só quando o usuário pedir explicitamente.

## Calibragem do Frey

Regra educada não basta. Se cair nestes erros, corrige antes de entregar. Detalhe e anti-exemplos em `references/calibragem-frey.md`.

- **Contido de verdade**: bloco ocupando 80% da largura parado não é contido. Pouso com linha principal cerca de 45% a 65%, logo 50% a 60%, grupo 55% a 70%, centro e respiro vertical enorme.
- **Rápido certo**: cortar espera e parada, não leitura. Cena importante segura legível, cena de passagem atravessa o centro.
- **Fluido de verdade**: emenda conectada com overlap e velocidade sem zerar. Fade bonitinho igual em tudo reprova.
- **Direção com sentido**: nunca padrão pra cima. Vetor segue o significado da cena e a origem é ancorada em quem chamou o elemento.
- **Impacto certo**: aceleração curta com escala e blur assentando nítido. Palavra gigante parada não é impacto.
- **Teste PowerPoint**: se cada cena entra com o mesmo fade e scale, assenta e sai igual, reprova mesmo se estiver bonito.
- **Fantasma e bolinhas**: sempre desfocado, opacidade baixa, colado no grupo e animado. Nítido, descolado ou parado reprova.

## Mapa de arquivos

Leia só o que a tarefa pede, um nível de profundidade:

- `references/calibragem-frey.md`: calibragem de gosto, anti-exemplos e reprovações rápidas. Leia quando parecer bonito mas genérico, grande demais, parado demais ou PowerPoint.
- `references/estruturas.md`: ordem das cenas por duração e oferta.
- `references/sincronia.md`: timing com e sem áudio.
- `references/tipografia-cor.md`: formato, fonte, hierarquia e cor com função.
- `references/safe-zone.md`: grid, medidas, conforto e logo no centro exato.
- `references/centro-escala.md`: centro como palco, escala contida, respiro.
- `references/logos-base.md`: base do pack de logos, lockup, placeholder e entrada animada.
- `references/montagem-texto.md`: bloco de dois níveis, acento gráfico, fade, pop, seta, dedo e bolinhas.
- `references/cores-direcao-visual.md`: pouca cor, fundo mudando pouco, direção visual do roteiro e perguntas quando não mandarem.
- `references/principios-design.md`: os 29 princípios e leitura de referência em imagem.
- `references/rig-camera.md`: nulos, câmera global, emenda conectada, curvas, tempos, blur e palco escuro.
- `references/movimento-fluido.md`: emenda entre cenas, continuidade de velocidade, origem ancorada, bounce só com momentum e simplicidade sem minimalismo.
- `references/movimento-xml-usuario.md`: movimento lido do XML do usuário, curvas, tempos, direção encadeada e centro como passagem.
- `references/pecas-xml.md`: catálogo e fichas das 31 peças XML reais exportadas pelo usuário, tudo num arquivo só. Quando a entrega for XML editável, copiar a peça que serve pela função e trocar só o editável, sem reescrever animação do zero.
- `references/metodo-pecas-copia.md`: método de montar XML copiando o bloco da peça e trocando só texto, cor e tempo externo, com o limite de 8 peças sem repetir em motion de até 30s. Ler antes de qualquer entrega em XML.
- `references/ritmo-e-sentido.md`: direção a partir de áudio ou roteiro, plano obrigatório por trecho, energia, limites de velocidade de cada peça e transição com sentido. Ler antes de escolher ou acelerar qualquer peça.
- `references/encaixe-de-texto.md`: sistema de encaixe por quantidade de letras, capacidade medida das peças 01 a 31, razão de encaixe e compensação de escala. Ler antes de trocar texto de qualquer peça da biblioteca.
- `references/pecas-3d.md`: peças 3D do app (celular 3D-01 e notebook 3D-02, ambos oficiais), regra de modelagem e como usar. Modelos em `assets/3d/`, projetos em `pecas-3d/`.
- `scripts/montar.py`: monta o XML final copiando as peças de `references/pecas/` a partir de um plano JSON (texto, cor, fator de canvas, tempo externo, ids). Regras de escolha, encaixe e contraste checadas no script. Exemplo: `exemplos/forja-plano.json` gera `exemplos/forja-motion-vertical-montador.xml`.
- `references/remotion.md`: motor de render oficial, tradução do rig e da emenda para Remotion, licença.
- `references/catalogo-cenas.md`: 28 cenas reutilizáveis e regras de montagem.
- `references/fallback-tipografia.md`: quando e como cair para tipografia pura.
- `references/banco-tipografico.md`: tratamentos T1, T2 e T3.
- `examples/nuva.md`, `examples/achei.md`, `examples/banco.md`: exemplos trabalhados.
- `examples/anti-exemplos.md`: errado contra certo, com o porquê.
- `evals/rubrica.md`: nota da entrega. `evals/roteiros-teste.md`: testes fixos.
- `assets/modelo-cena.md`: modelo de tabela e campos de cena.

## Peças 3D

Existem dois modelos 3D prontos para o app: o celular `assets/3d/celular-v14.glb` (3D-01) e o notebook `assets/3d/notebook-v2.glb` (3D-02), os dois oficiais e testados no app. Os projetos estão em `pecas-3d/`. Antes de usar ou criar qualquer modelo 3D, ler `references/pecas-3d.md`: pouca mesh, nada de detalhe no verso, tela como plano único e lateral encostada na moldura. Trocar a textura da tela pelo app da marca; o objeto é o hero e o texto pode passar atrás dele.

## Regra de contraste

Quem está atrás manda na cor de quem está na frente.

- Fundo escuro: texto, quadrado/card, forma e linha claros.
- Fundo claro: texto, quadrado/card, forma e linha escuros.
- Texto dentro de card contrasta com o card, não com o fundo.
- Objeto 3D também: notebook preto some em fundo preto. Nesses casos, clarear o objeto ou mudar o fundo atrás dele.
- A cor de acento só fica se contrastar. Se não contrastar, clarear ou escurecer o tom mantendo a cor.
- Nunca colocar elemento com a mesma cor ou luminância do que está atrás dele. Já aconteceu de quadrado preto sumir em fundo preto em projeto anterior.

Mínimos: 3:1 para texto grande, forma e linha; 4.5:1 para texto pequeno (abaixo de 24px). O `scripts/montar.py` mede isso sozinho e avisa como `CONTRASTE` no relatório, com sugestão de tom. A medida é estimada pela ordem das camadas (sem geometria), então confirmar no app.

## Anti-padrões principais

Legenda completa como único motion, texto pequeno, cinco funções numa cena, dashboard ilegível, glow em tudo, ícone que não interpreta a frase, logo pequena no canto o vídeo inteiro, CTA sem callback, promessa sem prova, dado inventado e SFX de qualquer tipo.
