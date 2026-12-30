#!/usr/bin/env python3
"""Monta o kit a partir de marca.json. Uso: python3 montar.py caminho/marca-<empresa>
Gera logo/*.svg (e PNG, se houver Chrome), contraste.md e brand-book.html. Só usa a biblioteca padrão."""
import base64, html, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

OBRIGATORIAS = ("principal", "destaque", "texto", "fundo", "branco")


def luz(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contraste(a, b):
    x, y = sorted((luz(a), luz(b)), reverse=True)
    return (x + .05) / (y + .05)


def carregar(raiz):
    m = json.loads((raiz / "marca.json").read_text(encoding="utf-8"))
    cores = {c["id"]: c["hex"].upper() for c in m["cores"]}
    falta = [c for c in OBRIGATORIAS if c not in cores]
    if falta:
        sys.exit("Faltam cores em marca.json: " + ", ".join(falta))
    for k, v in cores.items():
        if not re.fullmatch(r"#[0-9A-F]{6}", v):
            sys.exit(f"Cor {k} precisa estar no formato #RRGGBB: {v}")
    return m, cores


def pintar(svg, tom, cores):
    for chave in ("corpo", "detalhe", "nome", "pingo"):
        v = tom[chave]
        svg = svg.replace("{" + chave + "}", cores.get(v, v))
    return svg


def versoes(logo):
    """Devolve {versao: (largura, altura, svg com chaves)}; tudo com origem em 0,0."""
    s, n = logo["simbolo"], logo["nome"]
    sx, sy, sw, sh = s["caixa"]
    nx, ny, nw, nh = n["caixa"]
    simb = f'<g transform="translate({-sx:g} {-sy:g})">{s["svg"]}</g>'
    nome = f'<g transform="translate({-nx:g} {-ny:g})">{n["svg"]}</g>'
    pos = lambda x, y, e, g: f'<g transform="translate({x:.2f} {y:.2f}) scale({e:g})">{g}</g>'
    v = {"simbolo": (sw, sh, simb), "nome": (nw, nh, nome)}

    h = logo.get("horizontal", {})
    e, gap, dy = h.get("escala_nome", .6), h.get("espaco", sw * .2), h.get("ajuste_y", 0)
    ys, yn = 0, (sh - nh * e) / 2 + dy
    topo = min(ys, yn)
    v["horizontal"] = (sw + gap + nw * e, max(ys + sh, yn + nh * e) - topo,
                       pos(0, ys - topo, 1, simb) + pos(sw + gap, yn - topo, e, nome))

    t = logo.get("vertical", {})
    e, gap, dx = t.get("escala_nome", .5), t.get("espaco", sh * .2), t.get("ajuste_x", 0)
    xs, xn = 0, (sw - nw * e) / 2 + dx
    esq = min(xs, xn)
    v["vertical"] = (max(xs + sw, xn + nw * e) - esq, sh + gap + nh * e,
                     pos(xs - esq, 0, 1, simb) + pos(xn - esq, sh + gap, e, nome))
    return v


def doc(w, h, dentro):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" '
            f'width="{w:g}" height="{h:g}">{dentro}</svg>')


def achar_chrome():
    for n in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        if shutil.which(n):
            return shutil.which(n)
    for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe"):
        if Path(p).exists():
            return p


def png(chrome, svg, saida, largura, altura):
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "p.html"
        uri = base64.b64encode(svg.encode()).decode()
        p.write_text(f'<body style="margin:0"><img style="display:block;width:{largura}px;height:{altura}px" '
                     f'src="data:image/svg+xml;base64,{uri}">', encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--default-background-color=00000000", f"--window-size={largura},{altura}",
                        f"--screenshot={saida}", p.as_uri()],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    raiz = Path(sys.argv[1]).resolve()
    modelo = Path(__file__).resolve().parent.parent / "modelo" / "brand-book.html"
    m, cores = carregar(raiz)
    slug, vs = m["slug"], versoes(m["logo"])
    pasta = raiz / "logo"
    pasta.mkdir(exist_ok=True)

    tons = {("colorido" if k == "fundo" else f"sobre-{k}"): t for k, t in m["tons"].items()}
    for c in ("texto", "principal", "branco"):
        tons[f"uma-cor-{c}"] = dict.fromkeys(("corpo", "detalhe", "nome", "pingo"), c)
    arquivos = {}
    for v, (w, h, g) in vs.items():
        for t, tom in tons.items():
            arquivos[f"{slug}-{v}-{t}"] = (w, h, doc(w, h, pintar(g, tom, cores)))
    w, h, g = vs["simbolo"]
    e = 1024 * .6 / max(w, h)
    icone = (f'<rect width="1024" height="1024" fill="{cores["principal"]}"/>'
             f'<g transform="translate({(1024 - w * e) / 2:.2f} {(1024 - h * e) / 2:.2f}) scale({e:.4f})">'
             f'{pintar(g, m["tons"]["principal"], cores)}</g>')
    arquivos[f"{slug}-icone-app"] = (1024, 1024, doc(1024, 1024, icone))

    chrome = achar_chrome()
    for nome, (w, h, svg) in arquivos.items():
        (pasta / f"{nome}.svg").write_text(svg, encoding="utf-8")
        if chrome:
            larg = 1024 if w <= h * 1.2 else 2000
            png(chrome, svg, pasta / f"{nome}.png", larg, round(larg * h / w))

    linhas = ["# Contraste", "", "Texto comum: 4,5 ou mais. Texto grande e ícone: 3 ou mais.", "",
              "| Fundo | Texto | Contraste | Pode usar em |", "|---|---|---|---|"]
    pares = []
    for f in m["cores"]:
        for t in m["cores"]:
            if f["id"] == t["id"]:
                continue
            r = contraste(f["hex"], t["hex"])
            uso = "qualquer texto" if r >= 4.5 else "só texto grande" if r >= 3 else "só decoração"
            pares.append({"fundo": f["id"], "texto": t["id"], "valor": int(r * 100) / 100, "uso": uso})
            linhas.append(f'| {f["nome"]} | {t["nome"]} | {int(r * 100) / 100:.2f}:1 | {uso} |')
    (raiz / "contraste.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")

    pecas, caps = raiz / "book/pecas.js", raiz / "book/capitulos.html"
    if not (pecas.exists() and caps.exists()):
        print(f"{len(arquivos)} logos. Sem book/pecas.js e book/capitulos.html, o brand book não foi montado.")
        return
    fontes = ""
    for l in m["letras"].values():
        arq = l.get("arquivo")
        if arq:
            p = raiz / arq
            if not p.exists():
                sys.exit(f"Fonte não encontrada: {p}")
            ext = p.suffix.lstrip(".").lower()
            fmt = {"ttf": "truetype", "otf": "opentype"}.get(ext, ext)
            fontes += (f'@font-face{{font-family:"{l["familia"]}";font-weight:{l.get("peso_faixa", l["peso"])};'
                       f'src:url(data:font/{ext};base64,{base64.b64encode(p.read_bytes()).decode()}) format("{fmt}")}}\n')
    dados = {**m, "versoes": {k: {"w": w, "h": h, "svg": g} for k, (w, h, g) in vs.items()},
             "contraste": pares, "oficiais": {k: v[2] for k, v in arquivos.items()}}
    seguro = lambda x: x.replace("</", "<\\/")
    troca = {"%%TITULO%%": html.escape(m["nome"]), "%%FONTES%%": fontes,
             "%%CAPITULOS%%": caps.read_text(encoding="utf-8"),
             "%%MARCA%%": seguro(json.dumps(dados, ensure_ascii=False)),
             "%%PECAS%%": seguro(pecas.read_text(encoding="utf-8"))}
    saida = re.sub("|".join(troca), lambda x: troca[x[0]], modelo.read_text(encoding="utf-8"))
    (raiz / "brand-book.html").write_text(saida, encoding="utf-8")
    print(f"{len(arquivos)} logos{' em SVG e PNG' if chrome else ' em SVG (sem Chrome, sem PNG)'}; brand-book.html pronto.")


if __name__ == "__main__":
    main()
