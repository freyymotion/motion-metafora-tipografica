# Rig e câmera

> Ler ao animar qualquer cena.

## Rig de nulos

Câmera falsa com nulos encadeados. Não anime tudo na mesma camada.

1. **Nulo entrada**: Z entre -1040 e -1210 até 0, ou X/Y deslocado entre 300 e 650px em base 720x1280.
2. **Nulo reenquadra**: sobe o grupo entre 115 e 200px e reduz a escala para 0,67 a 0,84.
3. **Nulo saída**: sobe entre 240 e 455px, vai para o lado cerca de 620px, encolhe para 0 a 0,18 ou joga o Z até perto de 1950 atravessando a câmera.
4. **Grupo da cena**: blur e opacidade por fora de todos os nulos.

Cada nulo tem um trabalho só. A sensação de câmera vem da soma.

Fantasma, bolinhas e formas do fundo são filhos do mesmo grupo: seguem entrada, reenquadra, deslocamento e saída colados. Só a cor base fica parada.

## Câmera global e emenda conectada

Acima dos grupos de cena vai um **nulo de câmera global** que dura o vídeo inteiro e nunca zera entre cenas. As cenas trocam dentro dele enquanto ele continua empurrando, deslizando ou puxando. Rig por cena sozinho desconecta a emenda, porque cada grupo nasce e morre parado.

- Fim da cena atual já é o começo do movimento de câmera da próxima: um push, pan ou pull só, atravessando a troca.
- Próxima cena entra em overlap de 0,12 a 0,25s antes de a anterior terminar de sair, já em movimento no mesmo vetor.
- Elemento ponte fica fora da troca ou é herdado pela cena seguinte na mesma posição e velocidade.
- Velocidade na emenda nunca chega a zero. Leitura com cauda deslizando, deslize virando saída. Parada só em hold final, logo ou pergunta.

## Curvas reais

| Trabalho | Curva | Leitura |
| --- | --- | --- |
| Entrada em Z, X ou Y | `cubic-bezier(0.10, 0.75, 0.09, 1)` | Arranca rápido, assenta com cauda longa |
| Reenquadra | `cubic-bezier(0.82, 0, 0.04, 1)` | Começa devagar, acelera e pousa |
| Saída | `cubic-bezier(0.85, 0, 0.88, 0.15)` | Segura um instante e explode para fora |
| Blur entrando | `cubic-bezier(0.10, 0.60, 0.12, 1)` | Foco rápido, fim suave |
| Blur saindo | `cubic-bezier(0.80, 0, 0.85, 0.30)` | Desfoca acelerando |
| Texto em cascata | `cubic-bezier(0.04, 0.64, 0.42, 0.98)` | Cascata rápida com assentamento |
| Card subindo | `cubic-bezier(0.10, 0.65, 0.07, 1)` | Sobe forte e trava |

Pop de ícone, botão, check e pill: elástico local, escala de 0 ao final em 0,60 a 1,20s, parâmetros próximos de `local elastic 0.32 1.0 0.43 1.0`. Rotação começa entre 45 e 110 graus e termina em 0 no mesmo tempo.

## Tempos padrão

- Entrada em Z: 0,90 a 1,80s, 80% do caminho nos primeiros 0,20 a 0,30s.
- Entrada lateral ou vertical: 0,50 a 1,20s.
- Reenquadra: 0,90 a 1,90s sobreposto à leitura.
- Saída: 0,30 a 0,70s. Atravessando a câmera até 1,35s.
- Stagger de balões: 0,08 a 0,18s. Cards grandes: um a cada 0,63 a 0,70s.
- Sublinhado: 0,30 a 0,45s. Contagem: 0,60 a 1,00s.
- Leitura mínima depois de assentar: 0,45s. Logo: 0,80 a 1,20s.
- Modo conectado mais rápido: entrada entrega 80% em 0,15 a 0,22s, saída 0,25 a 0,45s, overlap entre cenas de 0,12 a 0,25s. Acelera cortando espera e parada morta, nunca cortando leitura.

## Blur de transição

No grupo inteiro, nunca só no texto. Entrada força 0,35 a 1,15 caindo para 0 em 0,43 a 1,03s. Saída de 0 até 0,55 a 0,75 nos últimos 0,20 a 0,60s. Opacidade cai só no final. Palavra única curta pode sair só encolhendo.

## Vida durante a leitura

Flutuação leve no nulo externo, magnitude perto de 12 e frequência 0,53 a 0,66. Brilho varrendo card em cerca de 1s. Círculo de progresso desenhando. Pills em órbita com compensação para continuar legíveis. Texto grande nunca gelatina.

## Palco escuro com glow

Um movimento de câmera por cena. Escreva a câmera na tabela: push-in, pull-back, pan, tilt, órbita, flip ou hold.

- **Palco**: fundo preto, luz radial atrás do centro, glow sobe no impacto e assenta.
- **Push-in**: aproxima rápido com blur leve, assenta nítido na palavra-chave, 0,4 a 0,8s. Não em toda cena.
- **Pull-back**: puxa e revela grade, catálogo ou órbita, 0,6 a 1,0s. Precisa responder: tinha mais do que parecia.
- **Pan**: acompanha o elemento até o centro, 0,35 a 0,6s, direção com continuidade, sem ping-pong.
- **Parada de logos**: uma por vez no centro com a própria cor de luz, próxima como fantasma desfocado atrás. Logo de terceiro só com asset e contexto real.
- **Ghost overlap**: anterior maior, desfocado e fraco atrás do novo, sai em 0,3 a 0,5s.
- **Tilt diagonal**: plano de cor vira chão da frase, palavra assenta legível. Não incline texto pequeno.
- **Perspectiva que assenta**: começa inclinado em 3D leve, termina frontal, 0,4 a 0,7s.
- **Órbita de escolha**: cards ao redor da frase parada, 1,5 a 2,5s lentos.
- **Ícone que viaja**: símbolo grande encolhe e vira ícone ao lado da frase.
- **Botão clicável**: clique muda o estado, flip de 0,35 a 0,5s. Cursor sem acontecer nada é enfeite.
- **Speed lines**: uma vez só, na marca ou no fechamento.
- **Hold respirando**: câmera parada, glow pulsando leve, 1,0 a 2,0s para pergunta final ou tese.

Ordem que funciona: escuro com frase pequena, impacto, número gigante, logo frontal, pull-back revelando opções, diagonal de benefício, pills do jeito simples, check virando prova, órbita de escolha, botão provando liberdade, logo com slogan, hold na pergunta, assinatura como carimbo.
