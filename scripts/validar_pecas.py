#!/usr/bin/env python3
"""Validador somente leitura da biblioteca de pecas.

Confere, sem corrigir nada:
- desencontro entre o catalogo (references/pecas-xml.md) e os arquivos reais;
- desencontro entre o manifest (references/pecas.json) e o conteudo dos XMLs;
- id numerico duplicado e parent orfao dentro de cada XML;
- midia com caminho local do celular ou marcada como faltando;
- fonte importada sem arquivo de fonte no repositorio.

Uso:
    python3 scripts/validar_pecas.py [--raiz CAMINHO_DO_REPO]

Codigo de saida: 1 se houver qualquer ERRO, 0 se so houver avisos ou nada.
Este script nao escreve, nao renomeia e nao move nenhum arquivo.
"""

import argparse
import collections
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET


def letras(texto):
    return sum(1 for c in (texto or "") if c.isalnum())


def ler_xml(caminho):
    return ET.parse(caminho).getroot()


def slots_do_xml(raiz_xml):
    slots = []
    for t in raiz_xml.iter("text"):
        slots.append({
            "texto_original": t.findtext("content"),
            "fonte_bruta": t.get("font"),
            "tamanho": float(t.get("size")) if t.get("size") else None,
            "wrap_width": int(float(t.get("wrapWidth"))) if t.get("wrapWidth") else None,
        })
    return slots


def midias_do_xml(raiz_xml):
    return [{
        "arquivo": m.get("filename"),
        "tipo": m.get("type"),
        "uri": m.get("uri"),
        "missing": m.get("missing"),
    } for m in raiz_xml.iter("media")]


def parse_catalogo(texto):
    """Extrai da tabela do catalogo e das fichas o que o catalogo afirma."""
    tabela = {}   # id -> arquivo citado na coluna Arquivo da tabela
    for linha in texto.splitlines():
        m = re.match(r"\|\s*(\d{2})\s+[^|]+\|\s*`([^`]+)`\s*\|", linha)
        if m:
            tabela[m.group(1)] = m.group(2)
    fichas = {}   # id -> caminho citado como export original na ficha
    # Cada ficha comeca com um titulo "# NN ..." ou "# Peca NN: ..."
    partes = re.split(r"\n# (?:Peça )?(\d{2})[ :]", texto)
    for i in range(1, len(partes) - 1, 2):
        pid, corpo = partes[i], partes[i + 1]
        m = re.search(r"Export original:\s*`(references/pecas/peca-\d+\.xml)`", corpo)
        if m:
            fichas[pid] = m.group(1)
    return tabela, fichas


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raiz", default=None,
                    help="raiz do repositorio (padrao: pasta acima de scripts/)")
    args = ap.parse_args()
    raiz = pathlib.Path(args.raiz).resolve() if args.raiz else \
        pathlib.Path(__file__).resolve().parent.parent

    manifest_path = raiz / "references" / "pecas.json"
    catalogo_path = raiz / "references" / "pecas-xml.md"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    pecas = manifest["pecas"]
    por_arquivo = {p["arquivo"]: p for p in pecas}
    por_id = {p["id"]: p for p in pecas}

    erros, avisos = [], []

    # Arquivos de fonte presentes no repo, para conferir fonte importada.
    fontes_no_repo = {p.name for p in raiz.rglob("*")
                      if p.suffix.lower() in (".ttf", ".otf", ".woff", ".woff2")}

    for p in pecas:
        pid, arquivo = p["id"], p["arquivo"]
        caminho = raiz / arquivo
        if not caminho.exists():
            erros.append(f"peca {pid}: arquivo do manifest nao existe: {arquivo}")
            continue
        xml = ler_xml(caminho)

        # Manifest x conteudo real do XML
        canvas = p["canvas"]
        real = {
            "largura": int(xml.get("width")), "altura": int(xml.get("height")),
            "fps": int(xml.get("fps")), "fundo": xml.get("bgcolor"),
        }
        if canvas != real:
            erros.append(f"peca {pid} ({arquivo}): canvas do manifest {canvas} "
                         f"difere do XML {real}")
        if p["duracao_ms"] != int(xml.get("totalTime")):
            erros.append(f"peca {pid} ({arquivo}): duracao do manifest "
                         f"{p['duracao_ms']} difere do XML {xml.get('totalTime')}")
        slots_reais = slots_do_xml(xml)
        if len(p["slots_texto"]) != len(slots_reais):
            erros.append(f"peca {pid} ({arquivo}): manifest tem "
                         f"{len(p['slots_texto'])} slots, XML tem {len(slots_reais)}")
        for slot_m, slot_r in zip(p["slots_texto"], slots_reais):
            if slot_m["texto_original"] != slot_r["texto_original"]:
                erros.append(f"peca {pid} ({arquivo}): slot "
                             f"{slot_m['texto_original']!r} difere do XML "
                             f"{slot_r['texto_original']!r}")
            if slot_m["letras"] != letras(slot_r["texto_original"]):
                erros.append(f"peca {pid} ({arquivo}): letras do slot "
                             f"{slot_r['texto_original']!r} nao conferem")
            if slot_m["tamanho"] != slot_r["tamanho"] or \
                    slot_m["wrap_width"] != slot_r["wrap_width"]:
                erros.append(f"peca {pid} ({arquivo}): tamanho/wrap do slot "
                             f"{slot_r['texto_original']!r} nao conferem")

        # Id duplicado e parent orfao
        ids = [e.get("id") for e in xml.iter() if (e.get("id") or "").isdigit()]
        for dup, n in collections.Counter(ids).items():
            if n > 1:
                erros.append(f"peca {pid} ({arquivo}): id numerico duplicado "
                             f"{dup} ({n}x)")
        conjunto = set(ids)
        for e in xml.iter():
            pai = e.get("parent")
            if pai and pai not in conjunto:
                erros.append(f"peca {pid} ({arquivo}): parent orfao {pai} "
                             f"em <{e.tag} label={e.get('label')!r}>")

        # Midia com caminho local / faltando
        for m in midias_do_xml(xml):
            uri = m["uri"] or ""
            if uri.startswith("file:/data/") or uri.startswith("content://"):
                avisos.append(f"peca {pid} ({arquivo}): midia com caminho local "
                              f"do celular: {m['arquivo']} ({uri})")
            elif uri.startswith("blocked-am-internal:"):
                avisos.append(f"peca {pid} ({arquivo}): midia interna bloqueada, "
                              f"nao viaja com o XML: {m['arquivo']}")
            if m["missing"] == "true":
                avisos.append(f"peca {pid} ({arquivo}): midia marcada "
                              f"missing=true: {m['arquivo']}")

        # Fonte importada sem arquivo no repo
        for fonte in p["fontes"]:
            if fonte["origem"] == "imported" and \
                    fonte["arquivo"] not in fontes_no_repo:
                avisos.append(f"peca {pid} ({arquivo}): fonte importada sem "
                              f"arquivo no repo: {fonte['arquivo']}")

    # Catalogo x arquivos reais
    tabela, fichas = parse_catalogo(catalogo_path.read_text(encoding="utf-8"))
    nomes_no_repo = {p.name for p in raiz.rglob("*") if p.is_file()}
    for pid in sorted(por_id):
        citado = tabela.get(pid)
        if citado is None:
            erros.append(f"catalogo: peca {pid} nao aparece na tabela")
        elif pathlib.Path(citado).name not in nomes_no_repo:
            erros.append(f"catalogo: tabela cita arquivo inexistente para a "
                         f"peca {pid}: {citado} (real: {por_id[pid]['arquivo']})")
        ficha = fichas.get(pid)
        if ficha and ficha != por_id[pid]["arquivo"]:
            dono = por_arquivo.get(ficha, {}).get("id", "?")
            erros.append(f"catalogo: ficha da peca {pid} diz export original "
                         f"{ficha}, mas esse arquivo contem a peca {dono}; "
                         f"o arquivo real da peca {pid} e "
                         f"{por_id[pid]['arquivo']} (rotacionada)")

    for e in erros:
        print(f"ERRO  {e}")
    for a in avisos:
        print(f"AVISO {a}")
    print(f"\n{len(pecas)} pecas no manifest | {len(erros)} erros | "
          f"{len(avisos)} avisos")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
