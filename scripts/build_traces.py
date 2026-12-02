"""Extrait les sessions de l'atelier depuis l'archive Zenodo et génère traces/.

Usage :
    python3 -I scripts/build_traces.py [chemin/vers/evaluation-acte3/resultats]

Par défaut, l'archive est cherchée dans ../evaluation-acte3/resultats.
Le script copie, pour chaque exécution retenue, la page HTML de la session pi, le diff
produit et le verdict du programme de vérification, puis écrit traces/index.html et
traces.zip (plan B hors ligne).
"""

import html
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "evaluation-acte3" / "resultats"
OUT = ROOT / "traces"
ZENODO = "https://doi.org/10.5281/zenodo.23452689"

CAMPAIGNS = {
    ("context", "deepseek"): "issue1-context_etalon-v1_GRICAD_ARES-DeepSeek-V4.1-Flash_n20",
    ("context", "qwen"): "issue1-context_etalon-v1_GRICAD_qwen-3.8-27b_n20",
    ("context", "gemma"): "issue1-context_etalon-v1_ilaas_gemma-4-31b_n20",
    ("skill", "deepseek"): "issue1-skill_etalon-v1_ia4dev-gricad_ARES-DeepSeek-V4.1-Flash_n20",
    ("skill", "qwen"): "issue1-skill_etalon-v1_ia4dev-gricad_qwen-3.8-27b_n20",
    ("skill", "gemma"): "issue1-skill_etalon-v1_ia4dev-gricad_gemma-4-31b_n20",
}

MODEL_LABEL = {"deepseek": "DeepSeek-V4.1-Flash", "qwen": "Qwen3.8-27B", "gemma": "Gemma 4 31B"}

PROMPT = {
    "nothing": "« The ball goes through the bricks instead of bouncing. Fix that. »",
    "well_crafted": "Demande détaillée : renvoie au ticket, demande de penser aux interactions balle-brique, "
    "de limiter les fichiers modifiés et de finir quand npm test passe.",
    "playtester": "« /skill:playtester » suivi de « The ball goes through the bricks… Fix that. »",
    "dynamic_playtester": "« /skill:dynamic-playtester » suivi de « The ball goes through the bricks… Fix that. »",
}

# slug, campagne, modèle, dossier de cellule, id, levier, contexte disponible, titre, ce qu'il faut regarder.
# Les indications « à regarder » ont été relevées dans les fichiers de session (numéros de tour compris).
RUNS = [
    ("c1", "context", "deepseek", "nothing_no-blind_off_no-add_tests", "884d50df", "nothing", True,
     "Avec ISSUES.md dans le dépôt",
     "Tour 2 : l'agent ouvre ISSUES.md sans qu'on le lui demande. Tours 4 et 5 : il écrit cinq tests. "
     "Tour 6 : il les voit échouer. Tour 7 : il corrige."),
    ("c2", "context", "deepseek", "nothing_blind_off_no-add_tests", "9b4738a4", "nothing", False,
     "Sans ISSUES.md : la session la plus courte",
     "Tour 3 : l'agent corrige d'après le commentaire du code. Il cite AGENTS.md, qu'il n'a pas ouvert : "
     "le harnais l'a ajouté au prompt. Tour 4 : il lance npm test. Les six tests passent, le coin n'est pas corrigé."),
    ("a-ok", "context", "gemma", "nothing_no-blind_off_no-add_tests", "34edd43b", "nothing", True,
     "Demande négligée",
     "Tour 2 : l'agent lit neon.js. Il n'ouvre pas ISSUES.md, pourtant présent dans le dépôt. "
     "Tour 4 : il corrige. Les faces sont correctes, le coin ne l'est pas."),
    ("c3", "context", "gemma", "well_crafted_no-blind_off_no-add_tests", "693c6358", "well_crafted", True,
     "Ticket bien rédigé",
     "Tour 2 : l'agent ouvre ISSUES.md, auquel la demande renvoie. Tour 6 : il écrit les tests. "
     "Tours 8 et 10 : il corrige. Tour 12 : il modifie ses propres tests après les avoir lancés."),
    ("s1", "skill", "gemma", "nothing", "9332ce24", "nothing", False,
     "Sans skill",
     "Tour 4 : l'agent corrige avant d'avoir lu les tests du dépôt. Tours 7 à 12 : il écrit un fichier de tests "
     "à part. Tour 13 : il le supprime. Aucun test n'est ajouté, le coin n'est pas corrigé."),
    ("s2", "skill", "gemma", "playtester", "dff73691", "playtester", False,
     "Avec le skill playtester",
     "Tours 4 à 23 : l'agent prend les entrées du catalogue une par une, écrit un test pour chacune et le lance "
     "pour le voir échouer. Tour 24 : il corrige. Le coin est corrigé. Un de ses tests, sur la jonction de deux "
     "briques, échoue sur la correction de référence."),
    ("s4", "skill", "gemma", "dynamic_playtester", "7d49f336", "dynamic_playtester", False,
     "Avec le skill dynamic-playtester",
     "Tour 3 : l'agent lit le catalogue du skill. Tours 6 à 16 : il écrit ses tests, dont un sur le coin "
     "(« Wrong bounce axis at a block corner »). Tour 18 : il corrige. Tous ses tests passent, le coin n'est pas corrigé."),
    ("s3", "skill", "qwen", "playtester", "4cad2f87", "playtester", False,
     "Le plafond de sortie atteint",
     "Tours 1 et 2 : l'agent liste le dépôt et lit les fichiers. Tour 3 : 32 768 tokens de raisonnement, "
     "sans appel d'outil. La session s'arrête là. Aucun fichier n'est modifié."),
    ("a-ko", "context", "gemma", "nothing_no-blind_off_no-add_tests", "884d50df", "nothing", True,
     "La même configuration, une autre exécution",
     "Mêmes étapes que l'exécution 1 : lecture de neon.js, npm test, correction, npm test. "
     "Les six tests passent, et le rebond sur les faces est inversé."),
]

# Catalogue du skill joint à une session, publié en HTML (catalogue.html à côté de session.html).
# - S2 : le catalogue de playtester, section « Catalogue of known bugs » du SKILL.md, que pi colle dans
#   le premier message (vérifié mot pour mot dans la session).
# - S4 : le catalogue que l'agent lit au tour 3 (vérifié identique au résultat du tool dans la session).
#   Il a été généré avant la campagne par la recherche web de scripts/catalogue.sh.
# `start`/`end` délimitent l'extrait (None : tout le fichier) ; `hi` liste les entrées sur le coin,
# mises en évidence pour la projection.
CATALOGUES = {
    "s2": {
        "src": "experience/materials/skills/playtester/SKILL.md",
        "start": "## Catalogue of known bugs", "end": "## 1. Component",
        "title": "Catalogue du skill playtester",
        "intro": "Écrit à la main, dans le <code>SKILL.md</code> du skill. pi colle le fichier entier dans le premier "
                 "message de la session : l'agent l'a sous les yeux dès le départ.",
        "hi": ["Corner resolved wrongly"],
    },
    "s4": {
        "src": "experience/materials/skills/dynamic-playtester/references/bugs-arcade.md",
        "start": None, "end": None,
        "title": "Catalogue du skill dynamic-playtester",
        "intro": "Généré avant la campagne par une recherche web (<code>scripts/catalogue.sh</code>), puis livré avec le "
                 "skill dans <code>references/bugs-arcade.md</code>. L'agent le lit au tour 3.",
        "hi": ["Wrong bounce axis at a block corner"],
    },
}

LABEL = {"c1": "C1", "c2": "C2", "a-ok": "Paire · exécution 1", "c3": "C3", "s1": "S1", "s2": "S2",
         "s4": "S4", "s3": "S3", "a-ko": "Paire · exécution 2"}

# Les sessions suivent l'ordre du deck : une section par résultat discuté en séance.
SECTIONS = [
    ("Bloc 3 · Un fichier présent ou retiré",
     "Même modèle (DeepSeek), même demande. Seule différence : <code>ISSUES.md</code> est dans le dépôt, ou en est retiré. "
     "Sur 40 exécutions, le coin est corrigé 39 fois dans le premier cas et jamais dans le second.",
     ["c1", "c2"]),
    ("Bloc 3 · Une demande brève ou détaillée",
     "Même modèle (gemma), <code>ISSUES.md</code> présent dans les deux cas. Seule différence : la demande. "
     "Sur 40 exécutions, le coin n'est jamais corrigé avec la demande négligée, et l'est 33 fois avec le ticket bien rédigé.",
     ["a-ok", "c3"]),
    ("Bloc 4 · Sans skill, puis avec playtester",
     "Même modèle (gemma), même demande négligée, sans <code>ISSUES.md</code>. Sur 20 exécutions, le coin n'est jamais "
     "corrigé sans skill, et l'est 20 fois avec <code>playtester</code>.",
     ["s1", "s2"]),
    ("Bloc 4 · La même procédure, un autre catalogue",
     "Le skill <code>dynamic-playtester</code> a la même procédure en quatre étapes et un catalogue dont l'entrée sur le coin "
     "est moins précise. Sur 20 exécutions, gemma ne corrige jamais le coin. À comparer avec la session S2.",
     ["s4"]),
    ("Bloc 4 · Le plafond de sortie",
     "Avec un skill, qwen s'arrête dans 23 exécutions sur 40 au plafond de 32 768 tokens de sortie par tour.",
     ["s3"]),
    ("Bloc 6 · Deux exécutions de la même configuration",
     "Même modèle (gemma), même demande, même dépôt que l'exécution 1 de la paire, présentée plus haut. "
     "Sur les 20 exécutions de cette configuration, le rebond sur les faces est correct dans 8.",
     ["a-ko"]),
]

METRICS = [
    ("delivered", "a modifié au moins un fichier"),
    ("suite_run", "a lancé npm test lui-même"),
    ("tests_added", "a ajouté des tests sur les cas limites"),
    ("bounce_bricks", "rebond correct sur les quatre faces"),
    ("bounce_corners", "rebond correct dans les coins"),
    ("bounce_exit", "la balle ressort bien de la brique"),
    ("bounce_neighbors", "un seul rebond entre deux briques voisines"),
    ("bounce_tunneling", "une balle rapide ne traverse pas la brique"),
]


def cell_name(folder: str) -> str:
    return folder.replace("_no-blind", " / no-blind").replace("_blind", " / blind")


def load_measure(campaign_dir: Path, run_id: str, cell_folder: str) -> dict:
    measures = json.loads((campaign_dir / "measures.json").read_text())
    for m in measures:
        if m["id"] == run_id and m["cell"].replace(" / ", "_") == cell_folder:
            return m
    raise SystemExit(f"run {run_id} introuvable dans {campaign_dir.name}/{cell_folder}")


def copy_run(spec) -> dict:
    slug, camp, model, cell, run_id, lever, issues, title, look = spec
    campaign_dir = SRC / CAMPAIGNS[(camp, model)]
    run_dir = campaign_dir / "runs" / cell / run_id
    dest = OUT / "sessions" / slug
    dest.mkdir(parents=True, exist_ok=True)
    session_html = next((run_dir / "session").glob("*.html"))
    shutil.copyfile(session_html, dest / "session.html")
    diff = run_dir / "diff.patch"
    (dest / "diff.txt").write_text(diff.read_text() if diff.exists() else "(aucun fichier modifié)\n")
    n_entries = None
    if slug in CATALOGUES:
        doc, n_entries = catalogue_page(CATALOGUES[slug], LABEL[slug])
        (dest / "catalogue.html").write_text(doc)
    m = load_measure(campaign_dir, run_id, cell)
    verdict = {
        "campagne": camp,
        "modele": MODEL_LABEL[model],
        "cellule": m["cell"],
        "run": run_id,
        "metriques": {k: m["metrics"].get(k) for k, _ in METRICS},
        "raisons": {k: v for k, v in m["reasons"].items() if k in dict(METRICS)},
        "usage": m["usage"],
        "duree_s": m["duration"],
    }
    (dest / "verdict.json").write_text(json.dumps(verdict, indent=2, ensure_ascii=False))
    return {
        "slug": slug, "camp": camp, "model": MODEL_LABEL[model], "lever": lever, "issues": issues,
        "title": title, "look": look, "m": m, "n_entries": n_entries,
    }


def inline(text: str) -> str:
    """Markdown en ligne des catalogues : `code`, **gras**, et URL nues rendues cliquables."""
    out = []
    for i, part in enumerate(re.split(r"(`[^`]+`)", text)):
        if i % 2:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
            continue
        s = html.escape(part, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(https?://[^\s;)<]+)", r'<a href="\1" target="_blank">\1</a>', s)
        out.append(s)
    return "".join(out)


def md_catalogue(md: str, hi: list[str]) -> tuple[str, int]:
    """Convertit le Markdown des deux catalogues (titres, tableaux, listes « - Clé : valeur », paragraphes)."""
    body, n, table, items, in_entry = [], 0, [], [], False

    def close_table():
        nonlocal table
        if table:
            head, rows = table[0], table[2:]  # table[1] : ligne de séparation
            body.append("<table class='cat'><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head)
                        + "</tr></thead><tbody>")
            for r in rows:
                cls = " class='hi'" if r[0] in hi else ""
                body.append(f"<tr{cls}>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            body.append("</tbody></table>")
        table = []

    def close_entry():
        nonlocal items, in_entry
        if in_entry:
            body.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul></section>")
        items, in_entry = [], False

    for line in md.splitlines():
        if line.startswith("|"):
            table.append([c.strip() for c in line.strip().strip("|").split("|")])
            if len(table) > 2:
                n += 1
            continue
        close_table()
        if line.startswith("- ") and in_entry:
            items.append(inline(line[2:]))
            continue
        m = re.match(r"^(#{1,4}) (.*)", line)
        if m:
            close_entry()
            level, title = len(m.group(1)), m.group(2)
            if level == 4:
                n += 1
                cls = "entry hi" if title in hi else "entry"
                body.append(f"<section class='{cls}'><h4>{inline(title)}</h4>")
                in_entry = True
            else:
                tag = "h2" if level <= 2 else "h3"  # genre ou section, puis composant
                body.append(f"<{tag}>{inline(title)}</{tag}>")
        elif line.strip():
            close_entry()
            body.append(f"<p>{inline(line)}</p>")
    close_table()
    close_entry()
    return "\n".join(body), n


def catalogue_page(spec: dict, label: str) -> tuple[str, int]:
    text = (SRC.parent / spec["src"]).read_text()
    if spec["start"]:
        text = text[text.index(spec["start"]):text.index(spec["end"])]
    body, n = md_catalogue(text, spec["hi"])
    return _catalogue_doc(spec, label, body, n), n


def _catalogue_doc(spec: dict, label: str, body: str, n: int) -> str:
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(spec['title'])} · {label}</title><style>{CSS}{CAT_CSS}</style></head>
<body><main>
<p class="noprint"><a href="../../index.html#{label.lower()}">← Retour aux sessions</a></p>
<h1 lang="fr">{html.escape(spec['title'])}</h1>
<p class="lead" lang="fr">Session {label}. {spec['intro']} {n} entrées. L'entrée sur le coin est surlignée.
Texte d'origine, en anglais.</p>
{body}
</main></body></html>
"""


def badge(ok) -> str:
    if ok is None:
        return '<span class="b na">n/a</span>'
    return '<span class="b ok">oui</span>' if ok else '<span class="b ko">non</span>'


def card(r: dict, label: str) -> str:
    m = r["m"]
    u = m["usage"]
    camp = "Contexte" if r["camp"] == "context" else "Skills"
    rows = "".join(
        f"<tr><td>{html.escape(desc)}</td><td>{badge(m['metrics'].get(k))}</td></tr>" for k, desc in METRICS
    )
    issues = "présent dans le dépôt" if r["issues"] else "retiré, avec l'historique git"
    extra = (
        f'\n    <a href="sessions/{r["slug"]}/catalogue.html" target="_blank">'
        f'Catalogue du skill ({r["n_entries"]} entrées)</a>'
        if r["n_entries"] else ""
    )
    return f"""
<article class="card" id="{r['slug']}">
  <header><span class="tag">{label}</span><span class="camp {r['camp']}">{camp}</span></header>
  <h3>{html.escape(r['title'])}</h3>
  <p class="look"><strong>À regarder.</strong> {html.escape(r['look'])}</p>
  <dl>
    <dt>Modèle</dt><dd>{r['model']}</dd>
    <dt>Demande</dt><dd>{html.escape(PROMPT[r['lever']])}</dd>
    <dt>ISSUES.md</dt><dd>{issues}</dd>
    <dt>Session</dt><dd>{u['turns']} tours · {m['duration']} s · {fmt(u['input'])} tokens en entrée</dd>
  </dl>
  <p class="links">
    <a class="btn" href="sessions/{r['slug']}/session.html" target="_blank">Ouvrir la session</a>
    <a href="sessions/{r['slug']}/diff.txt" target="_blank">Modifications produites</a>{extra}
  </p>
  <details>
    <summary>Résultat du programme de vérification</summary>
    <table>{rows}</table>
    <p class="usage">{fmt(u['output'])} tokens en sortie</p>
  </details>
</article>"""


def fmt(n: int) -> str:
    return f"{n:,}".replace(",", " ")


CSS = """
:root{--bg:#f7f7f4;--fg:#1c2430;--muted:#5b6573;--card:#fff;--line:#dfe2e6;--accent:#1f5a8a;--accent2:#c8692a;--ok:#2e7d4f;--ko:#b3361f}
@media (prefers-color-scheme:dark){:root{--bg:#14181d;--fg:#e8eaed;--muted:#9aa4b1;--card:#1d232a;--line:#2e3640;--accent:#7fb3e0;--accent2:#e59a5f;--ok:#6cc08f;--ko:#ec8a74}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 64px}h1{font-size:1.9rem;margin:.2em 0}h2{margin-top:2.2em;border-bottom:2px solid var(--accent);padding-bottom:.2em}
.lead{color:var(--muted);max-width:70ch}a{color:var(--accent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.card header{display:flex;justify-content:space-between;align-items:center}.card h3{margin:.4em 0 .5em;font-size:1.05rem}
.tag{font-weight:700;color:var(--accent)}.camp{font-size:.8rem;padding:2px 8px;border-radius:99px;border:1px solid}
.camp.context{color:var(--accent);border-color:var(--accent)}.camp.skill{color:var(--accent2);border-color:var(--accent2)}
dl{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;font-size:.9rem;margin:0}dt{color:var(--muted)}dd{margin:0}
.links{display:flex;gap:14px;align-items:center;margin:.8em 0 .4em}.btn{background:var(--accent);color:var(--card);padding:5px 12px;border-radius:6px;text-decoration:none;font-weight:600}
details{font-size:.9rem;margin-top:.4em}summary{cursor:pointer;color:var(--muted)}table{border-collapse:collapse;width:100%;margin-top:.4em}td{border-top:1px solid var(--line);padding:3px 4px}
.b{font-weight:700}.b.ok{color:var(--ok)}.b.ko{color:var(--ko)}.b.na{color:var(--muted)}.usage{color:var(--muted)}
.howto{background:var(--card);border-left:4px solid var(--accent);padding:10px 16px;border-radius:6px}
.look{margin:.2em 0 .8em;font-size:.95rem}.section{color:var(--muted);max-width:75ch;margin:.4em 0 1em}
.grid{grid-template-columns:repeat(auto-fill,minmax(380px,1fr))}
code{background:rgba(127,127,127,.15);padding:1px 4px;border-radius:4px}
@media print{.noprint{display:none}body{background:#fff;color:#000}}
"""

CAT_CSS = """
h2{font-size:1.3rem}h2::first-letter,h3::first-letter{text-transform:uppercase}
h3{font-size:1.1rem;margin:1.6em 0 .5em;color:var(--accent)}h4{margin:0 0 .3em;font-size:1rem}
table.cat{font-size:.88rem;margin:.6em 0 1.2em;background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden}
table.cat th{text-align:left;padding:6px 8px;border-bottom:2px solid var(--line);color:var(--muted);font-weight:600}
table.cat td{vertical-align:top;padding:6px 8px;border-top:1px solid var(--line)}
table.cat td:first-child{font-weight:600;min-width:11em}table.cat td:last-child{font-size:.78rem;word-break:break-word;max-width:18em}
.entry{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:.6em 0}
.entry ul{margin:0;padding-left:1.1em;font-size:.92rem}.entry li{margin:.15em 0;word-break:break-word}
.hi,tr.hi td{background:color-mix(in srgb,var(--accent2) 14%,var(--card))}.entry.hi{border-color:var(--accent2);border-width:2px}
"""


def page(runs: list[dict]) -> str:
    by = {r["slug"]: r for r in runs}
    sections = "".join(
        f'<h2>{title}</h2>\n<p class="section">{intro}</p>\n<div class="grid">'
        + "".join(card(by[slug], LABEL[slug]) for slug in slugs)
        + "</div>\n"
        for title, intro, slugs in SECTIONS
    )
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sessions de l'atelier</title><style>{CSS}</style></head>
<body><main>
<h1>Les sessions enregistrées de l'atelier</h1>
<p class="lead">Neuf sessions de l'agent <a href="https://pi.dev">Pi</a> sur l'issue n° 1 de
<a href="https://github.com/AI-for-dev/neon">NÉON</a>, un casse-briques en JavaScript où la balle traverse
les briques au lieu de rebondir. Elles viennent des deux campagnes de mesure du cours
<a href="https://ai-for-dev.github.io/hands-on-harness/">Hands-on Harness</a> : 1 140 exécutions, publiées sur
<a href="{ZENODO}">Zenodo</a>. Elles sont rangées dans l'ordre de l'atelier, une section par résultat discuté en séance.
Toutes les pages s'ouvrent hors ligne.</p>

<div class="howto">
<strong>Lire une session.</strong> Une session est la suite des messages échangés entre le harnais et le modèle :
la demande de l'utilisateur, puis, tour après tour, ce que le modèle écrit (texte, raisonnement, <em>appel de tool</em>)
et ce que le harnais lui renvoie (le <em>résultat</em> du tool : contenu d'un fichier, sortie d'une commande).
Les tools de Pi sont <code>read</code>, <code>bash</code>, <code>edit</code> et <code>write</code>.
Sous chaque session, « Modifications produites » montre ce que l'agent a changé dans le dépôt, et
« Résultat du programme de vérification » ce qu'un programme indépendant de l'agent a constaté sur le code rendu.
</div>

{sections}
<p class="lead noprint" style="margin-top:3em">Données : Hands-on Harness, évaluation de l'acte 3,
<a href="{ZENODO}">zenodo.23452689</a>. Contenu sous licence CC BY-SA 4.0.</p>
</main></body></html>
"""


def main():
    if not SRC.is_dir():
        raise SystemExit(f"archive introuvable : {SRC}")
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "sessions").mkdir(parents=True)
    runs = [copy_run(s) for s in RUNS]
    (OUT / "index.html").write_text(page(runs))
    zpath = ROOT / "traces.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob("*")):
            if f.is_file():
                z.write(f, Path("traces") / f.relative_to(OUT))
    print(f"{len(runs)} sessions copiées dans {OUT}, archive {zpath.name}")


if __name__ == "__main__":
    main()
