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
LIMIAR_POUSO_PX = 20


def letras(s):
    return sum(c.isalnum() for c in (s or ""))


def palavras(s):
    return len((s or "").split())


class Rel:
    def __init__(self):
        self.erros, self.avisos = [], []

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
    tocar_transform(el, "scale", lambda v: [x / razao for x in v])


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
            if razao > MAX_COMP:
                rel.erro(f"cena {n} peça {pid} slot {papel}: {novo!r} tem {ln} letras, original {lo} (razão {razao:.2f} > {MAX_COMP}). Encurtar o texto")
            elif razao > MAX_OK:
                comp = razao
            elif razao < MIN_OK:
                rel.aviso(f"cena {n} peça {pid} slot {papel}: {novo!r} tem {ln} letras, original {lo} (razão {razao:.2f} < {MIN_OK}). Texto vai ficar pequeno no slot")
            for i in idxs:
                t = textos[i]
                t.find("content").text = novo
                if t.get("label") is not None:
                    t.set("label", novo)
                if comp != 1.0:
                    comp_escala(t, comp)
            linha.append(f"{papel}:{lo}->{ln}" + (f" (esc ÷{comp:.2f})" if comp != 1.0 else ""))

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
                if t.find("fillColor") is None:
                    definir_fill(t, especiais["@texto_padrao"])
        for i, v in (cena.get("cores_slot") or {}).items():
            definir_fill(textos[int(i)], cor(v, plano))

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
        Path(a.relatorio).write_text(json.dumps(dict(cenas=tabela, validacao=info, avisos=rel.avisos, erros=rel.erros), ensure_ascii=False, indent=2), encoding="utf-8")
    if rel.erros:
        sys.exit(1)
    print(f"gerado: {a.saida}")


if __name__ == "__main__":
    main()
