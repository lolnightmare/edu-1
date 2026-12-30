import os

project = "edu-1"
copyright = "2026, Night"
author = "Night"

extensions = []
templates_path = []
exclude_patterns = ["links.rst"]

html_theme = "alabaster"
root_doc = "index"

BASE = "https://raw.githack.com/lolnightmare/edu-1/main/assets"


def write_links(app):
    src = app.srcdir
    assets = os.path.join(os.path.dirname(src), "assets")
    if not os.path.isdir(assets):
        return
    versions = sorted(d for d in os.listdir(assets) if d.startswith("v") and os.path.isdir(os.path.join(assets, d)))
    out = ["CDN html links", "=============", "", "Links to every html file in the assets folder. They open through raw.githack.", ""]
    for v in versions:
        files = sorted(f for f in os.listdir(os.path.join(assets, v)) if f.endswith(".html"))
        if not files:
            continue
        out.append(v)
        out.append("-" * len(v))
        out.append("")
        for f in files:
            url = BASE + "/" + v + "/" + f
            out.append("* `" + v + "/" + f + " <" + url + ">`_")
        out.append("")
    open(os.path.join(src, "links.rst"), "w").write("\n".join(out))


def setup(app):
    app.connect("builder-inited", write_links)
