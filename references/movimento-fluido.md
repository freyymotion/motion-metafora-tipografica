# Movimento fluido

> Ler ao animar e ao revisar acabamento. Princípios adaptados da skill apple-design de Emil Kowalski, MIT, que destila palestras de design da Apple para web. Aqui só o que transfere para motion de anúncio. Gesto, drag e sheet ficam de fora.

Fonte: https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md

## Continuidade de velocidade

Cena não nasce do zero nem morre seca. A saída de uma entrega a velocidade para a entrada da próxima, sem parede de tijolo no meio.

- Se o grupo sai acelerando para cima, a próxima entra já em movimento na mesma direção.
- Reenquadra começa de onde a entrada está de verdade, não de onde ela deveria estar.
- Corte só na palavra de impacto. No resto, continuidade.

## Emenda entre cenas: o fim já é a próxima transição

Correção direta do usuário: fluidez e impacto faltam principalmente na conexão de cada parte que termina. As transições de câmera precisam se conectar, um pouco mais rápidas e fluidas, sem a cena assentar, parar morta e só depois sair.

- **Câmera única atravessando a emenda**: push, pan ou pull começa no fim da cena atual e continua na próxima. Não são duas transições, é um movimento só com troca de conteúdo dentro dele.
- **Overlap obrigatório**: a próxima cena começa a entrar 0,12 a 0,25s antes de a anterior terminar de sair. Nunca espera a tela esvaziar para a próxima nascer.
- **Velocidade nunca zera na emenda**: leitura acontece com a cauda ainda deslizando devagar, e esse deslize já vira a saída. Parada total só em hold final, logo ou pergunta.
- **Elemento ponte**: uma palavra, pill, logo, símbolo ou o fantasma atravessa a emenda e vira âncora da cena seguinte. O olho segue ele e não percebe troca de cena.
- **Vetor consistente**: se a câmera empurra para cima ou para a esquerda no fim, a próxima nasce desse mesmo vetor, já em movimento. Direção nova sem motivo na emenda quebra a conexão.
- **Mais rápido cortando espera, não leitura**: entrada entrega 80% do caminho em 0,15 a 0,22s, saída em 0,25 a 0,45s, stagger mais curto. A leitura mínima continua respeitada porque a cauda deslizando conta como leitura.
- **Impacto na palavra-chave**: aceleração curta com escala e blur de movimento no grupo, assenta nítido na palavra, cauda continua. Impacto não é bounce em tudo.

Teste da emenda: pause em qualquer quadro da troca. Se dá para apontar onde uma cena acabou e a outra começou porque houve parada, falhou. O certo é parecer um movimento só.

## Mesmo caminho de entrada e saída

Se entrou da esquerda, sai para a esquerda ou continua para a direita com motivo claro. Entrar de um lado e sumir por outro sem lógica desconecta a cena.

- Origem ancorada: card nasce do botão, logo nasce do símbolo, pill nasce da frase que chamou ela.
- Escala cresce a partir da origem certa, não sempre do centro.

## Bounce só com momentum

Elástico e overshoot só quando o movimento anterior empurrou: flick, throw, impacto, pop de confirmação.

- Menu, frase e cena que só apareceram assentam sem quicar.
- Padrão é assentamento limpo sem overshoot. Bounce é tempero de impacto, não assinatura de tudo.

## Materializar, não só aparecer

Superfície de vidro, card e fantasma entram com blur e escala juntos, como material chegando. Fade puro de opacidade parece fantasma de PowerPoint.

- Fantasma entra desfocando e crescendo junto com o grupo, colado.
- Card importante materializa. Card de apoio só recua.

## Trajetória avisa o destino

O meio do movimento aponta para onde a cena vai. Se vai virar grade, já abre. Se vai virar botão, já encolhe para o canto do botão. Nada de interpolar cego.

## Tipografia por tamanho

Tracking muda com o tamanho: palavra gigante aperta o espaçamento, texto pequeno abre um pouco para ler. Um valor fixo para tudo está errado em algum lugar.

- Título grande: entrelinha apertada e tracking negativo leve.
- Apoio pequeno: entrelinha solta e tracking perto de zero ou positivo leve.
- Hierarquia é tamanho, peso e entrelinha juntos, não tamanho sozinho.

## Simplicidade não é minimalismo

Tirar tudo e deixar limpinho não é simples, é vazio. Simples é o importante óbvio: hierarquia, ordem e contraste guiando o olho. Às vezes adicionar contexto simplifica.

- Cena limpa demais sem foco forte é minimalismo, não simplicidade.
- Cada elemento ganha o lugar ou sai. Mas foco fraco também sai do caminho: reforça ele.

## Revisão em câmera lenta

Acabamento se confere devagar: rode a prévia em câmera lenta ou quadro a quadro e procure salto de velocidade, origem errada, bounce sem motivo e fantasma descolando. Em velocidade normal isso some, no sentimento fica.
