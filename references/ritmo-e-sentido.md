# Ritmo e sentido

As peças de `references/pecas/` são o vocabulário. Este arquivo é a
direção: como escolher peça, velocidade e transição a partir do
áudio ou do roteiro, sem só encaixar animação pronta.

## Antes de montar: plano obrigatório

Nenhum XML sai sem esta tabela preenchida:

```text
trecho | tempo | função | energia | peça | por quê
```

- **Função**: gancho, problema, descoberta, prova, benefício,
  respiro ou fechamento.
- **Energia**: 1 a 5, vinda da fala e da importância, não do gosto
  da IA.
- **Peça**: escolhida pela função. Preço falado pede peça de número
  ou prova, botão só aparece em CTA, respiro vem depois de cena
  densa.
- Se o plano não faz sentido, refaz o plano. Não gera o XML.

## Ler o áudio ou o roteiro

Com áudio:

- Transcrever com tempo por palavra.
- Marcar palavra forte: preço, número, nome do produto, prazo,
  "grátis", "agora", nome do público.
- Marcar pausa: pausa vira respiro ou hold legível.
- Medir velocidade por trecho: palavras por segundo. Trecho rápido
  pede peça de energia alta ou a mesma peça acelerada dentro do
  limite dela. Trecho lento pede hold maior, não peça nova.

Só com roteiro:

- Vírgula é pausa curta, ponto é respiro, pergunta segura um pouco,
  número e caixa alta são ênfase.
- Estimar tempo de leitura e marcar como estimado.

## Ajustar velocidade sem deformar a peça

Cada peça do catálogo declara duração base, até onde acelera e até
onde desacelera. Dentro do limite:

- **Acelerar**: encurtar entrada, stagger e hold. Curva de easing
  continua a mesma, só a duração muda.
- **Desacelerar**: esticar o miolo legível da peça, não a entrada
  nem a saída. Entrada lenta demais parece erro, saída lenta demais
  mata a emenda.
- **Hold não é congelar**: manter deriva, aproximação ou flutuação
  leve que a peça já tem.
- **Palavra forte manda no pouso**: a animação começa 80 a 150ms
  antes da palavra e assenta nela. Pop de preço pousa na palavra do
  preço.
- Fora do limite da peça, trocar de peça ou quebrar o trecho em
  duas cenas. Nunca esticar uma peça de 0,8s para 3s.

## Transição com sentido

- A direção de saída da peça anterior manda na entrada da próxima:
  saiu subindo, a próxima entra de baixo viajando para cima ou
  nasce no centro enquanto a anterior desfoca.
- Urgência pede corte seco ou saída acelerando. Confiança e
  fechamento pedem blur e fade. Lista pede direção lateral
  repetida. Descoberta pede zoom ou foco saindo do blur.
- Overlap curto entre peças, sem texto antigo forte por cima do
  novo e sem parada morta.
- Variar direção ao longo do vídeo. Para cima é recurso de uma
  peça, não padrão de todas.

## Travas de sentido

- Número aparece quando a fala diz o número.
- Botão e CTA só no fechamento ou na chamada explícita.
- Respiro depois de informação densa, nunca no meio de uma frase.
- Cena importante segura legível mesmo em vídeo rápido. Cena de
  passagem atravessa rápido mesmo em vídeo lento. O contraste é o
  ritmo.
- Repetir peça é permitido com texto e cor novos. Trocar de peça
  só para variar, sem função nova, é encaixe sem sentido.
