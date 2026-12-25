# Método peças-cópia: motion automático editável

Descoberto testando a NUVA com as peças reais do usuário.
A diferença que importa: **copiar o bloco**, não imitar olhando.

## A fórmula

1. **Direção primeiro**: ler roteiro/áudio, marcar função e energia
   de cada trecho (gancho, dor, promessa, lista, CTA, fechamento),
   decidir ritmo lento/rápido e sentido. Peça não entra só porque
   encaixa no tempo, tem que fazer sentido na frase.
2. **Escolher peças pela função** no catálogo
   `references/pecas-xml.md`, respeitando energia e limite de
   velocidade de cada ficha.
3. **Copiar o `<embedScene>` inteiro** do export original da peça:
   grupo, máscara, nulo, keyframe, easing e efeito verbatim.
   Não reescrever animação parecida.
4. **Trocar só o editável**: texto (`<content>` e `label`),
   cor (mapear a paleta da peça pra paleta da marca) e o
   `startTime`/`endTime` externo da peça na timeline.
   Tempos internos são relativos, não mudam.
5. **Prefixar ids**: todo `id` e `parent` numérico ganha um dígito
   da peça na frente pra não colidir na montagem.
6. **Ajustes de montagem permitidos**:
   - escala/localização externa do embedScene se o canvas da peça
     difere do canvas final (ex: 1440x2560 pra 1080x1920, fator 0,75).
     Conferir o canvas de cada peça antes de montar e aplicar o
     fator nos dois juntos, location E scale externa. Só location
     sem scale deixa o bloco 1,33x grande e vazando da tela, foi
     o erro que cortou o gancho e as pills no teste ANOTAÍ.
     Anotar o fator usado em cada cena na entrega;
   - retângulo de fundo quando a cor de fundo morava na cena raiz
     do export (ex: peça 09 branca);
   - overlap de 70 a 100ms entre peças pra saída de uma virar
     entrada da próxima, sem parada morta.
7. **Limites conhecidos**:
   - peça com mídia PNG (ícone, logo) depende do arquivo existir
     no aparelho; testar importação antes de confiar;
   - palavra em vetor não é editável: ou usa a palavra original
     como transição, ou troca por texto com o mesmo elástico,
     sabendo que aí já é adaptação, não cópia;
   - texto novo muito mais longo que o original estoura a peça:
     encurtar o texto ou escolher outra peça, não deformar a peça.
8. **Conferir o frame de pouso de cada cena**, no maior frame
   dela, antes de entregar. Conta de letras fechando não basta,
   o frame tem que encaixar no olho. Reprova e corrige se:
   - elemento cortado ou encostado na borda da tela no pouso,
     pill, texto ou botão saindo da safe zone;
   - palavra nascendo ou parando cortada pela metade fora do
     centro, revelação comendo letra;
   - logo ou palavra forte pequena demais no pouso, perdida
     no vazio, longe do apoio ou do slogan;
   - composição torta: peso todo de um lado, buraco vazio no
     meio, elementos espalhados sem relação entre si;
   - texto de apoio longe demais do herói da cena;
   - correção que encolheu o herói da cena a ponto dele virar
     fundo tímido atrás do apoio. Caber não basta, tem que
     continuar protagonista.
   Correção é reposicionar ou reescalar o bloco externo da
   peça, ou trocar a peça. Não deformar o movimento interno.
9. **Validar importando** no AbsentMotion e comparando com a peça
   original: movimento tem que estar igual, só texto/cor mudam.

## Por que funciona

- O movimento já nasceu bom na mão do usuário, a IA só dirige
  e monta, não inventa easing.
- Sai editável de verdade: camada, texto e cor abertos no editor.
- Cada peça nova que o usuário exporta vira repertório permanente:
  quanto maior a biblioteca por função, melhor o automático fica.

## Teste que provou

NUVA montada com as peças 01, 09, 08, 04, 02, 03 e 07 copiadas,
texto e cor trocados pra azul, 12,1s. Versão anterior imitada
olhando ficou legal, mas não igual. A copiada ficou igual.

ANOTAÍ montada com as peças 01, 04, 09, 02, 19 e 23, preto,
branco e verde, 16,1s. A conferência de frame de pouso pegou
gancho e pills cortados por fator de canvas aplicado só na
location, e fechamento com logo pequena demais. Corrigido só
reescalando e reposicionando bloco externo, sem tocar no
movimento interno. Usuário aprovou: economiza muito tempo,
sobra direção e ajuste fino, não montagem do zero.
