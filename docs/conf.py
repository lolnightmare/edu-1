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

TOTAL_VERSIONS = 2500
NAMES = ["app.html", "aeos-v4.html"]


def write_links(app):
    src = app.srcdir
    assets = os.path.join(os.path.dirname(src), "assets")
    if not os.path.isdir(assets):
        return
    extra = os.path.join(src, "_extra")
    shutil.rmtree(os.path.join(extra, "assets"), ignore_errors=True)
    templates = {}
    for n in NAMES:
        p = os.path.join(assets, "v0001", n)
        if os.path.isfile(p):
            templates[n] = open(p).read()
    out = ["CDN html links", "=============", "", "Links to every html file. Each one opens on these docs.", ""]
    urls = []
    for i in range(1, TOTAL_VERSIONS + 1):
        v = "v%04d" % i
        d = os.path.join(extra, "assets", v)
        os.makedirs(d, exist_ok=True)
        out.append(v)
        out.append("-" * len(v))
        out.append("")
        for n in NAMES:
            real = os.path.join(assets, v, n)
            if os.path.isfile(real):
                shutil.copyfile(real, os.path.join(d, n))
            elif n in templates:
                html = templates[n].replace("/assets/v0001/", "/assets/" + v + "/")
                open(os.path.join(d, n), "w").write(html)
            else:
                continue
            out.append("* `" + v + "/" + n + " <assets/" + v + "/" + n + ">`_")
            urls.append("https://edu-1.readthedocs.io/en/latest/assets/" + v + "/" + n)
        out.append("")
    open(os.path.join(src, "links.rst"), "w").write("\n".join(out))
    open(os.path.join(extra, "links.txt"), "w").write("\n".join(urls) + "\n")


def setup(app):
    app.connect("builder-inited", write_links)
