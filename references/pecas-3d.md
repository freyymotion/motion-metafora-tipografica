# Peças 3D

Modelos 3D e projetos do AbsentMotion/Alight Motion que o usuário testa no app.
Fonte: nota `cll-notebook-nota-github.md` do pacote enviado pelo usuário.

## Catálogo

| Id | Peça | Modelo | Projeto | Status |
|---|---|---|---|---|
| 3D-01 | Celular arco | `assets/3d/celular-v14.glb` | `pecas-3d/peca-3d-01-celular-arco-v14.absproj` | **Oficial** (v14, testado e aprovado no app) |
| 3D-02 | Notebook círculo | `assets/3d/notebook-v2.glb` | `pecas-3d/peca-3d-02-notebook-circulo-v2.absproj` | **Candidato** (v2, ainda falta testar no app: frente, lado e giro) |

As cenas de teste (`celular-v14-teste.absproj` e `notebook-v2-teste.absproj`) não foram subidas.

## Regra aprendida

Vale para celular, e o usuário aplica a mesma receita na sacola e no notebook antes de animar.

1. **Pouca peça.** Corpo e moldura numa mesh só, tela como um plano único separado. Celular: 2 meshes. Notebook: 3 meshes (corpo com base e tampa juntos, tela, teclado).
2. **Nada de detalhe no verso** (câmera etc.): o app vaza o verso pra frente e trinca ou queima a tela.
3. **Tela é um plano único**, com a textura inteira, sem recorte em pedaços.
4. **A lateral do corpo tem que encostar na moldura**: frente da lateral no mesmo z da moldura. Se parar antes, de lado aparece um vão ou fio branco entre tela e corpo.
5. **Fundo do corpo fechado, frente sem tampa**: quem cobre a borda é a moldura.

No notebook a mesma receita aparece assim: tela encostada na tampa e teclado encostado na base, com nada flutuando. O teclado é um plano único com textura.

## Medidas do celular v14

- Corpo: 1.08 x 2.32, fundo em z=-0.065, lateral vai até z=0.071.
- Moldura: z=0.071, abertura 0.94 x 2.16.
- Tela: plano 0.98 x 2.20 em z=0.068.

## Como usar

- Trocar a textura da tela pelo app ou dashboard da marca.
- O texto pode passar atrás do objeto.
- O objeto é o hero da cena.

## Pendente (da nota)

- Aplicar a mesma receita na sacola e no notebook antes de animar.
- Testar o notebook v2 no app, igual ao celular (frente, lado, giro).
