#!/usr/bin/env python3
"""Monta um XML final do AbsentMotion copiando peças de references/pecas/.

Uso:
    python3 scripts/montar.py exemplos/plano.json saida.xml [--relatorio rel.json]

O montador não cria animação. Ele copia os blocos de cada peça do repositório e muda só:
texto, cor, escala (compensação de texto e fator de canvas), posição externa (fator de
canvas), tempo externo (início e fim de cada peça) e ids. Nada de marca escrita aqui:
tudo vem do plano.

Plano (JSON):
{
  "marca": "NOME",                      # só vai para título e bookmarks
  "canvas": {"largura": 1080, "altura": 1920, "fps": 30, "fundo": "#FFFFFF"},
  "cor_destaque": "#E10600",            # vale como "$destaque" nos mapas de cor
  "overlap_ms": 80,
  "tema": ["agenda"],                   # libera peças marcadas com so_se_tema
  "cenas": [{
    "peca": "09",                       # id do catálogo (references/pecas.json)
    "textos": ["...", "..."],           # um texto por texto original DISTINTO, na ordem
                                        # de aparição. Cópias iguais recebem o mesmo texto.
    "cores": {"#FFEAB902": "$destaque", # troca global de cor dentro da peça
              "@texto_padrao": "#000000"},   # cor dos textos que não têm cor própria
    "cores_slot": {"0": "#000000"},     # cor de um slot pelo índice (ordem do XML)
    "cores_camada": {"seta": "#000000"},# cor de todas as cores de uma camada pelo rótulo
    "forcar": false                     # libera peça com uso_automatico=false
  }]
}
Tokens de cor: "$destaque" e "$fundo". Cores aceitam #RRGGBB ou #AARRGGBB.

Contraste: cada cor de texto, forma e linha é medida contra o que está atrás (a última forma
sólida com tamanho desenhada antes na mesma cena, senão o fundo do canvas). Abaixo de 3:1
(texto grande, forma, linha) ou 4.5:1 (texto abaixo de 24px) sai AVISO CONTRASTE com sugestão
de tom que mantém a cor. É estimativa por ordem de camadas, sem geometria: confirmar no app.

Saída: código 0 se não houver ERRO. AVISO não barra.
"""
import argparse
import copy
import json
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

RAIZ = Path(__file__).resolve().parent.parent
HEX8 = re.compile(r"#[0-9A-Fa-f]{8}")
PAPEIS_FORTES = ("forte", "logo", "palavra_chave", "metrica", "contador")
MIN_OK, MAX_OK, MAX_COMP = 0.65, 1.15, 1.40
# Exceção de slot curto (ex.: logo "LOGO"): original com até 5 letras e texto
# novo com até 8 aceita razão até 2,00 com aviso, compensando na escala.
MAX_COMP_CURTO, MAX_ORIG_CURTO, MAX_NOVO_CURTO = 2.00, 5, 8
LIMIAR_POUSO_PX = 20


def letras(s):
    return sum(c.isalnum() for c in (s or ""))


def palavras(s):
    return len((s or "").split())


class Rel:
    def __init__(self):
        self.erros, self.avisos, self.contraste = [], [], []

    def erro(self, msg):
        self.erros.append(msg)

    def aviso(self, msg):
        self.avisos.append(msg)


def cor(c, plano):
    """Normaliza para #AARRGGBB maiúsculo, resolvendo tokens."""
    if c == "$destaque":
        c = plano["cor_destaque"]
    elif c == "$fundo":
        c = plano["canvas"]["fundo"]
    c = c.strip()
    if re.fullmatch(r"#[0-9A-Fa-f]{6}", c):
        c = "#FF" + c[1:]
    if not HEX8.fullmatch(c):
        raise ValueError(f"cor inválida: {c}")
    return c.upper()


def nums(v):
    return [float(x) for x in v.split(",")]


def fmt(vs):
    return ",".join(f"{x:.6f}" for x in vs)


def tocar_transform(el, prop, f_xy):
    """Aplica f_xy(lista_de_floats)->lista na propriedade da transform (valor e keyframes)."""
    for tr in el.findall("transform"):
        for p in tr.findall(prop):
            if p.get("value"):
                p.set("value", fmt(f_xy(nums(p.get("value")))))
            for kf in p.findall("kf"):
                kf.set("v", fmt(f_xy(nums(kf.get("v")))))


def fator_canvas(el, f):
    if abs(f - 1) < 1e-9:
        return
    tocar_transform(el, "location", lambda v: [v[0] * f, v[1] * f] + v[2:])
    tocar_transform(el, "scale", lambda v: [x * f for x in v])


def comp_escala(el, razao):
    # Sem <scale> na transform a compensação não pegava (ex.: logo da peça 04):
    # cria a escala 1,1 (que a divisão abaixo vira 1/razao) em vez de estourar.
    for tr in el.findall("transform"):
        if tr.find("scale") is None:
            ET.SubElement(tr, "scale").set("value", fmt([1.0, 1.0]))
    tocar_transform(el, "scale", lambda v: [x / razao for x in v])


# ---------- HOLD e CORTE: duração de uma cena interna (embedScene) ----------
def _duracao_original(el):
    for a in ("outTime", "endTime"):
        if el.get(a) is not None:
            return int(el.get(a))
    sc = el.find("scene")
    return int(sc.get("totalTime")) if sc is not None else None


def _trocar_tempos(el, original, alvo):
    """totalTime/endTime/outTime iguais à duração original viram o alvo, recursivo."""
    for e in el.iter():
        if e.tag == "embedScene":
            for a in ("endTime", "outTime"):
                if e.get(a) is not None and int(e.get(a)) == original:
                    e.set(a, str(alvo))
        elif e.tag == "scene" and e.get("totalTime") is not None and int(e.get("totalTime")) == original:
            e.set("totalTime", str(alvo))


def _bezier(e, u):
    """Progresso eased para u em [0,1]. Só 'cubicBezier x1 y1 x2 y2'; qualquer outro easing = linear."""
    if not e or not e.startswith("cubicBezier"):
        return u
    x1, y1, x2, y2 = (float(x) for x in e.split()[1:5])

    def B(a, b, s):
        return 3 * a * s * (1 - s) ** 2 + 3 * b * s * s * (1 - s) + s ** 3
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        if B(x1, x2, m) < u:
            lo = m
        else:
            hi = m
    return B(y1, y2, (lo + hi) / 2)


def _bezier_partes(e, u):
    """Trechos [0,u] e [u,1] de um cubicBezier, renormalizados para [0,1] (de Casteljau).
    Retorna (easing_esq, easing_dir)."""
    x1, y1, x2, y2 = (float(x) for x in e.split()[1:5])

    def X(a, b, s_):
        return 3 * a * s_ * (1 - s_) ** 2 + 3 * b * s_ * s_ * (1 - s_) + s_ ** 3
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        if X(x1, x2, m) < u:
            lo = m
        else:
            hi = m
    t = (lo + hi) / 2
    P = [(0.0, 0.0), (x1, y1), (x2, y2), (1.0, 1.0)]
    L = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    q1 = L(P[0], P[1]); m1 = L(P[1], P[2]); m2 = L(P[2], P[3])
    q2 = L(q1, m1); r = L(m1, m2); pt = L(q2, r)
    esq = "cubicBezier %s %s %s %s" % tuple(f"{v:.8g}" for v in (q1[0] / pt[0], q1[1] / pt[1], q2[0] / pt[0], q2[1] / pt[1]))
    dx, dy = 1.0 - pt[0], 1.0 - pt[1]
    dir_ = "cubicBezier %s %s %s %s" % tuple(f"{v:.8g}" for v in ((r[0] - pt[0]) / dx, (r[1] - pt[1]) / dy,
                                                                  (m2[0] - pt[0]) / dx, (m2[1] - pt[1]) / dy))
    return esq, dir_


def _bezier_esq(e, u):
    """Trecho [0,u] de um cubicBezier, renormalizado para [0,1] (de Casteljau). Retorna a string do easing."""
    return _bezier_partes(e, u)[0]


def _interp(v0, v1, p):
    if v0.startswith("#"):
        out = "#"
        for i in range(1, 9, 2):
            a, b = int(v0[i:i + 2], 16), int(v1[i:i + 2], 16)
            out += f"{round(a + (b - a) * p):02X}"
        return out
    return fmt([a + (b - a) * p for a, b in zip(nums(v0), nums(v1))])


def _remapear(el, fator):
    for k in el.iter("kf"):
        k.set("t", f"{float(k.get('t')) * fator:.6f}")


CURVA_SAIDA = "cubicBezier 0.72528666 0.0 1.0 0.25561208"  # curva de saída do usuário, valor exato


def _canais(v):
    if v.startswith("#"):
        return [int(v[i:i + 2], 16) for i in range(1, 9, 2)]
    return nums(v)


def _overshoot(easing):
    """Easing com volta/overshoot: não-cubic (elastic etc.) ou cubic com y fora de [0,1]."""
    if not easing:
        return False
    if not easing.startswith("cubicBezier"):
        return True
    try:
        y1, y2 = float(easing.split()[2]), float(easing.split()[4])
    except (IndexError, ValueError):
        return True
    return y1 < 0 or y1 > 1 or y2 < 0 or y2 > 1


def _saida_simples(tempos, valores, easings, limiar_ms):
    """Índice do kf onde começa a saída simples, ou None.

    Saída simples: cadeia final de movimento monotônico (sem volta) que começa
    em/after `limiar_ms` (pouso) e sem easing com overshoot. Volta ou overshoot
    depois do limiar devolve None: a saída mantém os keyframes originais."""
    mov = [i for i in range(len(tempos) - 1) if _canais(valores[i]) != _canais(valores[i + 1])]
    if not mov:
        return None
    ultimo = mov[-1]
    if tempos[ultimo] < limiar_ms - 1:
        return None
    inicio = ultimo
    while inicio > 0:
        a, b = _canais(valores[inicio - 1]), _canais(valores[inicio])
        c = _canais(valores[inicio + 1])
        if a == b:
            break
        volta = any((b[j] - a[j]) * (c[j] - b[j]) < 0 for j in range(min(len(a), len(b), len(c))))
        if volta:
            if tempos[inicio - 1] >= limiar_ms - 1:
                return None  # volta dentro da saída: mantém os kf originais
            break
        inicio -= 1
    if tempos[inicio] < limiar_ms - 1:
        return None
    if any(_overshoot(easings[i + 1]) for i in range(inicio, ultimo + 1)):
        return None
    return inicio


def ponto_seguro(peca):
    """Instante em que o hold congela: corte_fim_ms (último momento legível antes da saída)
    quando medido, senão pouso_ms (texto já pousou). None = sem ponto seguro conhecido."""
    return peca.get("corte_fim_ms") if peca.get("corte_fim_ms") is not None else peca.get("pouso_ms")


def hold(el, alvo, original=None, ponto_ms=None, duracao_ms=None, pouso_ms=None):
    """Segura a cena interna até `alvo` ms congelando no ponto seguro, sem câmera lenta:
    kf até `ponto_ms` mantém o tempo absoluto, kf depois dele atrasa o extra (alvo - duração),
    e cada propriedade que cruza o ponto ganha um par de kf com o mesmo valor interpolado
    (no ponto e no fim do congelamento), então nada se move durante o hold e a saída
    continua depois, no ritmo original. startTime depois do ponto atrasa o extra;
    endTime/outTime/totalTime depois do ponto crescem o extra (camada que cruza o ponto
    continua viva durante o congelamento). Easing cubicBezier do trecho cortado é subdividido
    (esquerda no kf do ponto, direita fica no kf seguinte); outro easing é copiado, e o valor
    congelado interpola linear nesses casos, como no corte.
    Propriedade ainda em movimento contínuo no ponto seguro não congela no meio:
    entrada com cauda longa termina de entrar durante o hold, no ritmo original
    (kf mantêm o tempo absoluto), e drift contínuo de nulo (location/scale/rotation
    de nullobj) segue se mexendo durante o hold (kf depois do ponto atrasam o extra,
    sem par congelado). Par congelado só em propriedade já parada no ponto.
    Saída simples (cadeia final monotônica a partir do pouso, sem volta nem overshoot)
    congela antes de o movimento de saída começar, nunca no meio dele: a saída atrasada
    simplifica para 2 kf (valor parado e valor final original) com CURVA_SAIDA,
    preservando a duração original da saída e terminando no fim da cena. Saída com
    volta ou overshoot mantém os kf originais, congelando no ponto como antes.
    O tempo de um kf é relativo à camada (startTime..endTime dela), não à cena.
    Sem `ponto_ms`, volta ao esticamento proporcional antigo: t_novo = t * (original / alvo)."""
    original = original or _duracao_original(el)
    alvo = int(alvo)
    if ponto_ms is None:
        _trocar_tempos(el, original, alvo)
        _remapear(el, original / alvo)
        return el
    dur = int(duracao_ms or original)
    extra = alvo - dur
    limiar_saida = pouso_ms if pouso_ms is not None else ponto_ms
    pais = {c: p for p in el.iter() for c in p}

    def camada(prop):
        e = prop
        while e is not None and not (e.get("startTime") is not None and e.get("endTime") is not None):
            e = pais.get(e)
        if e is None:
            return 0, dur, None
        return int(e.get("startTime")), int(e.get("endTime")), e

    # planeja cada track em tempo absoluto antes de mexer nos tempos das camadas
    planos = []
    for prop in [p for p in el.iter() if p.find("kf") is not None]:
        ini, fim, layer = camada(prop)
        kfs = sorted(prop.findall("kf"), key=lambda k: float(k.get("t")))
        tempos = [ini + float(k.get("t")) * (fim - ini) for k in kfs]
        valores = [k.get("v") for k in kfs]
        easings = [k.get("e") for k in kfs]
        saida = _saida_simples(tempos, valores, easings, limiar_saida)
        if saida is not None and tempos[-1] - tempos[saida] < alvo:
            dur_saida = tempos[-1] - tempos[saida]
            novos = [(tempos[i], valores[i], easings[i]) for i in range(saida)]
            if novos:
                novos.append((tempos[saida], valores[saida], None))  # âncora do congelamento
            novos.append((alvo - dur_saida, valores[saida], None))
            novos.append((alvo, valores[-1], CURVA_SAIDA))
            planos.append((prop, ini, fim, novos))
            continue
        novos = []
        antes = [i for i, t in enumerate(tempos) if t <= ponto_ms + 1]
        depois = [i for i, t in enumerate(tempos) if t > ponto_ms + 1]
        # movimento contínuo cruzando o ponto: não congela no meio
        if antes and depois and _canais(valores[antes[-1]]) != _canais(valores[depois[0]]):
            drift_nulo = layer is not None and layer.tag == "nullobj" and prop.tag in ("location", "scale", "rotation")
            if drift_nulo:
                # segue se mexendo durante o hold: trecho estica até o fim, sem par
                novos = [(t if t <= ponto_ms + 1 else t + extra, v, e)
                         for t, v, e in zip(tempos, valores, easings)]
            else:
                # entrada com cauda longa: termina no ritmo original durante o hold
                novos = list(zip(tempos, valores, easings))
            planos.append((prop, ini, fim, novos))
            continue
        if antes and depois:
            a, b = antes[-1], depois[0]
            if abs(tempos[a] - ponto_ms) <= 1:
                par = [(ponto_ms + extra, valores[a], None)]
                inseridos = []
            else:
                u = (ponto_ms - tempos[a]) / (tempos[b] - tempos[a])
                v = _interp(valores[a], valores[b], _bezier(easings[b], u))
                eb = easings[b]
                if eb and eb.startswith("cubicBezier"):
                    e_esq, e_dir = _bezier_partes(eb, u)
                    easings[b] = e_dir
                else:
                    e_esq = eb
                inseridos = [(ponto_ms, v, e_esq)]
                par = [(ponto_ms + extra, v, None)]
        else:
            inseridos, par = [], []
        for i, (t, v, e) in enumerate(zip(tempos, valores, easings)):
            novos.append((t if t <= ponto_ms + 1 else t + extra, v, e))
            if inseridos and i == antes[-1]:
                novos.extend(inseridos)
                novos.extend(par)
            elif par and not inseridos and i == antes[-1]:
                novos.extend(par)
        planos.append((prop, ini, fim, novos))
    _trocar_tempos(el, original, alvo)
    for e in el.iter():
        for at in ("startTime", "endTime", "outTime"):
            if e.get(at) is not None and int(e.get(at)) > ponto_ms and int(e.get(at)) != alvo:
                novo = int(e.get(at)) + extra
                e.set(at, str(novo if at == "startTime" else min(alvo, novo)))
        if e.tag == "scene" and e.get("totalTime") is not None:
            if int(e.get("totalTime")) > ponto_ms and int(e.get("totalTime")) != alvo:
                e.set("totalTime", str(min(alvo, int(e.get("totalTime")) + extra)))
    for prop, ini, fim, novos in planos:
        # tempos novos da camada: mesma regra aplicada acima
        ini_novo = ini + extra if ini > ponto_ms else ini
        fim_novo = min(alvo, fim + extra) if fim > ponto_ms else fim
        if fim_novo <= ini_novo:
            fim_novo = ini_novo + 1
        for k in prop.findall("kf"):
            prop.remove(k)
        for t_ms, v, easing in novos:
            at = {"t": f"{min(1.0, max(0.0, (t_ms - ini_novo) / (fim_novo - ini_novo))):.6f}", "v": v}
            if easing:
                at["e"] = easing
            ET.SubElement(prop, "kf", at)
    return el
# ---------- LIMPEZA de não usados ----------
def limpar_nao_usados(el, midias_missing=()):
    """Remove do elemento (recursivo, até estabilizar): slot de texto omitido
    (content vazio), elemento desativado (enabled=false) ou invisível
    (hidden=true), forma cuja mídia está missing (não renderiza; a referência
    da própria forma à mídia não conta como uso) junto com a mídia, mídia
    missing que ninguém referencia e grupo (embedScene) que ficou vazio.
    Mantém só se for máscara (clippingMask), pai de camada usada ou
    referenciado por efeito/atributo de outra camada. Forma com mídia missing
    mantida por ser pai/referenciada vira fillType=none, sem fillImage: reaproveita
    o pai animado (id, parent, transform e filhos) sem depender do arquivo, e a
    media sai junto. Mídia de caminho local (não missing) nunca é removida aqui.
    `midias_missing`: URIs missing conhecidas fora da árvore (media da peça).
    Retorna a lista de descrições do que removeu."""
    removidos = []
    mudou = True
    while mudou:
        mudou = False
        pais = {c: p for p in el.iter() for c in p}
        missing = set(midias_missing) | {e.get("uri") for e in el.iter()
                                         if e.tag == "media" and e.get("missing") == "true"}
        uris_usadas = {v for e in el.iter() if e.tag != "media"
                       for a, v in e.attrib.items() if a in ("fillImage", "uri")}
        for e in list(el.iter()):
            if e is el or e not in pais:
                continue
            motivo = None
            if e.tag == "text" and not (e.findtext("content") or "").strip():
                motivo = "slot de texto omitido"
            elif e.tag != "media" and e.get("fillImage") in missing:
                motivo = "forma com mídia missing"
            elif e.tag == "media" and e.get("missing") == "true" and e.get("uri") not in uris_usadas:
                motivo = "mídia missing sem uso"
            elif e.get("enabled") == "false" or e.get("hidden") == "true":
                motivo = "elemento desativado/invisível"
            elif e.tag == "embedScene":
                sc = e.find("scene")
                filhos = [c for c in sc if c.tag not in ("bookmark", "media")] if sc is not None else []
                if not filhos:
                    motivo = "grupo vazio"
            if motivo is None or e.get("clippingMask") == "true":
                continue
            if e.get("id"):
                dentro = set(e.iter())
                fora = [x for x in el.iter() if x not in dentro]
                pai_usado = any(x.get("parent") == e.get("id") for x in fora)
                referenciado = any(v == e.get("id") for x in fora for a, v in x.attrib.items() if a not in ("id", "parent"))
                if pai_usado or referenciado:
                    if motivo == "forma com mídia missing":
                        e.set("fillType", "none")
                        e.attrib.pop("fillImage", None)
                        e.attrib.pop("mediaFillMode", None)
                        removidos.append(f"pai reaproveitado sem mídia: {e.tag} {e.get('label') or ''}".strip())
                        mudou = True
                        break
                    continue
            pais[e].remove(e)
            removidos.append(f"{motivo}: {e.tag} {e.get('label') or e.get('filename') or ''}".strip())
            mudou = True
            break
    return removidos

def corte(el, alvo, original=None):
    """Encurta a cena interna para `alvo` ms. Remapeia kf como no hold, remove kf com t original
    > alvo/original e, em cada propriedade que cruza o corte, insere kf em t=1.0 com o valor
    interpolado no ponto do corte (cubicBezier do kf seguinte quando existir, senão linear).
    endTime/outTime maiores que o alvo viram o alvo. O kf inserido leva o easing do trecho até o corte
    (cubicBezier subdividido; outro easing é copiado do kf seguinte). totalTime interno diferente
    da duração original não é alterado."""
    original = original or _duracao_original(el)
    tc = alvo / original
    pais = [p for p in el.iter() if p.find("kf") is not None]
    novos = []
    for prop in pais:
        kfs = sorted(prop.findall("kf"), key=lambda k: float(k.get("t")))
        antes = [k for k in kfs if float(k.get("t")) <= tc]
        depois = [k for k in kfs if float(k.get("t")) > tc]
        if antes and depois:
            a, b = antes[-1], depois[0]
            ta, tb = float(a.get("t")), float(b.get("t"))
            u = (tc - ta) / (tb - ta)
            v = _interp(a.get("v"), b.get("v"), _bezier(b.get("e"), u))
            eb = b.get("e")
            if eb and eb.startswith("cubicBezier"):
                ne = _bezier_esq(eb, u)
            else:
                ne = eb  # outro easing: copia o original
            novos.append((prop, v, ne))
        for k in depois:
            prop.remove(k)
    _trocar_tempos(el, original, int(alvo))
    for e in el.iter("embedScene"):
        for a in ("endTime", "outTime"):
            if e.get(a) is not None and int(e.get(a)) > alvo:
                e.set(a, str(int(alvo)))
    _remapear(el, original / alvo)
    for prop, v, ne in novos:
        at = {"t": "1.000000", "v": v}
        if ne:
            at["e"] = ne
        ET.SubElement(prop, "kf", at)
    return el


TOL_MODO_MS = 100
MAX_CAUDA_SEM_PONTO_MS = 700


def decidir_modo(peca, alvo_ms):
    """Decide como levar a peça até a duração-alvo. Retorna (modo, motivo).
    natural: |alvo - duracao| <= 100. hold: alvo > duracao + 100 e há ponto seguro
    (corte_fim_ms, senão pouso_ms) para congelar; sem ponto, hold só com cauda
    (alvo - duracao) de até 700ms, aceitando a caudinha vazia curta no fim.
    corte: alvo < duracao - 100 e pouso_ms <= alvo <= corte_fim_ms (os dois precisam existir).
    inviavel: qualquer outro caso, com o motivo."""
    dur = peca["duracao_ms"]
    pouso, corte = peca.get("pouso_ms"), peca.get("corte_fim_ms")
    if abs(alvo_ms - dur) <= TOL_MODO_MS:
        return "natural", f"alvo {alvo_ms}ms a até {TOL_MODO_MS}ms da duração {dur}ms"
    if alvo_ms > dur + TOL_MODO_MS:
        ponto = ponto_seguro(peca)
        if ponto is None:
            cauda = alvo_ms - dur
            if cauda <= MAX_CAUDA_SEM_PONTO_MS:
                return "hold", f"sem ponto seguro, mas cauda de {cauda}ms até {MAX_CAUDA_SEM_PONTO_MS}ms: caudinha vazia curta no fim"
            return "inviavel", f"sem ponto seguro para segurar até {alvo_ms}ms: corte_fim_ms e pouso_ms null e cauda de {cauda}ms maior que {MAX_CAUDA_SEM_PONTO_MS}ms"
        return "hold", f"alvo {alvo_ms}ms maior que a duração {dur}ms + {TOL_MODO_MS}, congela no ponto seguro {ponto}ms"
    if pouso is None:
        return "inviavel", f"pouso_ms null: sem como garantir o texto legível em {alvo_ms}ms"
    if corte is None:
        return "inviavel", f"corte_fim_ms null: sem ponto de corte conhecido para {alvo_ms}ms"
    if alvo_ms < pouso:
        return "inviavel", f"alvo {alvo_ms}ms antes do pouso {pouso}ms"
    if alvo_ms > corte:
        return "inviavel", f"alvo {alvo_ms}ms depois do corte_fim {corte}ms: o fade começa antes do fim da frase"
    return "corte", f"pouso {pouso}ms <= alvo {alvo_ms}ms <= corte_fim {corte}ms"


TOL_DESVIO_MS = 300


def planejar(cenas, pecas=None):
    """cenas: [{frase, inicio_ms, fim_ms, peca}]. Retorna (plano, erros).
    Cada item do plano: frase, inicio_ms, alvo_ms, peca, modo, duracao_usada_ms, desvio_inicio_ms
    e ponto_seguro_ms (onde o hold congela; sem ponto e cauda curta, a duração da peça,
    deixando a caudinha vazia; None fora do hold).
    natural usa a duração da peça; hold e corte usam o alvo; inviável usa o alvo só para a conta
    continuar e entra nos erros. Erros: inviável, desvio de início > 300ms, total != fim da última
    frase por mais de 300ms."""
    if pecas is None:
        manifest = json.loads((RAIZ / "references/pecas.json").read_text(encoding="utf-8"))
        pecas = {p["id"]: p for p in manifest["pecas"]}
    plano, erros, real = [], [], 0
    for c in cenas:
        pid = str(c["peca"]).zfill(2)
        alvo = c["fim_ms"] - c["inicio_ms"]
        if pid not in pecas:
            erros.append(f"{c['frase']!r}: peça {pid} não existe no catálogo")
            modo, motivo, usada, ponto = "inviavel", "peça inexistente", alvo, None
        else:
            modo, motivo = decidir_modo(pecas[pid], alvo)
            usada = pecas[pid]["duracao_ms"] if modo == "natural" else alvo
            # sem ponto seguro (cauda curta), congela no fim da peça: a cauda fica vazia
            ponto = (ponto_seguro(pecas[pid]) or pecas[pid]["duracao_ms"]) if modo == "hold" else None
            if modo == "inviavel":
                erros.append(f"{c['frase']!r} (peça {pid}): inviável, {motivo}")
        desvio = real - c["inicio_ms"]
        if abs(desvio) > TOL_DESVIO_MS:
            erros.append(f"{c['frase']!r}: desvio de início {desvio:+d}ms (limite {TOL_DESVIO_MS}ms)")
        plano.append(dict(frase=c["frase"], inicio_ms=c["inicio_ms"], alvo_ms=alvo, peca=pid, modo=modo,
                          duracao_usada_ms=usada, desvio_inicio_ms=desvio, ponto_seguro_ms=ponto,
                          pouso_ms=pecas[pid].get("pouso_ms") if pid in pecas else None))
        real += usada
    if cenas and abs(real - cenas[-1]["fim_ms"]) > TOL_DESVIO_MS:
        erros.append(f"total do plano {real}ms difere do fim da última frase {cenas[-1]['fim_ms']}ms em {real - cenas[-1]['fim_ms']:+d}ms")
    return plano, erros


def local_externo(el):
    for tr in el.findall("transform"):
        for p in tr.findall("location"):
            if p.get("value"):
                return nums(p.get("value"))
            kfs = p.findall("kf")
            if kfs:
                return nums(sorted(kfs, key=lambda k: float(k.get("t")))[-1].get("v"))
    return None


def definir_fill(el, valor):
    fc = el.find("fillColor")
    if fc is None:
        fc = ET.Element("fillColor")
        idx = 0
        for i, c in enumerate(list(el)):
            if c.tag == "transform":
                idx = i + 1
        el.insert(idx, fc)
    fc.set("value", valor)


def trocar_cores_texto(xml, mapa):
    return HEX8.sub(lambda m: mapa.get(m.group(0).upper(), m.group(0)), xml)


# ---------- contraste (quem está atrás manda na cor de quem está na frente) ----------
MIN_GRANDE, MIN_PEQUENO, PX_GRANDE = 3.0, 4.5, 24


def lum(c):
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(c[i:i + 2], 16) for i in (3, 5, 7))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def razao_contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def sugerir(c, atras, minimo):
    """Mantém o matiz e clareia ou escurece até chegar no mínimo; se não der, preto ou branco."""
    import colorsys
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (3, 5, 7))
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    passo = -0.02 if lum(atras) > 0.18 else 0.02
    while 0 <= l <= 1:
        l += passo
        if not 0 <= l <= 1:
            break
        rr, gg, bb = colorsys.hls_to_rgb(h, l, sat)
        novo = "#FF%02X%02X%02X" % (round(rr * 255), round(gg * 255), round(bb * 255))
        if razao_contraste(novo, atras) >= minimo:
            return novo
    return "#FF000000" if lum(atras) > 0.18 else "#FFFFFFFF"


PAPEIS_PRINCIPAIS = ("forte", "logo", "palavra_chave", "metrica", "contador", "beneficio",
                    "slogan", "chamada", "passo", "frase", "numero", "metade")
PAPEIS_NAO_PRINCIPAIS = ("pill", "fantasma", "card", "copia", "eco", "apoio")


def clarear_ate_contraste(c, fundo, minimo=4.5):
    """Clareia mantendo matiz e saturação, só subindo a luminosidade (HLS)
    até o contraste contra `fundo` bater o mínimo. Devolve (cor, razao)."""
    import colorsys
    c = c.upper()
    if razao_contraste(c, fundo) >= minimo:
        return c, razao_contraste(c, fundo)
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (3, 5, 7))
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    lo, hi = l, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        rr, gg, bb = colorsys.hls_to_rgb(h, mid, sat)
        novo = "#FF%02X%02X%02X" % (round(rr * 255), round(gg * 255), round(bb * 255))
        if razao_contraste(novo, fundo) >= minimo:
            hi = mid
        else:
            lo = mid
    rr, gg, bb = colorsys.hls_to_rgb(h, hi, sat)
    novo = "#FF%02X%02X%02X" % (round(rr * 255), round(gg * 255), round(bb * 255))
    while razao_contraste(novo, fundo) < minimo and hi < 1.0:
        hi = min(1.0, hi + 0.005)
        rr, gg, bb = colorsys.hls_to_rgb(h, hi, sat)
        novo = "#FF%02X%02X%02X" % (round(rr * 255), round(gg * 255), round(bb * 255))
    return novo, razao_contraste(novo, fundo)


def _escala_x(el):
    for tr in el.findall("transform"):
        for p in tr.findall("scale"):
            if p.get("value"):
                return abs(nums(p.get("value"))[0])
            kfs = p.findall("kf")
            if kfs:
                return abs(nums(sorted(kfs, key=lambda k: float(k.get("t")))[-1].get("v"))[0])
    return 1.0


def _opacidade_fixa(el):
    """Maior opacidade que a camada atinge (valor fixo ou keyframes). Abaixo de 0.9 vale como translúcida."""
    for tr in el.findall("transform"):
        for p in tr.findall("opacity"):
            if p.get("value"):
                return float(p.get("value"))
            kfs = [float(k.get("v")) for k in p.findall("kf")]
            if kfs:
                return max(kfs)
    return 1.0


def _dentro_da_cena(el, cena):
    """False quando a camada fica fora do quadro da cena interna (ex.: y=2340 numa cena de 1282)."""
    if el.get("parent"):
        return True  # location de filho é relativa ao pai, não ao quadro
    try:
        w, h = float(cena.get("width")), float(cena.get("height"))
    except (TypeError, ValueError):
        return True
    for tr in el.findall("transform"):
        for p in tr.findall("location"):
            pts = [nums(p.get("value"))] if p.get("value") else [nums(k.get("v")) for k in p.findall("kf")]
            if pts and not any(0 <= x <= w and 0 <= y <= h for x, y, *_ in pts):
                return False
    return True


def _cor_camada(el):
    """(cor, tipo) de quem desenha, ou None quando não dá pra medir (gradiente, máscara, transparente)."""
    if el.get("blending") not in (None, "", "normal"):
        return None
    if _opacidade_fixa(el) < 0.9:
        return None
    if el.tag == "text":
        fc = el.find("fillColor")
        valor = fc.get("value") if fc is not None else None
        return ((valor or "#FFFFFFFF").upper(), "texto")
    if el.tag == "shape":
        ft = el.get("fillType")
        fc = el.find("fillColor")
        if ft == "color" and fc is not None and HEX8.fullmatch(fc.get("value", "")):
            return (fc.get("value").upper(), "forma")
        ps = el.find("path-stroke/color")
        if ps is not None and HEX8.fullmatch(ps.get("value", "")):
            return (ps.get("value").upper(), "linha")
    return None


def checar_contraste(filhos, plano, n, pid, rel, achados):
    fundo = plano["canvas"]["fundo"]
    ext = 1.0
    for c in filhos:
        if c.tag == "embedScene":
            ext = _escala_x(c)
            break

    def varrer(cena, atras):
        cartoes = [atras]
        for el in cena:
            if el.tag not in ("text", "shape", "embedScene"):
                continue
            medida = _cor_camada(el)
            if medida and not medida[0].startswith("#00"):
                cor_, tipo = medida
                minimo = MIN_GRANDE
                if tipo == "texto":
                    px = float(el.get("size") or 18) * _escala_x(el) * ext
                    if px < PX_GRANDE:
                        minimo = MIN_PEQUENO
                r = razao_contraste(cor_, cartoes[-1])
                if r < minimo:
                    sug = sugerir(cor_, cartoes[-1], minimo)
                    achados.append(dict(cena=n, peca=pid, camada=el.get("label"), tipo=tipo, cor=cor_, atras=cartoes[-1],
                                        razao=round(r, 2), minimo=minimo, sugestao=sug))
                    rel.aviso(f"CONTRASTE cena {n} peça {pid} {tipo} {el.get('label')!r}: {cor_} sobre {cartoes[-1]} = {r:.2f}:1, mínimo {minimo}:1. Sugestão {sug}")
                if (tipo == "forma" and _dentro_da_cena(el, cena) and el.find("property[@name='size']") is not None
                        and not any("blur" in (e.get("id") or "") for e in el.findall("effect"))):
                    cartoes.append(cor_)  # vira o fundo de quem vem depois (mais acima) na mesma cena
            sub = el.find("scene")
            if sub is not None and el.tag == "embedScene":
                varrer(sub, cartoes[-1])

    for c in filhos:
        if c.tag == "embedScene" and c.find("scene") is not None:
            varrer(c.find("scene"), fundo)


# ---------- paleta do plano (peça traz forma e movimento, a cor vem da paleta) ----------
def _hls(c):
    import colorsys
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (3, 5, 7))
    return colorsys.rgb_to_hls(r, g, b)


def _cor_hls(h, l, sat, alpha="FF"):
    import colorsys
    r, g, b = colorsys.hls_to_rgb(h % 1.0, min(1.0, max(0.0, l)), sat)
    return "#%s%02X%02X%02X" % (alpha, round(r * 255), round(g * 255), round(b * 255))


def _neutra(c):
    return c[1:3].upper() == "00" or _hls(c)[2] < 0.12


def _dif_matiz(a, b):
    d = abs(_hls(a)[0] - _hls(b)[0]) % 1.0
    return min(d, 1.0 - d) * 360


def _escurecer_ate_contraste(c, fundo, minimo=4.5):
    h, l, sat = _hls(c)
    lo, hi = 0.0, l
    for _ in range(40):
        mid = (lo + hi) / 2
        if razao_contraste(_cor_hls(h, mid, sat), fundo) >= minimo:
            lo = mid
        else:
            hi = mid
    return _cor_hls(h, lo, sat)


def paleta_resolvida(plano):
    """Paleta definida uma vez no plano: fundo, texto, acento único e o tom
    escuro derivado (forma com texto branco por cima). None sem paleta."""
    p = plano.get("paleta")
    if not p:
        return None
    fundo = cor(p.get("fundo", "#000000"), plano)
    texto = cor(p.get("texto", "#FFFFFF"), plano)
    acento = cor(p["acento"], plano)
    escuro = cor(p["acento_escuro"], plano) if p.get("acento_escuro") else _escurecer_ate_contraste(acento, texto)
    h, l, sat = _hls(acento)
    claro = _cor_hls(h, min(0.88, l + 0.28), sat)
    return dict(fundo=fundo, texto=texto, acento=acento, acento_escuro=escuro, acento_claro=claro)


def _formas_com_texto_branco(filhos, tempo_ms):
    """Ids de formas com texto branco por cima, detectado por sobreposição de
    bbox no pouso (não só pai/filho nem vizinho na mesma cena): bbox da forma
    pela cadeia de transform e property size, bbox do texto pela medição do
    pouso; texto branco é fill ausente (branco padrão) ou neutro claro.
    Forma tem que vir antes do texto na ordem de pintura."""
    ordem = {}
    for c in filhos:
        for e in c.iter():
            if e.tag in ("text", "shape", "drawing", "embedScene"):
                ordem[id(e)] = len(ordem)
    formas = []  # (id, bbox, ordem)

    def varrer(cena, mat_cena):
        camadas = [x for x in cena if x.tag in ("text", "shape", "nullobj", "embedScene", "camera", "drawing")]
        por_id = {x.get("id"): x for x in camadas if x.get("id")}

        def mat_com_pais(layer, vistos=()):
            m = _mat_camada(layer, tempo_ms)
            pai = por_id.get(layer.get("parent"))
            if pai is not None and pai.get("id") not in vistos:
                return _mat_mul(mat_com_pais(pai, vistos + (layer.get("id"),)), m)
            return m

        for layer in camadas:
            if layer.tag == "shape":
                prop = layer.find("property[@name='size']")
                # sem property size, a forma tem o tamanho intrínseco padrão 100x100
                tam = nums(prop.get("value")) if prop is not None and prop.get("value") else [100, 100]
                if len(tam) >= 2 and tam[0] > 0 and tam[1] > 0:
                    m = _mat_mul(mat_cena, mat_com_pais(layer))
                    pts = [_mat_ponto(m, x, y) for x, y in
                           ((-tam[0] / 2, -tam[1] / 2), (tam[0] / 2, -tam[1] / 2),
                            (tam[0] / 2, tam[1] / 2), (-tam[0] / 2, tam[1] / 2))]
                    formas.append((id(layer), (min(p[0] for p in pts), min(p[1] for p in pts),
                                               max(p[0] for p in pts), max(p[1] for p in pts)),
                                   ordem.get(id(layer), 0)))
            sub = layer.find("scene") if layer.tag == "embedScene" else None
            if sub is not None:
                w = float(sub.get("width") or 1080)
                h = float(sub.get("height") or 1920)
                varrer(sub, _mat_mul(mat_cena, _mat_mul(mat_com_pais(layer), [1, 0, -w / 2, 0, 1, -h / 2])))

    for c in filhos:
        if c.tag == "embedScene":
            cena = ET.Element("scene", {"width": "1080", "height": "1920"})
            cena.append(c)
            varrer(cena, [1, 0, 0, 0, 1, 0])
            cena.remove(c)
    # textos brancos com bbox do pouso, na ordem do documento
    brancos = []
    for c in filhos:
        textos = [t for t in c.iter("text") if (t.findtext("content") or "").strip()]
        medidas = medir_bbox_textos(c, tempo_ms) if c.tag == "embedScene" else []
        por_texto = {}
        for med in medidas:
            por_texto.setdefault(med["texto"], []).append(med["bbox"])
        for t in textos:
            fc = t.find("fillColor")
            valor = (fc.get("value") or "").upper() if fc is not None else ""
            branco = not valor or (_neutra(valor) and lum(valor) > 0.8)
            fila = por_texto.get(t.findtext("content") or "", [])
            bbox = fila.pop(0) if fila else None
            if branco and bbox:
                brancos.append((bbox, ordem.get(id(t), 0)))
    achadas = set()
    for fid, fb, fo in formas:
        for tb, to in brancos:
            if fo >= to:
                continue
            ix = max(0, min(fb[2], tb[2]) - max(fb[0], tb[0]))
            iy = max(0, min(fb[3], tb[3]) - max(fb[1], tb[1]))
            # qualquer sobreposição do glifo branco marca; texto de acento
            # sobrepondo não cancela o branco
            if ix > 0 and iy > 0:
                achadas.add(fid)
                break
    return achadas


def recolorir_paleta(filhos, paleta, tempo_ms=0):
    """Recolore por papel da camada: texto de acento, forma, pill, círculo,
    linha e seta no acento; segunda cor da peça vira tom claro ou escuro do
    mesmo matiz; neutro continua neutro; mídia e logo real não recolore.
    Contraste de texto de acento ajusta clareando no mesmo matiz.
    Retorna [(camada, papel, antes, depois)]."""
    # cor principal da peça = matiz saturado mais frequente
    contagem = {}
    donos = {}

    def coletar(el, dono):
        if el.tag in ("text", "shape", "drawing", "embedScene"):
            dono = el
        donos[id(el)] = dono
        for sub in el:
            coletar(sub, dono)

    for c in filhos:
        coletar(c, c)
    for c in filhos:
        for e in c.iter():
            dono = donos.get(id(e))
            if dono is not None and dono.get("fillType") == "media":
                continue
            for v in e.attrib.values():
                for m in HEX8.findall(v):
                    m = m.upper()
                    if not _neutra(m):
                        contagem[round(_hls(m)[0] * 12) % 12] = contagem.get(round(_hls(m)[0] * 12) % 12, 0) + 1
    matiz_principal = max(contagem, key=contagem.get) / 12 if contagem else None

    # forma com texto branco por cima (sobreposição de bbox no pouso) -> tom escuro
    com_texto_branco = _formas_com_texto_branco(filhos, tempo_ms)

    trocas = []

    def mapear(antes, dono):
        if _neutra(antes):
            return antes
        if dono is not None and (dono.get("fillType") == "media"
                                 or ((dono.get("label") or "").lower() == "logo" and dono.get("fillImage"))):
            return antes
        alpha = antes[1:3]
        dif = abs(_hls(antes)[0] - matiz_principal) % 1.0 if matiz_principal is not None else 0
        dif = min(dif, 1.0 - dif) * 360
        if dif <= 35:  # cor principal da peça -> acento
            if dono is not None and dono.tag == "text":
                depois, _ = clarear_ate_contraste(paleta["acento"], paleta["fundo"])
            elif dono is not None and id(dono) in com_texto_branco:
                depois = paleta["acento_escuro"]
            else:
                depois = paleta["acento"]
        else:  # segunda cor -> tom claro ou escuro do mesmo azul
            depois = paleta["acento_claro"] if lum(antes) > 0.18 else paleta["acento_escuro"]
        return "#" + alpha + depois[3:]

    for c in filhos:
        for e in c.iter():
            dono = donos.get(id(e))
            for k, v in list(e.attrib.items()):
                def sub(m):
                    antes = m.group(0).upper()
                    depois = mapear(antes, dono)
                    if depois != antes:
                        papel = {"text": "texto de acento", "shape": "forma/pill/círculo",
                                 "drawing": "seta/linha"}.get(dono.tag if dono is not None else "", "camada")
                        if e.tag == "color":
                            papel = "linha"
                        trocas.append(((dono.get("label") or dono.findtext("content") or dono.tag) if dono is not None else e.tag,
                                       papel, antes, depois))
                    return depois
                novo = HEX8.sub(sub, v)
                if novo != v:
                    e.set(k, novo)
    return trocas


def validar_paleta(filhos, paleta):
    """Reprova hue saturado fora do matiz do acento (neutro passa)."""
    erros = []
    for c in filhos:
        for e in c.iter():
            for v in e.attrib.values():
                for m in HEX8.findall(v):
                    m = m.upper()
                    if not _neutra(m) and _dif_matiz(m, paleta["acento"]) > 25:
                        erros.append(f"hue fora da paleta: {m} (matiz {_hls(m)[0] * 360:.0f}°, acento {_hls(paleta['acento'])[0] * 360:.0f}°)")
    return sorted(set(erros))
def montar(plano, raiz, rel):
    canvas = plano["canvas"]
    W, H, fps = int(canvas["largura"]), int(canvas["altura"]), int(canvas.get("fps", 30))
    plano["canvas"]["fundo"] = cor(canvas["fundo"], plano)
    plano["cor_destaque"] = cor(plano["cor_destaque"], plano)
    overlap = int(plano.get("overlap_ms", 0))
    tema = [t.lower() for t in plano.get("tema", [])]
    manifest = json.loads((raiz / "references/pecas.json").read_text(encoding="utf-8"))
    pecas = {p["id"]: p for p in manifest["pecas"]}
    cenas = plano["cenas"]

    # regras de escolha
    if len(cenas) > 8:
        rel.erro(f"{len(cenas)} cenas: o máximo é 8 sem repetir peça")
    usadas = [str(c["peca"]) for c in cenas]
    for pid in {u for u in usadas if usadas.count(u) > 1}:
        rel.erro(f"peça {pid} repetida")

    saida = ET.Element("scene")
    base = None
    proximo_id = [100001]
    inicio, blocos, tabela = 0, [], []
    contraste = rel.contraste
    for n, cena in enumerate(cenas, 1):
        pid = str(cena["peca"]).zfill(2)
        p = pecas.get(pid)
        if p is None:
            rel.erro(f"cena {n}: peça {pid} não existe no catálogo")
            continue
        if p.get("uso_automatico") is False and not cena.get("forcar"):
            rel.erro(f"cena {n}: peça {pid} não entra na escolha automática (uso_automatico=false). Use \"forcar\": true só por decisão explícita")
        so_tema = [t.lower() for t in p.get("so_se_tema", [])]
        if so_tema and not (set(so_tema) & set(tema)) and not cena.get("forcar"):
            rel.erro(f"cena {n}: peça {pid} só entra com tema {so_tema}; o plano tem tema {tema}")
        if p.get("conferir_pouso"):
            rel.aviso(f"cena {n} peça {pid}: posição externa deslocada do centro, conferir o frame de pouso no app")
        arq = raiz / p["arquivo"]
        origem = ET.parse(arq).getroot()
        if base is None:
            base = origem
        dur = int(origem.get("totalTime"))
        wp = int(origem.get("width"))
        f = W / wp
        if abs(H / int(origem.get("height")) - f) > 1e-6:
            rel.erro(f"cena {n} peça {pid}: proporção do canvas diferente da peça")
        filhos = [copy.deepcopy(c) for c in origem if c.tag not in ("bookmark", "media")]
        midias = [c for c in origem if c.tag == "media"]
        if midias:
            rel.aviso(f"cena {n} peça {pid}: depende de {len(midias)} mídia(s) que podem estar bloqueadas ou locais (" + ", ".join((m.get("uri") or "")[-40:] for m in midias) + ")")
            for m in midias:
                if m.get("missing") != "true" and (m.get("uri") or "").startswith("file:"):
                    rel.aviso(f"cena {n} peça {pid}: mídia local {m.get('filename')} mantida, reaproveitável no aparelho (relinka se o arquivo ainda estiver na pasta de mídia)")
            for m in midias:
                blocos.append(copy.deepcopy(m))

        # ---- texto ----
        textos = [t for c in filhos for t in c.iter("text")]
        orig = [(t.findtext("content") or "") for t in textos]
        if len(textos) != len(p["slots_texto"]) or any(o.strip() != s["texto_original"].strip() for o, s in zip(orig, p["slots_texto"])):
            rel.erro(f"cena {n} peça {pid}: XML não bate com o manifest (rodar validar_pecas.py)")
            continue
        grupos = {}
        for i, o in enumerate(orig):
            grupos.setdefault(o.strip(), []).append(i)
        novos = cena.get("textos", [])
        if len(novos) != len(grupos):
            rel.erro(f"cena {n} peça {pid}: {len(grupos)} texto(s) distinto(s) no original, o plano trouxe {len(novos)}. Cópias iguais recebem o mesmo texto: "
                     + " | ".join(f"{k!r} x{len(v)}" for k, v in grupos.items()))
            continue
        linha = []
        for (chave, idxs), novo in zip(grupos.items(), novos):
            if novo is None:
                continue
            papel = p["slots_texto"][idxs[0]].get("papel") or ""
            lo, ln = letras(chave), letras(novo)
            razao = ln / lo if lo else 1.0
            forte = any(k in papel for k in PAPEIS_FORTES)
            if forte and palavras(chave) == 1 and palavras(novo) > 1:
                rel.erro(f"cena {n} peça {pid} slot {papel}: {novo!r} quebraria a linha (o original é uma palavra só)")
            extra = palavras(novo) - palavras(chave)
            if extra > (1 if forte else 2) and razao > MAX_OK:
                rel.aviso(f"cena {n} peça {pid} slot {papel}: {extra} palavras a mais que o original")
            comp = 1.0
            teto = MAX_COMP_CURTO if lo <= MAX_ORIG_CURTO and ln <= MAX_NOVO_CURTO else MAX_COMP
            if razao > teto:
                rel.erro(f"cena {n} peça {pid} slot {papel}: {novo!r} tem {ln} letras, original {lo} (razão {razao:.2f} > {teto:.2f}). Encurtar o texto")
            elif razao > MAX_OK:
                comp = razao
                if razao > MAX_COMP:
                    rel.aviso(f"cena {n} peça {pid} slot {papel}: {novo!r} tem {ln} letras, original {lo} (razão {razao:.2f} > {MAX_COMP}). Exceção de slot curto: aceito com escala ÷{comp:.2f}")
            elif razao < MIN_OK:
                rel.aviso(f"cena {n} peça {pid} slot {papel}: {novo!r} tem {ln} letras, original {lo} (razão {razao:.2f} < {MIN_OK}). Texto vai ficar pequeno no slot")
            for i in idxs:
                t = textos[i]
                t.find("content").text = novo
                if t.get("label") is not None:
                    t.set("label", novo)
                if comp != 1.0:
                    comp_escala(t, comp)
                    # wrap é em coordenada local, antes da escala: sem acompanhar a
                    # razão, a palavra inteira quebra (ex.: ClearA/ll) mesmo escalada
                    if t.get("wrapWidth"):
                        t.set("wrapWidth", f"{float(t.get('wrapWidth')) * comp:.6f}")
            # contraste de texto principal sobre fundo escuro: clareia o acento até 4,5:1
            principal = (any(k in papel for k in PAPEIS_PRINCIPAIS)
                         and not any(k in papel for k in PAPEIS_NAO_PRINCIPAIS))
            fundo = plano["canvas"]["fundo"]
            if principal and novo.strip() and lum(fundo) <= 0.18:
                for i in idxs:
                    fc = textos[i].find("fillColor")
                    if fc is not None and fc.get("value") and HEX8.fullmatch(fc.get("value")):
                        antes = fc.get("value").upper()
                        depois, razao_c = clarear_ate_contraste(antes, fundo)
                        if depois != antes:
                            fc.set("value", depois)
                            rel.aviso(f"cena {n} peça {pid} slot {papel}: acento {antes} ({razao_contraste(antes, fundo):.2f}:1) "
                                      f"clareado para {depois} ({razao_c:.2f}:1) sobre o fundo escuro")
            linha.append(f"{papel}:{lo}->{ln}" + (f" (esc ÷{comp:.2f})" if comp != 1.0 else ""))

        # ---- limpeza de não usados ----
        missing = {d["uri"] for d in p.get("dependencias_midia", []) if d.get("missing")}
        removidos = [r for filho in filhos for r in limpar_nao_usados(filho, missing)]
        if removidos:
            rel.aviso(f"cena {n} peça {pid}: limpeza removeu {len(removidos)} elemento(s) não usado(s): "
                      + "; ".join(removidos))

        # ---- fator de canvas (location e scale) ----
        for c in filhos:
            fator_canvas(c, f)

        # ---- pouso: posição externa final contra o centro ----
        for c in filhos:
            loc = local_externo(c)
            if loc is not None and c.tag == "embedScene":
                dx, dy = loc[0] - W / 2, loc[1] - H / 2
                if abs(dx) > LIMIAR_POUSO_PX or abs(dy) > LIMIAR_POUSO_PX:
                    rel.aviso(f"cena {n} peça {pid}: posição externa em ({loc[0]:.0f},{loc[1]:.0f}), {dx:+.0f}/{dy:+.0f}px do centro {W//2},{H//2}. Conferir o pouso no app")
                break

        # ---- cores ----
        mapa = {}
        especiais = {}
        for k, v in (cena.get("cores") or {}).items():
            if k.startswith("@"):
                especiais[k] = cor(v, plano)
            else:
                mapa[cor(k, plano)] = cor(v, plano)
        if mapa:
            filhos = [ET.fromstring(trocar_cores_texto(ET.tostring(c, encoding="unicode"), mapa)) for c in filhos]
        for rot, v in (cena.get("cores_camada") or {}).items():
            cv, achou = cor(v, plano), 0
            for c in filhos:
                for e in c.iter():
                    if e.get("label") == rot:
                        achou += 1
                        for sub in e.iter():
                            for k, v in list(sub.attrib.items()):
                                if HEX8.search(v):
                                    sub.set(k, HEX8.sub(cv, v))
            if not achou:
                rel.aviso(f"cena {n} peça {pid}: camada {rot!r} não encontrada em cores_camada")
        textos = [t for c in filhos for t in c.iter("text")]
        if "@texto_padrao" in especiais:
            for t in textos:
                fc = t.find("fillColor")
                if fc is None or not fc.get("value"):
                    definir_fill(t, especiais["@texto_padrao"])
        for i, v in (cena.get("cores_slot") or {}).items():
            definir_fill(textos[int(i)], cor(v, plano))
        paleta = paleta_resolvida(plano)
        if paleta:
            for camada, papel, antes, depois in recolorir_paleta(filhos, paleta, tempo_ms=p.get('pouso_ms') or ponto_seguro(p) or 0):
                rel.aviso(f"cena {n} peça {pid} paleta: {papel} {camada!r} {antes} -> {depois}")
            for erro in validar_paleta(filhos, paleta):
                rel.erro(f"cena {n} peça {pid}: {erro}")
        checar_contraste(filhos, plano, n, pid, rel, contraste)

        # ---- tempo externo e ids ----
        for c in filhos:
            for a in ("startTime", "endTime"):
                if c.get(a) is not None:
                    c.set(a, str(int(c.get(a)) + inicio))
        idmap = {}
        for c in filhos:
            for e in c.iter():
                if e.get("id") is not None and e.get("id").isdigit() and e.get("id") not in idmap:
                    idmap[e.get("id")] = str(proximo_id[0])
                    proximo_id[0] += 1
        for c in filhos:
            for e in c.iter():
                for a, v in list(e.attrib.items()):
                    if a in ("id", "parent", "noiseId") or (len(v) >= 6 and v.isdigit()):
                        if a == "id" and not v.isdigit():
                            continue
                        if v in idmap:
                            e.set(a, idmap[v])
                        elif a == "parent":
                            rel.aviso(f"cena {n} peça {pid}: parent {v} sem camada na própria peça (já vinha assim)")
        blocos.extend(filhos)
        tabela.append(dict(cena=n, peca=pid, nome=p["nome"], inicio_ms=inicio, fim_ms=inicio + dur, duracao_ms=dur,
                           canvas_origem=wp, fator=round(f, 4), textos=linha))
        inicio = inicio + dur - overlap
    total = inicio + overlap if tabela else 0
    if base is None:
        rel.erro("nenhuma cena válida")
        return None, tabela
    saida.attrib.update(base.attrib)
    saida.set("title", plano.get("titulo") or plano.get("marca") or "montagem")
    for a in ("width", "exportWidth"):
        saida.set(a, str(W))
    for a in ("height", "exportHeight"):
        saida.set(a, str(H))
    saida.set("fps", str(fps))
    saida.set("bgcolor", canvas["fundo"].lower())
    saida.set("totalTime", str(total))
    for t in tabela:
        b = ET.SubElement(saida, "bookmark")
        b.set("t", str(t["inicio_ms"]))
    for b in blocos:
        saida.append(b)
    return saida, tabela


def validar_xml(caminho, total_esperado, rel):
    r = ET.parse(caminho).getroot()
    ids, parents = [], []
    for e in r.iter():
        if e.get("id") is not None and e.get("id").isdigit():  # efeitos usam id de tipo (absent.blur), não de camada
            ids.append(e.get("id"))
        if e.get("parent") is not None:
            parents.append(e.get("parent"))
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        rel.erro(f"ids duplicados: {sorted(dup)[:5]}")
    orf = sorted(set(parents) - set(ids))
    if orf:
        rel.erro(f"parents órfãos: {orf[:5]}")
    fins = [int(c.get("endTime")) for c in r if c.get("endTime") is not None]
    if int(r.get("totalTime")) != total_esperado:
        rel.erro(f"totalTime {r.get('totalTime')} diferente do esperado {total_esperado}")
    if fins and max(fins) > int(r.get("totalTime")):
        rel.erro(f"camada termina em {max(fins)}ms, depois do totalTime {r.get('totalTime')}")
    return dict(ids=len(ids), parents=len(parents), total_ms=int(r.get("totalTime")), ultimo_fim_ms=max(fins) if fins else None)


def motivo_nao_suportada(origem):
    """None se a peça entra inteira no montar_plano; senão o motivo. Suporta só peça cujo topo tem um
    único elemento visual (o embed principal) começando em 0. bookmark e media não contam."""
    visuais = [c for c in origem if c.tag not in ("bookmark", "media")]
    embeds = [c for c in visuais if c.tag == "embedScene"]
    if not embeds:
        return "sem embedScene"
    fim = max(int(c.get("endTime")) for c in embeds)
    topo = [c for c in embeds if int(c.get("endTime")) == fim]
    if len(topo) > 1:
        return "principal ambíguo (" + ", ".join(c.get("label") or "?" for c in topo) + ")"
    extras = [c for c in visuais if c is not topo[0]]
    if extras:
        return f"{len(extras)} elemento(s) visual(is) no topo além do principal (" + ", ".join(c.get("label") or c.tag for c in extras) + ")"
    if int(topo[0].get("startTime") or 0) != 0:
        return f"startTime original do principal é {topo[0].get('startTime')}, diferente de 0"
    return None


def listar_suportadas(pecas=None):
    """(ids suportados, {id: motivo} dos não suportados) para o montar_plano."""
    if pecas is None:
        manifest = json.loads((RAIZ / "references/pecas.json").read_text(encoding="utf-8"))
        pecas = {p["id"]: p for p in manifest["pecas"]}
    ok, nao = [], {}
    for pid, p in pecas.items():
        mot = motivo_nao_suportada(ET.parse(RAIZ / p["arquivo"]).getroot())
        if mot is None:
            ok.append(pid)
        else:
            nao[pid] = mot
    return ok, nao


def montar_plano(cenas, caminho_saida, largura=1080, altura=1920, pecas=None):
    """Gera o XML a partir do plano de planejar(cenas). Retorna (info, erros).
    Com erro no plano (ou peça de principal ambíguo) não gera XML. Cada cena entra só com o embed
    principal da peça (o que termina por último). Ordem: hold/corte com o alvo, depois startTime no
    início acumulado e endTime em início + duracao_usada_ms. Natural só posiciona. Texto original."""
    if pecas is None:
        manifest = json.loads((RAIZ / "references/pecas.json").read_text(encoding="utf-8"))
        pecas = {p["id"]: p for p in manifest["pecas"]}
    plano, erros = planejar(cenas, pecas)
    if erros:
        return None, erros
    base, blocos, proximo, inicio = None, [], 100001, 0
    marcadores = []
    limpeza = []
    for item in plano:
        p = pecas[item["peca"]]
        origem = ET.parse(RAIZ / p["arquivo"]).getroot()
        embeds = [c for c in origem if c.tag == "embedScene"]
        if not embeds:
            erros.append(f"{item['frase']!r}: peça {item['peca']} sem embedScene")
            continue
        mot = motivo_nao_suportada(origem)
        if mot:
            erros.append(f"{item['frase']!r}: peça {item['peca']} não suportada: {mot}")
            continue
        fim_max = max(int(c.get("endTime")) for c in embeds)
        topo = [c for c in embeds if int(c.get("endTime")) == fim_max]
        if base is None:
            base = origem
        el = copy.deepcopy(topo[0])
        if item["modo"] == "hold":
            hold(el, item["alvo_ms"], ponto_ms=item["ponto_seguro_ms"], duracao_ms=p["duracao_ms"], pouso_ms=item.get("pouso_ms"))
        elif item["modo"] == "corte":
            corte(el, item["alvo_ms"])
        f = largura / int(origem.get("width"))
        if abs(altura / int(origem.get("height")) - f) > 1e-6:
            erros.append(f"{item['frase']!r}: proporção do canvas da peça {item['peca']} diferente de {largura}x{altura}")
            continue
        fator_canvas(el, f)
        el.set("startTime", str(inicio))
        el.set("endTime", str(inicio + item["duracao_usada_ms"]))
        missing = {m.get("uri") for m in origem if m.tag == "media" and m.get("missing") == "true"}
        removidos = limpar_nao_usados(el, missing)
        uris_usadas = {v for e in el.iter() if e.tag != "media"
                       for a, v in e.attrib.items() if a in ("fillImage", "uri")}
        for m in origem:
            if m.tag == "media":
                if m.get("missing") == "true" and m.get("uri") not in uris_usadas:
                    removidos.append(f"mídia missing sem uso: media {m.get('filename') or ''}".strip())
                    continue
                blocos.append(copy.deepcopy(m))
        limpeza.append(dict(cena=item["frase"], peca=item["peca"], removidos=len(removidos), detalhes=removidos))
        idmap = {}
        for e in el.iter():
            if e.get("id") is not None and e.get("id").isdigit() and e.get("id") not in idmap:
                idmap[e.get("id")] = str(proximo)
                proximo += 1
        for e in el.iter():
            for a, v in list(e.attrib.items()):
                if a in ("id", "parent", "noiseId") or (len(v) >= 6 and v.isdigit()):
                    if a == "id" and not v.isdigit():
                        continue
                    if v in idmap:
                        e.set(a, idmap[v])
        blocos.append(el)
        marcadores.append(inicio)
        inicio += item["duracao_usada_ms"]
    if erros or base is None:
        return None, erros or ["nenhuma cena válida"]
    saida = ET.Element("scene")
    saida.attrib.update(base.attrib)
    saida.set("title", "plano")
    for a in ("width", "exportWidth"):
        saida.set(a, str(largura))
    for a in ("height", "exportHeight"):
        saida.set(a, str(altura))
    saida.set("totalTime", str(inicio))
    for t in marcadores:
        ET.SubElement(saida, "bookmark").set("t", str(t))
    for b in blocos:
        saida.append(b)
    ET.indent(saida, space="  ")
    Path(caminho_saida).parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(saida).write(caminho_saida, encoding="utf-8", xml_declaration=True)
    rel = Rel()
    info = validar_xml(caminho_saida, inicio, rel)
    info["plano"] = plano
    info["limpeza"] = limpeza
    return info, rel.erros


# ---------- bbox de texto no pouso ----------
SAFE_ZONE = (70, 250, 1010, 1500)  # x_min, y_min, x_max, y_max em canvas 1080x1920


def _mat_mul(a, b):
    return [a[0] * b[0] + a[1] * b[3], a[0] * b[1] + a[1] * b[4], a[0] * b[2] + a[1] * b[5] + a[2],
            a[3] * b[0] + a[4] * b[3], a[3] * b[1] + a[4] * b[4], a[3] * b[2] + a[4] * b[5] + a[5]]


def _mat_ponto(m, x, y):
    return m[0] * x + m[1] * y + m[2], m[3] * x + m[4] * y + m[5]


def _valor_no_tempo(prop, layer, tempo_ms, padrao):
    """Valor de uma propriedade de transform no tempo dado (interpola kf com easing)."""
    if prop is None:
        return padrao
    if prop.get("value"):
        return nums(prop.get("value"))
    kfs = sorted(prop.findall("kf"), key=lambda k: float(k.get("t")))
    if not kfs:
        return padrao
    ini = int(layer.get("startTime") or 0)
    fim = int(layer.get("endTime") or ini + 1)
    tempos = [ini + float(k.get("t")) * (fim - ini) for k in kfs]
    if tempo_ms <= tempos[0]:
        return nums(kfs[0].get("v"))
    if tempo_ms >= tempos[-1]:
        return nums(kfs[-1].get("v"))
    for i in range(len(kfs) - 1):
        if tempos[i] <= tempo_ms <= tempos[i + 1]:
            u = (tempo_ms - tempos[i]) / max(1.0, tempos[i + 1] - tempos[i])
            return nums(_interp(kfs[i].get("v"), kfs[i + 1].get("v"), _bezier(kfs[i + 1].get("e"), u)))
    return nums(kfs[-1].get("v"))


def _mat_camada(layer, tempo_ms):
    """Matriz local da camada: translate(location) * rotate * scale * translate(-pivot)."""
    import math
    tr = layer.find("transform")
    if tr is None:
        return [1, 0, 0, 0, 1, 0]
    loc = _valor_no_tempo(tr.find("location"), layer, tempo_ms, [0, 0])
    esc = _valor_no_tempo(tr.find("scale"), layer, tempo_ms, [1, 1])
    rot = _valor_no_tempo(tr.find("rotation"), layer, tempo_ms, [0])
    piv = _valor_no_tempo(tr.find("pivot"), layer, tempo_ms, [0, 0])
    ang = math.radians(rot[0] if rot else 0)
    cos, sin = math.cos(ang), math.sin(ang)
    sx = esc[0] if len(esc) > 0 else 1
    sy = esc[1] if len(esc) > 1 else sx
    m = [cos * sx, -sin * sy, loc[0], sin * sx, cos * sy, loc[1]]
    return _mat_mul(m, [1, 0, -piv[0], 0, 1, -(piv[1] if len(piv) > 1 else 0)])


# Modelo de largura do glifo calibrado no app (26/12/2026): largura =
# k da fonte x soma das classes do texto x size^0,716. Classes em em e k
# ajustados juntos sobre marcador A size 75, teste-fontes size 25 (13 fontes)
# e teste-validacao-fonte (composições diferentes, size 25 e 50); erro típico
# 1,8%, pior -5,1%. Boldstrom não carregou no teste (fonte substituta) e
# fonte fora da tabela usam k médio marcados como não calibrados.
CLASSES_GLIFO = dict(maiuscula=0.84, minuscula=0.585, estreita=0.36, espaco=0.272, digito=0.558)
EXPOENTE_GLIFO = 0.716
MARGEM_DECISAO_GLIFO = 1.05  # cabe/não cabe usa prevista +5%; centralizar, a pura
K_GLIFO = (("unbounded", 10.25), ("kanit-extrabold", 8.82), ("plus jakarta sans&weight=500", 8.68),
           ("montserrat&weight=600", 8.54), ("montserrat&weight=500", 8.45),
           ("plusjakartasans-bold", 8.35), ("kanit-regular", 8.21),
           ("plusjakartasans-medium", 8.14), ("neo sans std regular", 8.07),
           ("neo sans std bold", 8.00), ("calsans-regular", 7.79), ("cal sans", 7.74))
K_GLIFO_PADRAO = 8.14


def _k_glifo(fonte):
    """(k, calibrada) da fonte; Boldstrom e desconhecida não calibradas."""
    f = (fonte or "").lower()
    if "boldstrom" in f:
        return K_GLIFO_PADRAO, False
    for nome, k in K_GLIFO:
        if nome in f:
            return k, True
    return K_GLIFO_PADRAO, False


def _em_texto(texto):
    total = 0.0
    for ch in texto or "":
        if ch == " ":
            total += CLASSES_GLIFO["espaco"]
        elif ch in "ilIjtfr.,:;!|":
            total += CLASSES_GLIFO["estreita"]
        elif ch.isdigit():
            total += CLASSES_GLIFO["digito"]
        elif ch.isupper():
            total += CLASSES_GLIFO["maiuscula"]
        else:
            total += CLASSES_GLIFO["minuscula"]
    return total


def _altura_glifo(size, linhas=1):
    # altura apertada do glifo, calibrada nos frames: size 25 ~56px,
    # size 75 ~110px (26/12/2026); sobreposição usa esta, não caixa de linha
    return 7.75 * float(size) ** 0.615 * linhas


def _largura_glifo(texto, size, fonte):
    k, _ = _k_glifo(fonte)
    return k * _em_texto(texto) * float(size) ** EXPOENTE_GLIFO


def medir_bbox_textos(el, tempo_ms, safe=SAFE_ZONE):
    """Caixa real (wrapWidth x linhas) de cada texto no frame do pouso, em canvas
    1080x1920, com a cadeia inteira de transform: pai, nulo, grupo/embedScene
    (ponto interno menos o centro da cena interna), escala e rotação, avaliados
    em `tempo_ms`. Location é o centro da caixa do wrap (teste-coordenadas, 26/12/2026).
    Retorna [{texto, bbox:(x0,y0,x1,y1), fora:{esquerda,topo,direita,baixo}}],
    fora = px além da safe zone em cada lado (0 quando dentro). Só mede."""
    resultados = []

    def caixa_texto(t):
        texto = t.findtext("content") or ""
        size = float(t.get("size") or 18)
        wrap = float(t.get("wrapWidth") or 0) or 0.55 * size * max(1, len(texto))
        linhas = len(_linhas_glifo(texto, size, wrap, t.get("font"))[0])
        altura = _altura_glifo(size, linhas)
        # location é o centro da caixa do wrap, qualquer que seja o align
        x0, x1 = -wrap / 2, wrap / 2
        return [(x0, -altura / 2), (x1, -altura / 2), (x1, altura / 2), (x0, altura / 2)]

    def varrer_cena(cena, mat_cena):
        camadas = [c for c in cena if c.tag in ("text", "shape", "nullobj", "embedScene", "camera", "drawing")]
        por_id = {c.get("id"): c for c in camadas if c.get("id")}

        def mat_com_pais(layer, vistos=()):
            m = _mat_camada(layer, tempo_ms)
            pai = por_id.get(layer.get("parent"))
            if pai is not None and pai.get("id") not in vistos:
                return _mat_mul(mat_com_pais(pai, vistos + (layer.get("id"),)), m)
            return m

        for layer in camadas:
            if layer.tag == "text" and (layer.findtext("content") or "").strip():
                m = _mat_mul(mat_cena, mat_com_pais(layer))
                pts = [_mat_ponto(m, x, y) for x, y in caixa_texto(layer)]
                xs = [p[0] for p in pts]
                ys = [p[1] for p in pts]
                bbox = (min(xs), min(ys), max(xs), max(ys))
                resultados.append(dict(
                    texto=layer.findtext("content"), bbox=tuple(round(v) for v in bbox),
                    fonte_calibrada=_k_glifo(layer.get("font"))[1],
                    fora=dict(esquerda=max(0, round(safe[0] - bbox[0])),
                              topo=max(0, round(safe[1] - bbox[1])),
                              direita=max(0, round(bbox[2] - safe[2])),
                              baixo=max(0, round(bbox[3] - safe[3])))))
            sub = layer.find("scene") if layer.tag == "embedScene" else None
            if sub is not None:
                w = float(sub.get("width") or 1080)
                h = float(sub.get("height") or 1920)
                # ponto interno -> cena pai: matriz do embed sobre (ponto - centro interno)
                m_embed = _mat_mul(mat_cena, _mat_mul(mat_com_pais(layer), [1, 0, -w / 2, 0, 1, -h / 2]))
                varrer_cena(sub, m_embed)

    if el.tag == "scene":
        varrer_cena(el, [1, 0, 0, 0, 1, 0])
    elif el.tag == "embedScene":
        # trata o embed como camada numa cena canvas: centro interno vai pra location dele
        cena = ET.Element("scene", {"width": "1080", "height": "1920"})
        cena.append(el)
        varrer_cena(cena, [1, 0, 0, 0, 1, 0])
        cena.remove(el)
    return resultados
# ---------- bbox do glifo no pouso e validador de composição ----------


def _linhas_glifo(texto, size, wrap, fonte):
    """Quebra por palavras usando a largura estimada do glifo; palavra maior
    que o wrap quebra no meio. Retorna (linhas, largura_max_local)."""
    def largura(s):
        return _largura_glifo(s, size, fonte) * MARGEM_DECISAO_GLIFO
    linhas, atual = [], ""
    for palavra in texto.split():
        candidata = f"{atual} {palavra}".strip()
        if atual and largura(candidata) > wrap:
            linhas.append(atual)
            atual = palavra
        else:
            atual = candidata
        while largura(atual) > wrap and len(atual) > 1:
            corte = max(1, len(atual) - 1)
            linhas.append(atual[:corte])
            atual = atual[corte:]
    if atual:
        linhas.append(atual)
    return linhas or [texto], max((largura(l) for l in linhas), default=0)


def medir_glifos(el, tempo_ms):
    """Bbox do glifo (não da caixa do wrap) de cada texto no pouso: fonte,
    tamanho, alinhamento, wrap, pivô e cadeia de transform do pai, cobrindo
    todas as linhas com altura de verdade. Canvas 1080x1920."""
    resultados = []

    def caixa_glifo(t):
        texto = t.findtext("content") or ""
        size = float(t.get("size") or 18)
        wrap = float(t.get("wrapWidth") or 0) or 10 ** 9
        linhas, largura = _linhas_glifo(texto, size, wrap, t.get("font"))
        altura = _altura_glifo(size, len(linhas))
        # location é o centro da caixa do wrap; align posiciona cada linha
        # dentro dela: left na borda esquerda, center na location, right na
        # borda direita (teste-coordenadas, 26/12/2026)
        align = t.get("align") or "center"
        x0s, x1s = [], []
        for linha in linhas:
            larg_linha = _largura_glifo(linha, size, t.get("font"))
            if align == "left":
                x0s.append(-wrap / 2); x1s.append(-wrap / 2 + larg_linha)
            elif align == "right":
                x0s.append(wrap / 2 - larg_linha); x1s.append(wrap / 2)
            else:
                x0s.append(-larg_linha / 2); x1s.append(larg_linha / 2)
        x0, x1 = min(x0s), max(x1s)
        return [(x0, -altura / 2), (x1, -altura / 2), (x1, altura / 2), (x0, altura / 2)], linhas

    def varrer(cena, mat_cena):
        camadas = [x for x in cena if x.tag in ("text", "shape", "nullobj", "embedScene", "camera", "drawing")]
        por_id = {x.get("id"): x for x in camadas if x.get("id")}

        def mat_com_pais(layer, vistos=()):
            m = _mat_camada(layer, tempo_ms)
            pai = por_id.get(layer.get("parent"))
            if pai is not None and pai.get("id") not in vistos:
                return _mat_mul(mat_com_pais(pai, vistos + (layer.get("id"),)), m)
            return m

        for layer in camadas:
            if layer.tag == "text" and (layer.findtext("content") or "").strip():
                m = _mat_mul(mat_cena, mat_com_pais(layer))
                cantos, linhas = caixa_glifo(layer)
                pts = [_mat_ponto(m, x, y) for x, y in cantos]
                bbox = (round(min(p[0] for p in pts)), round(min(p[1] for p in pts)),
                        round(max(p[0] for p in pts)), round(max(p[1] for p in pts)))
                folga = (bbox[2] - bbox[0]) * (MARGEM_DECISAO_GLIFO - 1) / 2
                resultados.append(dict(texto=layer.findtext("content"), linhas=linhas, bbox=bbox,
                                       bbox_decisao=(round(bbox[0] - folga), bbox[1],
                                                     round(bbox[2] + folga), bbox[3]),
                                       fonte_calibrada=_k_glifo(layer.get("font"))[1],
                                       camada=layer))
            sub = layer.find("scene") if layer.tag == "embedScene" else None
            if sub is not None:
                w = float(sub.get("width") or 1080)
                h = float(sub.get("height") or 1920)
                varrer(sub, _mat_mul(mat_cena, _mat_mul(mat_com_pais(layer), [1, 0, -w / 2, 0, 1, -h / 2])))

    if el.tag == "embedScene":
        cena = ET.Element("scene", {"width": "1080", "height": "1920"})
        cena.append(el)
        varrer(cena, [1, 0, 0, 0, 1, 0])
        cena.remove(el)
    return resultados


def _sobrepoe(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def validar_composicao(el, tempo_ms, papeis=None, safe=SAFE_ZONE):
    """Validador de composição no pouso (entrada/saída podem sair da safe
    zone; decorativo atrás do texto não reprova). Retorna (glifos, problemas).
    papeis: {texto: papel} opcional; sem papel, todo texto conta como principal
    fora pill/fantasma/card/copia/eco."""
    glifos = medir_glifos(el, tempo_ms)
    ordem = {}
    for e in el.iter():
        if e.tag in ("text", "shape", "drawing", "embedScene"):
            ordem[id(e)] = len(ordem)
    def principal(g):
        papel = (papeis or {}).get(g["texto"], "")
        return not any(k in papel for k in ("pill", "fantasma", "card", "copia", "eco"))
    problemas = []
    for g in glifos:
        g["principal"] = principal(g)
        b = g["bbox_decisao"]
        if g["principal"] and (b[0] < safe[0] or b[1] < safe[1] or b[2] > safe[2] or b[3] > safe[3]):
            problemas.append(f"glifo fora da safe zone: {g['texto']!r} bbox {b}")
        if len(g["texto"].split()) == 1 and len(g["linhas"]) > 1:
            problemas.append(f"palavra única/marca quebrada em {len(g['linhas'])} linhas: {g['texto']!r} {g['linhas']}")
        if len(g["texto"].split()) == 1:
            # quebra por caractere: glifo mais largo que o wrap efetivo
            # (wrapWidth x escala do texto) quebra mesmo sem espaço
            camada = g["camada"]
            size = float(camada.get("size") or 18)
            wrap = float(camada.get("wrapWidth") or 0)
            tr = camada.find("transform")
            esc = _valor_no_tempo(tr.find("scale"), camada, tempo_ms, [1, 1]) if tr is not None else [1, 1]
            wrap_efetivo = wrap * (esc[0] if esc else 1)
            largura_glifo = _largura_glifo(g["texto"], size, camada.get("font")) * MARGEM_DECISAO_GLIFO
            if wrap and largura_glifo > wrap_efetivo:
                problemas.append(f"palavra única/marca quebrada por caractere: {g['texto']!r} "
                                 f"glifo {round(largura_glifo)} > wrap efetivo {round(wrap_efetivo)} "
                                 f"(wrap {round(wrap)} x escala {esc[0]:.3f})")
    principais = [g for g in glifos if g["principal"]]
    for i, a in enumerate(principais):
        for b in principais[i + 1:]:
            if _sobrepoe(a["bbox_decisao"], b["bbox_decisao"]):
                problemas.append(f"texto principal sobrepondo outro: {a['texto']!r} x {b['texto']!r}")
    # formas: suporte (com texto dentro), linha/seta fina cruzando glifo
    formas = []
    def varrer_formas(cena, mat_cena):
        camadas = [x for x in cena if x.tag in ("text", "shape", "nullobj", "embedScene", "camera", "drawing")]
        por_id = {x.get("id"): x for x in camadas if x.get("id")}
        def mat_com_pais(layer, vistos=()):
            m = _mat_camada(layer, tempo_ms)
            pai = por_id.get(layer.get("parent"))
            if pai is not None and pai.get("id") not in vistos:
                return _mat_mul(mat_com_pais(pai, vistos + (layer.get("id"),)), m)
            return m
        for layer in camadas:
            if layer.tag in ("shape", "drawing"):
                prop = layer.find("property[@name='size']")
                tam = nums(prop.get("value")) if prop is not None and prop.get("value") else [100, 100]
                if len(tam) >= 2:
                    m = _mat_mul(mat_cena, mat_com_pais(layer))
                    pts = [_mat_ponto(m, x, y) for x, y in ((-tam[0]/2, -tam[1]/2), (tam[0]/2, -tam[1]/2),
                                                            (tam[0]/2, tam[1]/2), (-tam[0]/2, tam[1]/2))]
                    formas.append(dict(camada=layer, label=layer.get("label") or layer.tag,
                                       bbox=(round(min(p[0] for p in pts)), round(min(p[1] for p in pts)),
                                             round(max(p[0] for p in pts)), round(max(p[1] for p in pts))),
                                       ordem=ordem.get(id(layer), 0)))
            sub = layer.find("scene") if layer.tag == "embedScene" else None
            if sub is not None:
                w = float(sub.get("width") or 1080); h = float(sub.get("height") or 1920)
                varrer_formas(sub, _mat_mul(mat_cena, _mat_mul(mat_com_pais(layer), [1, 0, -w/2, 0, 1, -h/2])))
    cena = ET.Element("scene", {"width": "1080", "height": "1920"})
    cena.append(el)
    varrer_formas(cena, [1, 0, 0, 0, 1, 0])
    cena.remove(el)
    suportes = []
    for f in formas:
        area_forma = (f["bbox"][2] - f["bbox"][0]) * (f["bbox"][3] - f["bbox"][1])
        dentro = [g for g in glifos if _sobrepoe(f["bbox"], g["bbox_decisao"])
                  and f["bbox"][0] <= (g["bbox"][0] + g["bbox"][2]) / 2 <= f["bbox"][2]
                  and f["bbox"][1] <= (g["bbox"][1] + g["bbox"][3]) / 2 <= f["bbox"][3]
                  # suporte é forma do tamanho do texto, não fundo decorativo
                  and area_forma <= 6 * max(1, (g["bbox_decisao"][2] - g["bbox_decisao"][0]) * (g["bbox"][3] - g["bbox"][1]))
                  and f["camada"].get("blending") not in ("mask",)]
        f["textos_dentro"] = dentro
        if dentro:
            suportes.append(f)
            for g in dentro:
                margem = min(g["bbox_decisao"][0] - f["bbox"][0], g["bbox"][1] - f["bbox"][1],
                             f["bbox"][2] - g["bbox_decisao"][2], f["bbox"][3] - g["bbox"][3])
                if margem < 8:
                    problemas.append(f"texto fora da forma suporte ou sem margem: {g['texto']!r} em {f['label']!r} (margem {margem}px)")
        fina = min(f["bbox"][2] - f["bbox"][0], f["bbox"][3] - f["bbox"][1]) < 24
        if fina or f["camada"].tag == "drawing":
            for g in principais:
                expandida = (f["bbox"][0], f["bbox"][1] - 60, f["bbox"][2], f["bbox"][3] + 60)
                if _sobrepoe(expandida, g["bbox_decisao"]):
                    problemas.append(f"linha/seta cruzando o glifo: {f['label']!r} x {g['texto']!r}")
    for i, a in enumerate(suportes):
        for b in suportes[i + 1:]:
            if _sobrepoe(a["bbox"], b["bbox"]):
                problemas.append(f"forma suporte sobrepondo outra: {a['label']!r} x {b['label']!r}")
    for g in glifos:
        if not g["fonte_calibrada"]:
            problemas.append(f"fonte não calibrada, largura sem precisão: {g['texto']!r}")
    return glifos, sorted(set(problemas))
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plano")
    ap.add_argument("saida")
    ap.add_argument("--relatorio")
    a = ap.parse_args()
    plano = json.loads(Path(a.plano).read_text(encoding="utf-8"))
    rel = Rel()
    root, tabela = montar(plano, RAIZ, rel)
    info = {}
    if root is not None and not rel.erros:
        ET.indent(root, space="  ")
        Path(a.saida).parent.mkdir(parents=True, exist_ok=True)
        ET.ElementTree(root).write(a.saida, encoding="utf-8", xml_declaration=True)
        info = validar_xml(a.saida, int(root.get("totalTime")), rel)
    for t in tabela:
        print(f"cena {t['cena']} peça {t['peca']} {t['nome']}: {t['inicio_ms']}-{t['fim_ms']}ms, canvas {t['canvas_origem']} fator {t['fator']}, {'; '.join(t['textos'])}")
    for m in rel.avisos:
        print("AVISO", m)
    for m in rel.erros:
        print("ERRO", m)
    if info:
        print(f"duração {info['total_ms']}ms | {info['ids']} ids únicos, {info['parents']} parents, sem órfãos" if not rel.erros else "validação com erro")
    if a.relatorio:
        Path(a.relatorio).write_text(json.dumps(dict(cenas=tabela, validacao=info, contraste=rel.contraste, avisos=rel.avisos, erros=rel.erros), ensure_ascii=False, indent=2), encoding="utf-8")
    if rel.erros:
        sys.exit(1)
    print(f"gerado: {a.saida}")


if __name__ == "__main__":
    main()
