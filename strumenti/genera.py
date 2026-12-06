"""Genera il sito del portfolio a partire da progetti.json.

Uso:  python strumenti/genera.py
Crea index.html, progetti/<slug>/index.html e le immagini di anteprima og/<slug>.png.
Serve Pillow (pip install pillow) per le immagini; senza Pillow le pagine si generano comunque.
"""
import html
import json
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
DATI = json.loads((RADICE / "progetti.json").read_text(encoding="utf-8"))
SITO = DATI["sito"]
PROGETTI = DATI["progetti"]
e = html.escape


def testa(titolo, descrizione, url, immagine, profondita):
    base = "../" * profondita
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descrizione)}">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="{e(SITO['titolo'])}">
<meta property="og:title" content="{e(titolo)}">
<meta property="og:description" content="{e(descrizione)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(immagine)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(titolo)}">
<meta name="twitter:description" content="{e(descrizione)}">
<meta name="twitter:image" content="{e(immagine)}">
<link rel="icon" href="{base}assets/icona.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/stile.css">
</head>
<body>
"""


def piede(profondita):
    base = "../" * profondita
    return f"""<footer class="piede">
  <a href="{base}">Tutti i progetti</a> · <a href="https://github.com/{e(SITO['github'])}">GitHub</a>
</footer>
</body>
</html>
"""


def link_social():
    voci = [(n, u) for n, u in SITO.get("social", {}).items() if u]
    voci.append(("GitHub", f"https://github.com/{SITO['github']}"))
    return " ".join(f'<a class="bottone secondario" href="{e(u)}">{e(n)}</a>' for n, u in voci)


def pagina_indice():
    url = SITO["url"] + "/"
    out = [testa(SITO["titolo"], SITO["sottotitolo"], url, f"{SITO['url']}/og/sito.png", 0)]
    out.append(f"""<header class="eroe">
  <p class="occhiello">Portfolio</p>
  <h1>{e(SITO['autore'])}</h1>
  <p class="sottotitolo">{e(SITO['sottotitolo'])}</p>
  <p class="presentazione">{e(SITO['presentazione'])}</p>
  <nav class="azioni">{link_social()}</nav>
</header>
<main class="griglia">
""")
    for p in PROGETTI:
        tec = "".join(f"<li>{e(t)}</li>" for t in p["tecnologie"][:4])
        out.append(f"""  <article class="scheda" style="--accento:{p['colore']}">
    <a href="progetti/{p['slug']}/" class="scheda-img"><img src="og/{p['slug']}.png" alt="Anteprima di {e(p['nome'])}" loading="lazy" width="1200" height="630"></a>
    <div class="scheda-corpo">
      <p class="categoria">{e(p['categoria'])}</p>
      <h2><a href="progetti/{p['slug']}/">{e(p['nome'])}</a></h2>
      <p>{e(p['frase'])}</p>
      <ul class="tecnologie">{tec}</ul>
      <p class="scheda-link"><a href="progetti/{p['slug']}/">Scopri il progetto →</a> <a href="{e(p['demo'])}">Apri l'app ↗</a></p>
    </div>
  </article>
""")
    out.append("</main>\n")
    out.append(piede(0))
    (RADICE / "index.html").write_text("".join(out), encoding="utf-8")


def pagina_progetto(p):
    url = f"{SITO['url']}/progetti/{p['slug']}/"
    titolo = f"{p['nome']} · {SITO['autore']}"
    out = [testa(titolo, p["frase"], url, f"{SITO['url']}/og/{p['slug']}.png", 2)]
    demo = [(f"Apri {p['nome']}", p["demo"])] + p.get("demo_extra", [])
    repo = [("Codice su GitHub", p["repo"])] + p.get("repo_extra", [])
    bottoni = "".join(f'<a class="bottone" href="{e(u)}">{e(n)} ↗</a>' for n, u in demo)
    bottoni += "".join(f'<a class="bottone secondario" href="{e(u)}">{e(n)}</a>' for n, u in repo)
    paragrafi = "".join(f"<p>{e(t)}</p>" for t in p["descrizione"])
    punti = "".join(f"<li>{e(t)}</li>" for t in p["punti"])
    tec = "".join(f"<li>{e(t)}</li>" for t in p["tecnologie"])
    out.append(f"""<main class="progetto" style="--accento:{p['colore']}">
  <p class="briciole"><a href="../../">← Tutti i progetti</a></p>
  <p class="categoria">{e(p['categoria'])}</p>
  <h1>{e(p['nome'])}</h1>
  <p class="sottotitolo">{e(p['frase'])}</p>
  <nav class="azioni">{bottoni}</nav>
  <img class="copertina" src="../../og/{p['slug']}.png" alt="Anteprima di {e(p['nome'])}" width="1200" height="630">
  <section>{paragrafi}</section>
  <section><h2>Cosa fa</h2><ul class="punti">{punti}</ul></section>
  <section><h2>Tecnologie</h2><ul class="tecnologie">{tec}</ul></section>
  <section class="post">
    <h2>Testo per i social</h2>
    <p class="nota">Pronto da incollare su LinkedIn o nella descrizione di un video.</p>
    <textarea id="post" rows="12" readonly>{e(p['post'])}</textarea>
    <button class="bottone" type="button" onclick="navigator.clipboard.writeText(document.getElementById('post').value).then(()=>{{this.textContent='Copiato ✓'}})">Copia il testo</button>
  </section>
</main>
""")
    out.append(piede(2))
    cartella = RADICE / "progetti" / p["slug"]
    cartella.mkdir(parents=True, exist_ok=True)
    (cartella / "index.html").write_text("".join(out), encoding="utf-8")


def immagini():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow non installato: immagini di anteprima non rigenerate")
        return
    cartella = RADICE / "og"
    cartella.mkdir(exist_ok=True)
    fonti = RADICE / "strumenti" / "font"

    def font(nome, dim):
        for f in [fonti / nome, Path("/usr/share/fonts/opentype/inter") / nome]:
            if f.exists():
                return ImageFont.truetype(str(f), dim)
        return ImageFont.load_default(dim)

    def a_capo(draw, testo, fnt, larghezza):
        righe, riga = [], ""
        for parola in testo.split():
            prova = (riga + " " + parola).strip()
            if draw.textlength(prova, font=fnt) <= larghezza:
                riga = prova
            else:
                righe.append(riga)
                riga = parola
        return righe + [riga]

    def scheda(nome_file, occhiello, titolo, frase, colore, sfondo=None, lato=None):
        W, H = 1200, 630
        img = Image.new("RGB", (W, H), "#101418")
        larg_testo = 760
        if lato is not None:
            rgb = tuple(int(colore[i:i + 2], 16) for i in (1, 3, 5))
            d0 = ImageDraw.Draw(img)
            for i in range(H):
                t = i / H
                d0.line([(0, i), (W, i)], fill=tuple(int(16 + (v - 16) * (0.55 - 0.35 * t)) for v in rgb))
            l = lato.copy()
            l = l.resize((H, int(l.height * H / l.width))) if l.width / l.height < 1 else l.resize((int(l.width * H / l.height), H))
            x0 = (l.width - 560) // 2
            img.paste(l.crop((x0, 0, x0 + 560, H)), (W - 560, 0))
            larg_testo = 520
        if sfondo is not None:
            s = sfondo.copy()
            s.thumbnail((W * 2, H * 2))
            r = max(W / s.width, H / s.height)
            s = s.resize((int(s.width * r) + 1, int(s.height * r) + 1))
            x, y = (s.width - W) // 2, (s.height - H) // 2
            img.paste(s.crop((x, y, x + W, y + H)))
            velo = Image.new("RGBA", (W, H))
            dv = ImageDraw.Draw(velo)
            for i in range(W):
                a = int(235 - 150 * i / W)
                dv.line([(i, 0), (i, H)], fill=(10, 14, 20, a))
            img = Image.alpha_composite(img.convert("RGBA"), velo).convert("RGB")
        d = ImageDraw.Draw(img)
        if sfondo is None and lato is None:
            rgb = tuple(int(colore[i:i + 2], 16) for i in (1, 3, 5))
            for i in range(H):
                t = i / H
                c = tuple(int(16 + (v - 16) * (0.55 - 0.35 * t)) for v in rgb)
                d.line([(0, i), (W, i)], fill=c)
            d.ellipse([W - 420, -180, W + 220, 460], fill=tuple(min(255, v + 25) for v in rgb))
            d.ellipse([W - 260, 330, W + 120, 710], fill=tuple(int(v * 0.8) for v in rgb))
        d.rectangle([80, 110, 150, 118], fill="#f2c14e" if (sfondo is not None or lato is not None) else colore)
        d.text((80, 140), occhiello.upper(), font=font("Inter-SemiBold.otf", 28), fill="#e8ecf0")
        ft = font("InterDisplay-Bold.otf", 64 if lato is not None else 84)
        y = 190
        for riga in a_capo(d, titolo, ft, 1000 if sfondo is not None else (540 if lato is not None else 820)):
            d.text((80, y), riga, font=ft, fill="white")
            y += 76 if lato is not None else 96
        ff = font("Inter-Regular.otf", 34)
        y += 18
        for riga in a_capo(d, frase, ff, larg_testo)[:4]:
            d.text((80, y), riga, font=ff, fill="#dfe6ec")
            y += 46
        d.text((80, H - 70), SITO["url"].replace("https://", ""), font=font("Inter-Medium.otf", 26), fill="#c9d2da")
        img.save(cartella / nome_file, optimize=True)

    for p in PROGETTI:
        sfondo = None
        if p.get("immagine") == "globo":
            f = RADICE / "strumenti" / "sfondo-globo.jpg"
            if f.exists():
                sfondo = Image.open(f).convert("RGB")
        lato = None
        if p.get("immagine_lato"):
            f = RADICE / "strumenti" / p["immagine_lato"]
            if f.exists():
                lato = Image.open(f).convert("RGB")
        scheda(f"{p['slug']}.png", p["categoria"], p["nome"], p["frase"], p["colore"], sfondo, lato)
    scheda("sito.png", "Portfolio", f"I progetti di {SITO['autore']}", SITO["sottotitolo"], "#3a5a7a")


if __name__ == "__main__":
    pagina_indice()
    for p in PROGETTI:
        pagina_progetto(p)
    immagini()
    print("Fatto:", len(PROGETTI), "progetti")
