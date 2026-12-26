# Encaixe de texto por quantidade de letras

Sistema pra escolher peça da biblioteca pelo tamanho do trecho do
roteiro, medido dos exports originais das peças 01 a 31. Meta: pelo
menos 70% dos textos encaixando direto, o resto com compensação
de escala, e nenhum texto estourando por cima do outro.

## A conta

Pra cada lugar de texto da peça, comparar:

- **letras do original**: letras e números do content original,
  sem espaço e sem pontuação
- **letras do roteiro**: mesma conta no trecho que vai entrar
- **razão** = letras do roteiro ÷ letras do original

| Razão | Decisão |
| ---: | --- |
| 0,65 a 1,15 | Encaixa direto, não mexer |
| 1,15 a 1,40 | Só com compensação: scale nova = scale original ÷ razão, aplicada em todos os kf de scale da camada |
| acima de 1,40 | Não encaixa: dividir a frase em duas cenas, trocar de peça ou encurtar o texto da tela |
| abaixo de 0,65 | Fica pequeno: subir a scale até 1,35x ou aceitar estreito; em pill, ajustar a largura do roundrect junto |

Regras junto da conta:

- Palavras também contam: forte, pill e logo aceitam no máximo
  1 palavra a mais que o original. Apoio aceita 2 a mais.
- Lugar forte, pill, logo e número nunca recebem frase longa.
  Frase longa vai pra apoio, ou a cena divide em duas.
- Slot com size 40 ou mais é display: cabe pouca letra mesmo
  com wrapWidth grande. Comparar letras, não só palavras.
- A narração pode falar mais que a tela mostra. Encurtar o
  texto da tela é válido, estourar não é.
- Antes de montar, montar a tabelinha: trecho, peça, lugar,
  letras original, letras novo, razão, decisão. Só montar
  depois dela fechar.
- **Slot de logo ou imagem virando texto também tem conta.**
  Logo PNG não tem letras no original, então usar a capacidade
  de logo de texto das peças 04 e 23: 4 letras. Nome com 5 ou
  6 letras só entra reduzindo a scale até a palavra caber
  inteira numa linha, com wrapWidth maior que a largura dela.
  Acima de 6 letras, trocar de peça ou usar a logo de verdade.
- **Palavra forte e logo nunca quebram de linha**, nem pelo
  acento. ANOTAÍ quebrado em ANOTA / Í reprova na hora: ou
  reduz a scale, ou alarga o wrapWidth, ou troca a peça.
  Conferir a largura da palavra renderizada, não só a
  quantidade de letras, porque letra larga e acento ocupam
  mais espaço que a conta prevê.

## Capacidade medida das peças

Letras sem espaço do original, por lugar, medidas do XML das peças
01 a 31. Medição completa com size, scale e wrapWidth nos
arquivos de lote do encaixe. Largura real da linha, quebra de
linha e frame de pouso das peças 24 a 31 ainda não foram
conferidos renderizando no app.

- **01** forte 15
- **02** apoio 17, forte 18
- **03** passo 1 apoio 21, passo 2 forte 17
- **04** logo 4, benefício 16, apoio 21
- **05** categorias 14, 20, 15, 16, 8, duplicadas em eco
- **06** vetor, não edita
- **07** frase longa 44, quebra em linhas; logo é PNG, se virar texto vale a conta de logo de 4 letras
- **08** apoio 21, forte 14, pills 7, 5, 9
- **09** apoio 11, forte 10
- **10** vetor, contador 3, apoios 18 e 30
- **11** 1 palavra partida 6 + 7
- **12** vetor, não edita
- **13** forte 10, pill 5 duplicada
- **14** fantasma 10 + 9, legenda 22
- **15** apoio 9, forte métrica 4
- **16** apoio 27, resto vetor ou parcial
- **17** vetor, não edita
- **18** forte 9 + 9, apoio 7
- **19** chamada 11, pill 13
- **20** apoio 18, palavra-chave 7
- **21** número 1, apoios 14 e 13
- **22** forte 11, forte roxo 12
- **23** logo 4, slogan 13
- **24** apoio 20, forte 13
- **25** apoio 46, card_titulo 14, card_hora 5, card_corpo 33 (card duplicado); mídia fora do repo
- **26** apoio 21, forte 24, pills 19, 9, 9
- **27** forte_ato1 9, apoio_ato2 9, forte_ato2 7 duplicada, forte_ato3 13 triplicada
- **28** titulo_ato1 8 duplicada, apoio_ato1 3, forte_ato1 11, card_titulo 11, card_data 12, card_pill 14, faixa_ato3 6, forte_ato3 2 + 4 (size 80), forte_ato4 10; mídia bloqueada
- **29** apoio_ato1 4, forte_ato1 11, eco_ato1 5 duplicada, forte_ato2 12, apoio_ato2 12 triplicada, forte_ato2_b 7; mídia bloqueada
- **30** apoio 17, forte 13; mídia bloqueada
- **31** apoio 10, forte 10; mídia bloqueada, uso_automatico false

## Exemplo do erro que criou o sistema

NUVA cena das pastas na peça 03: passo 1 original 21 letras
recebeu 30, razão 1,43. Passo 2 original 17 recebeu 37, razão
2,18. Resultado: texto grande por cima do pequeno. Correção
pelo sistema: dividir em duas cenas da mesma peça, passo 1
"Centralize tudo" 14 e passo 2 "pastas organizadas" 17, depois
passo 1 "Compartilhe por link" 19 e passo 2 "controle quem
acessa" 19. Razões entre 0,67 e 1,12, tudo encaixa direto.
