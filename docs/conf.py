import os
import shutil

project = "edu-1"
copyright = "2026, Night"
author = "Night"

extensions = []
templates_path = []
exclude_patterns = ["_extra"]

html_theme = "alabaster"
root_doc = "index"

html_extra_path = ["_extra"]

os.makedirs(os.path.join(os.path.dirname(__file__), "_extra", "assets"), exist_ok=True)


def write_links(app):
    src = app.srcdir
    assets = os.path.join(os.path.dirname(src), "assets")
    if not os.path.isdir(assets):
        return
    extra = os.path.join(src, "_extra")
    versions = sorted(d for d in os.listdir(assets) if d.startswith("v") and os.path.isdir(os.path.join(assets, d)))
    out = ["CDN html links", "=============", "", "Links to every html file in the assets folder. Each one opens on these docs.", ""]
    for v in versions:
        files = sorted(f for f in os.listdir(os.path.join(assets, v)) if f.endswith(".html"))
        if not files:
            continue
        shutil.rmtree(os.path.join(extra, "assets", v), ignore_errors=True)
        os.makedirs(os.path.join(extra, "assets", v), exist_ok=True)
        out.append(v)
        out.append("-" * len(v))
        out.append("")
        for f in files:
            shutil.copyfile(os.path.join(assets, v, f), os.path.join(extra, "assets", v, f))
            out.append("* `" + v + "/" + f + " <assets/" + v + "/" + f + ">`_")
        out.append("")
    open(os.path.join(src, "links.rst"), "w").write("\n".join(out))


def setup(app):
    app.connect("builder-inited", write_links)
