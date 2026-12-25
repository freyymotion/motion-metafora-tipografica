# Roteiros de teste fixos

> Rodar versão nova contra a anterior nos mesmos roteiros. Melhorou se a nota da rubrica sobe e o número de correções do usuário cai.

## Como rodar

1. Comece cada teste em conversa limpa, sem contexto da criação da skill.
2. Rode com a skill nova e com a anterior, mesmo roteiro, sem mudar mais nada.
3. Pontue pela rubrica com evidência.
4. Anote cada correção pedida pelo usuário, palavra por palavra.
5. Correção repetida vira regra geral na skill. Correção única de gosto fica no exemplo.
6. Se a nota travar mesmo adicionando regra, teste remover uma instrução.

## Teste 1: arquivo e organização

Roteiro: "Seus arquivos estão espalhados por todo lado. Com a NUVA, tudo fica organizado em um só lugar. Encontre, compartilhe e trabalhe de qualquer dispositivo. NUVA. Seus arquivos, sem bagunça."

Esperado: metáfora bagunça para organização, pills em cascata, fantasma desfocado e colado, assinatura com callback. Referência em `examples/nuva.md`.

## Teste 2: busca e caminho

Roteiro: "Quando bate a dúvida, uma busca pode abrir um caminho. Com o Achei, você encontra respostas, ideias e soluções para o seu dia. Achei. Sua próxima resposta começa aqui."

Esperado: dúvida com símbolo, busca desenhando caminho, logo como virada, três benefícios sem caixa em volta, assinatura com aqui em acento. Referência em `examples/achei.md`.

## Teste 3: preço e número, caso difícil

Roteiro fictício só para teste, não é oferta real: "Você ainda paga caro para organizar sua agenda no caderno? Com o AgendaSimples, seus horários ficam num lugar só. De 49 por 19 no primeiro mês. Comece hoje e pare de perder horário."

Esperado: dor com símbolo, número com palco próprio sem inventar além do roteiro, preço antigo e novo legíveis, CTA com callback do horário perdido. Se não houver asset, fallback tipográfico marcado.

## Teste de gatilho

Deve usar a skill:

- "Monta o motion desse roteiro"
- Áudio de locução com pedido de cenas e timing
- Print de referência com pedido de storyboard animado

Não deve usar a skill:

- "Escreve um roteiro de anúncio para mim"
- "Coloca SFX e trilha nesse vídeo"
- "Faz legenda karaokê palavra por palavra"
- "Edita esse vídeo com meu rosto falando"
