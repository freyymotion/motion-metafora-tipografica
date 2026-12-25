# Montagem do texto de cada parte

> Referências de texto passadas pelo usuário, mais a animação que ele descreveu. Não copiar frase nem layout de nenhuma imagem. O que fica é o sistema de montar cada parte.

## Como o bloco se monta

- **Bloco centrado, linhas encaixadas**: o conjunto mora no centro da tela, com respiro vertical enorme. Dentro do bloco as linhas podem alinhar à esquerda, o que centra é o conjunto.
- **Dois níveis sempre**: apoio pequeno e neutro, cinza ou branco apagado, e palavra-chave grande na cor de acento ou em branco forte. Nunca a frase inteira no mesmo tamanho e cor.
- **Apoio preenche o buraco**: pode ir em cima da palavra grande, na mesma linha com a base levantada, ou alinhado à direita sobre a linha principal. Ele se encaixa no espaço que a palavra grande deixa.
- **Larguras casadas**: as linhas terminam perto uma da outra, formando um retângulo imaginário. Leading apertado, linhas levemente sobrepostas, descida de uma letra cruzando a linha de baixo faz parte do encaixe.
- **Largura pode ser grande, altura é contida**: palavra longa pode ocupar boa parte da largura dentro da safe zone, porque o bloco é baixo e o respiro vertical segura a cena. O erro é bloco alto e cheio, não palavra larga e baixa.
- **Um acento gráfico colado na palavra**: seta curva, underline riscado, arco pequeno, ponto, hashtag ou símbolo nas pontas, interrogação gigante virando herói. Acento encostado no fim ou no começo da palavra, nunca solto no canto.
- **Pill etiqueta completa a frase**: complemento curto dentro de pill ao lado da segunda linha, ou a pill vira a própria linha principal quando é botão ou benefício.
- **Ícone pequeno no fim da palavra**: prédio, documento, símbolo do pagamento, tamanho proporcional à palavra, levemente inclinado às vezes. Ícone acompanha, não vira cena.
- **Ghost atrás deslocado**: símbolo ou palavra grande desfocada, opacidade baixa, atrás e para um lado do bloco, na cor da cena. Círculo fino gigante cortado pelas bordas também funciona como moldura de fundo.
- **Cor simples**: fundo sólido, texto neutro e uma cor de acento só na palavra-chave e no acento gráfico.
- **Lista embaixo do título**: cards empilhados com bolinhas de timeline do lado, item ativo aceso e os outros apagados.

## Animação de cada parte, regra do usuário

### Fade em tudo, suave e um pouquinho rápido

- Toda parte que aparece e vai embora tem fade in e fade out. Sem exceção.
- Fade in de 0,18 a 0,28s, fade out de 0,15 a 0,22s. Suave, quase sutil, um pouquinho rápido.
- Fade nunca anda sozinho: acompanha pop, deslize curto ou escala leve. Fade puro sem movimento achata a cena.
- Saída de uma parte e entrada da próxima se sobrepõem de 0,12 a 0,20s. É o crossfade curto que dá fluidez e ritmo sem perder a batida. Nada de tela vazia entre partes.

### Pop simples, curto e meio longo

- **Pop curto**, 0,25 a 0,35s: escala de 0,92 para 1,03 e assenta em 1. Para pill, bolinha, ícone, ponto e acento pequeno.
- **Pop meio longo**, 0,45 a 0,65s: escala de 0,90 para 1,02 e assenta em 1, com cauda suave. Para palavra principal e bloco inteiro.
- Pop é suave, sem bounce de gelatina e sem passar muito do tamanho final.

### Seta, underline e arco desenham

- Seta animada sempre: o traço desenha seguindo a direção dela, de 0,35 a 0,55s, e a ponta aparece com pop curto no fim.
- Underline risca da esquerda para a direita, de 0,30 a 0,45s, como mão riscando.
- Arco pequeno sobre a letra desenha igual, mais rápido.
- Acento gráfico entra depois da palavra, nunca antes. Primeiro lê, depois risca.

### Dedo de clique clica de verdade

- Dedo entra com deslize curto e fade, encosta no botão ou no fim da palavra.
- Aperta junto com o botão: os dois encolhem leve, cerca de 0,92, por 0,08 a 0,12s, e soltam com pop curto.
- Um anel ou ponto expande e some em fade no ponto do clique.
- Um clique por cena. Repetir só em CTA, e no máximo duas vezes.

### Bolinhas têm vida

- Bolinha entra com pop curto, em cascata de 0,06 a 0,10s entre uma e outra.
- Linha da timeline desenha ligando as bolinhas.
- Bolinha ativa acende na cor e pulsa leve. Inativa fica apagada.
- Bolinha decorativa de fundo também anima, pop ou fade com deriva leve, colada ao movimento da cena. Bolinha parada e morta não entra.

## Ordem de entrada de uma parte

1. Apoio pequeno, fade com deslize curto.
2. Palavra-chave, pop meio longo com fade.
3. Acento gráfico desenhando ou com pop curto.
4. Pill, ícone ou dedo por último, pop curto ou clique.
5. Ghost e círculo de fundo entram junto com o bloco, fade mais lento, colados ao movimento.

Saída é o conjunto indo embora em fade out rápido, já com a próxima parte entrando por cima no overlap.
